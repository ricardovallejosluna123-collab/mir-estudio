# -*- coding: utf-8 -*-
# OR T4 B2 (3 dic): amigdalitis especiales, cuerpos extraños, angiofibroma, tumores malignos de faringe y tratamiento oncológico. Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.OR)
D = "MIR::Otorrinolaringologia::(Top 02) T4 Faringe::B2 Amigdalitis especiales, tumores y tratamiento"
T = "OR_T4 B2"
ECOG = ("ECOG", "estado general: 0 vida normal · 1 síntomas, trabajo ligero · 2 se vale solo, en cama menos de la mitad del día · 3 en cama más de la mitad · 4 encamado")

# --- Amigdalitis especiales (Tabla 2)
c2(D, T, "Herpes oral vs HERPANGINA: virus y cómo distinguirlos al mirar la boca.",
   "HERPES: VHS-1 → vesículas en TODA la boca, INCLUIDAS amígdalas y lengua. HERPANGINA (MIR): COXSACKIE A → vesículas que RESPETAN amígdalas y lengua.",
   ["Las dos: fiebre alta + odinofagia. Tratamiento: sintomático (± aciclovir en el herpes)."],
   img=["OR_T4_fig5_herpes_oral.png", "OR_T4_fig6_herpangina.png"],
   mnemo="«HerpAngina = coxsackie A, y las Amígdalas se salvan».")
c2(D, T, "DIFTERIA faríngea: germen, cómo son las membranas y tratamiento.",
   "Corynebacterium diphtheriae → MEMBRANAS GRISÁCEAS ADHERIDAS que SANGRAN al despegarlas. Tratamiento: ANTITOXINA + ERITROMICINA.", [])
c2(D, T, "Angina de PLAUT-VINCENT vs angina de SCHULTZE (las dos con úlcera necrótica unilateral): causa, ganglios, paciente y tratamiento.",
   "PLAUT-VINCENT: ANAEROBIOS + ESPIROQUETAS, MALA HIGIENE bucal («boca de trinchera»), CON adenopatías y pseudomembranas → penicilina. SCHULTZE: AGRANULOCITOSIS, SIN adenopatías, ANCIANOS y NEUTROPÉNICOS → penicilina y NO amigdalectomía.",
   [], img=["OR_T4_tabla2_amigdalitis_especiales.png"],
   mnemo="Schultze = Sin neutrófilos, Sin ganglios, Sin cirugía.",
   det="Úlcera necrótica unilateral + boca sucia + ganglios → Plaut-Vincent; + neutropenia y sin ganglios → Schultze.")
c2(D, T, "ANGINA DE LUDWIG: qué es, origen, clínica, gran peligro, qué haces PRIMERO y antibiótico.",
   "NO es amigdalitis: ABSCESO y CELULITIS del SUELO DE LA BOCA (espacios submandibulares), de origen DENTAL (anaerobios). Grave: fiebre, dolor, TRISMUS, cuello hinchado. Peligro: ASFIXIA (la lengua se desplaza atrás y arriba) → 1.º ASEGURAR LA VÍA AÉREA (MIR 17, 111).",
   ["Antibiótico: CLINDAMICINA, o PENICILINA + METRONIDAZOL; drenar el absceso (MIR 22, 18 · MIR 11, 140)."],
   img=["OR_T4_fig7_angina_Ludwig.png"],
   det="Boca séptica + fiebre + tumefacción submandibular/suelo de boca + trismus = Ludwig.",
   recuerda="El ABSCESO PERIAMIGDALINO (B1) también da trismus, pero sale TRAS una amigdalitis, abomba el PILAR ANTERIOR y desvía la ÚVULA.")
# --- Cuerpos extraños y angiofibroma
c2(D, T, "CUERPO EXTRAÑO grande en la faringe: dónde se queda, cómo se extrae y qué nervio lesiona si es afilado.",
   "Se queda en el SENO PIRIFORME (no llega al esófago). Si es afilado puede lesionar el NERVIO LARÍNGEO INTERNO (MIR).",
   ["Rx útil si es radioopaco. Extracción con faringoscopio; en niños suelen pasar al estómago y se expulsan solos.",
    "Laríngeo interno = rama SENSITIVA del laríngeo superior: da la sensibilidad de la laringe."],
   img=["OR_T4_fig8_cuerpo_extrano_seno_piriforme.png"])
c2(D, T, "ANGIOFIBROMA NASOFARÍNGEO JUVENIL: paciente, clínica, arteria que lo nutre, diagnóstico, por qué NO se biopsia y tratamiento.",
   "VARÓN ADOLESCENTE con EPISTAXIS DE REPETICIÓN (MIR) + obstrucción nasal y otitis serosa. Tumor BENIGNO más frecuente del cavum; localmente destructivo, más agresivo cuanto más joven. NUTRIDO por la ARTERIA MAXILAR INTERNA → NUNCA BIOPSIAR (sangra muchísimo).",
   ["Diagnóstico: endoscopia (masa ROJO-VIOLÁCEA en el cavum) + TC, RM y angio-RM; arteriografía solo para EMBOLIZAR antes de operar.",
    "Tratamiento: CIRUGÍA con EMBOLIZACIÓN PREVIA. Recidiva 10-40 %."],
   det="Chico joven + epistaxis de repetición + cavum ocupado → angiofibroma: TC + arteriografía, sin biopsia.")
# --- Cavum
c2(D, T, "Cáncer de CAVUM (rinofaringe): por qué es «el raro» de cabeza y cuello (epidemiología, causa, serología, tipo histológico).",
   "Afecta IGUAL a HOMBRES y MUJERES, también a jóvenes; 2 PICOS: 20-30 y > 50 años; típico de CANTÓN (China). NO se relaciona con tabaco ni alcohol → VEB (MIR). Anticuerpos ANTICÁPSIDE del VEB: cribado y detección de recaídas. Tipo más frecuente: CARCINOMA INDIFERENCIADO (63 %, linfoepitelial).",
   [], pista="Cavum = el único de cabeza y cuello que va con VEB, no con tabaco, y que se trata con RADIOTERAPIA.")
c2(D, T, "Cáncer de CAVUM: clínica en orden de frecuencia (MIR 19, 114) y qué hallazgo en un ADULTO obliga a mirar el cavum.",
   "1) ADENOPATÍA CERVICAL (lo más frecuente) 2) OTITIS SEROSA UNILATERAL 3) obstrucción nasal con EPISTAXIS 4) PARES CRANEALES: seno cavernoso (oculomotores, trigémino) y agujero yugular (IX, X, XI).",
   ["Diagnóstico: endoscopia + palpación cervical + TC y RM."],
   det="ADULTO con OSM UNILATERAL de larga evolución (± obstrucción nasal y ganglio) = tumor de cavum hasta que se demuestre lo contrario.",
   recuerda="En un NIÑO la otitis serosa viene de las ADENOIDES (B1); en el ADULTO unilateral, del CAVUM (MIR 22, 67).")
c2(D, T, "Cáncer de CAVUM: tratamiento (¿cirugía o radioterapia?) y supervivencia.",
   "RADIOTERAPIA (no cirugía). Estadios avanzados: QT + RT CONCOMITANTES (MIR 11, 138). Si el tumor se controla pero quedan ganglios → vaciamiento cervical de rescate.",
   ["Supervivencia a 5 años: 25-60 %."])
# --- Orofaringe
c2(D, T, "Cáncer de OROFARINGE: localización más frecuente, paciente, tipo histológico y papel del VPH en el pronóstico.",
   "AMÍGDALA PALATINA; varón > 60 años, fumador y bebedor; CARCINOMA EPIDERMOIDE. VPH SEROTIPO 16 → sobre todo en NO fumadores ni bebedores y con MEJOR PRONÓSTICO (MIR 15, 142 · MIR 14, 210).",
   ["Supervivencia a 5 años: 45 % (mejor si es VPH+)."],
   img=["OR_T4_fig9_carcinoma_amigdala.png"],
   det="Amígdala MÁS GRANDE en UN lado, ulcerada o dura (MIR) → sospecha cáncer.")
c2(D, T, "Cáncer de OROFARINGE: clínica (cómo empieza) y tratamiento (¿se opera el cuello en N0? ¿por qué?).",
   "Empieza con PARESTESIAS FARÍNGEAS → ODINOFAGIA y DISFAGIA (MIR 12, 164) → OTALGIA REFLEJA y ADENOPATÍAS (60 %). Tratamiento: CIRUGÍA del tumor + del CUELLO + RT; el CUELLO se opera SIEMPRE, también en N0, porque el PRONÓSTICO lo marcan los GANGLIOS (MIR).",
   ["Pacientes elegidos: conservar el órgano con QT + RT (cirugía de rescate).",
    "Avanzados: QT + RT combinadas dan más supervivencia que por separado (MIR 19, 111)."])
# --- Hipofaringe
c2(D, T, "Cáncer de HIPOFARINGE: sus 3 zonas, cuál es la más frecuente en España y en Escandinavia, y qué es el síndrome de PLUMMER-VINSON.",
   "SENO PIRIFORME (MIR 22, 12) = el más frecuente en ESPAÑA. ÁREA RETROCRICOIDEA = el más frecuente en ESCANDINAVIA (por el Plummer-Vinson). Pared posterior de la faringe. PLUMMER-VINSON: MUJER con ANEMIA FERROPÉNICA + GLOSITIS ATRÓFICA (lengua lisa) + COILONIQUIA (uñas en cuchara) + MEMBRANAS en hipofaringe y esófago que dan DISFAGIA.",
   [], img=["OR_T4_fig10_carcinoma_seno_piriforme.png"],
   mnemo="Orofaringe → amígdala · Hipofaringe → seno piriforme (Escandinavia: retrocricoideo) · Cavum → Cantón.")
c2(D, T, "Cáncer de HIPOFARINGE: clínica más frecuente, tratamiento y pronóstico.",
   "ADENOPATÍA CERVICAL (60 %) + disfagia, odinofagia, otalgia refleja; si invade la laringe: disfonía, disnea, hemoptisis. Tratamiento: CIRUGÍA (laringofaringuectomía + vaciamiento) con QT/RT. Pronóstico MALO: 20-30 % a 5 años (el peor de la faringe).",
   [], det="Fumador y bebedor + ganglio cervical duro + orofaringe normal → mirar la HIPOFARINGE (seno piriforme).")
c2(D, T, "Tabla 3 (cuadro resumen): diagnóstico diferencial de los principales tumores faríngeos.",
   "HIPOFARINGE: tabaco, alcohol, Plummer-Vinson; pronóstico MALO (20-30 %). OROFARINGE: tabaco, alcohol, VPH 16; 45 % (mejor si VPH+). RINOFARINGE: VEB; RT ± QT. ADENOIDE QUÍSTICO: extensión PERINEURAL. LINFOMA: masa indolora + síntomas B. RABDOMIOSARCOMA: NIÑOS, crecimiento rápido.",
   [], img=["OR_T4_tabla3_tumores_faringe.png"])
# --- Tratamiento oncológico
c2(D, T, "Carcinoma epidermoide de cabeza y cuello: tratamiento del LOCALIZADO (I-II) y del LOCALMENTE AVANZADO (III, IVA, IVB) (figura 11).",
   "LOCALIZADO: CIRUGÍA, RT o BRAQUITERAPIA (igual de eficaces). AVANZADO: equipo multidisciplinar. CIRUGÍA → si MÁRGENES + o INVASIÓN EXTRACAPSULAR: RT + QT con CISPLATINO; si no: RT sola. RT: RT + cisplatino (o cetuximab) concomitante, RT sola, o QT de inducción TPF y luego RT.",
   [], img=["OR_T4_fig11_tto_localmente_avanzado.png"],
   pista="Márgenes positivos / rotura de la cápsula del ganglio tras la cirugía → RT + CISPLATINO.")
c2(D, T, "Carcinoma epidermoide de cabeza y cuello METASTÁSICO: qué das según el tiempo hasta la progresión, el ECOG y el PD-L1.",
   "< 6 MESES (o metastásico de inicio) → NIVOLUMAB o ERBITAX (paclitaxel + cetuximab). > 6 MESES: ECOG 0-1 con PD-L1 ALTO → PEMBROLIZUMAB (± QT); ECOG 0-1 con PD-L1 BAJO → EXTREME (platino + 5FU + cetuximab); ECOG 2 → ERBITAX.",
   ["Anti-PD1 (nivolumab, pembrolizumab): inmunoterapia; quitan el «freno» (PD-L1) que el tumor pone a los linfocitos → funcionan mejor con más PD-L1.",
    "Cetuximab: anti-EGFR, bloquea el receptor que hace crecer al carcinoma epidermoide (es el «BIO»)."],
   mnemo="«Antes de 6 meses, NIVO; después, PEMBRO si hay mucho PD-L1, EXTREME si hay poco; ECOG 2 → ERBITAX».",
   siglas=[ECOG])
# --- Casos
case(D, T + " caso", "Caso (MIR 2022 #18, reescrita) · Varón de 43 años ALÉRGICO A LA PENICILINA, con BOCA SÉPTICA, fiebre, disfagia y edema, eritema y dolor SUBMAXILAR de una semana, sin mejoría con antiinflamatorios ni antibiótico. TC cervical con contraste. ¿Qué sugiere?",
     ["A) Angina de Ludwig", "B) Absceso lingual", "C) Faringitis abscesificada", "D) Quiste dermoide lingual abscesificado"],
     "A) Angina de Ludwig.",
     ["En la TC: varias COLECCIONES (zonas oscuras con borde que capta contraste) en la celda SUBMAXILAR derecha, que se extienden a la rama de la mandíbula y al SUELO DE LA BOCA.",
      "Boca séptica + submaxilar + suelo de boca = Ludwig. Al ser alérgico a penicilina: CLINDAMICINA; y lo primero, asegurar la vía aérea."],
     fimg=["OR_T4_MIR2022_img18_TC_Ludwig.png"])
case(D, T + " caso", "Caso (MIR 2025 #3, reescrita) · Varón de 70 años, exfumador y bebedor. Un mes de molestias faríngeas con exudado amigdalar; antibiótico sin mejoría y test de estreptococo NEGATIVO. Ahora odinofagia, otalgia refleja, leve cambio de voz y ganglio DURO e INDOLORO de 2 cm en el nivel II del mismo lado. ¿Qué sospechas y qué haces?",
     ["A) Bacteria resistente: cultivo con antibiograma", "B) Absceso periamigdalino: urgencias de ORL para drenaje", "C) Cáncer de amígdala palatina: derivación preferente-urgente a ORL", "D) Angina de Plaut-Vincent: biopsia ganglionar para descartar linfoma"],
     "C) Cáncer de amígdala palatina → derivar preferente-urgente a ORL (biopsia y estudio de extensión).",
     ["En la imagen: amígdala izquierda ULCERADA e irregular, distinta de la otra.",
      "A: el test negativo y el fracaso del antibiótico descartan infección bacteriana. B: no hay fiebre, trismus ni úvula desviada. D: no encaja con este perfil ni con los hallazgos."],
     fimg=["OR_T4_MIR2025_img3_ca_amigdala.png"])
case(D, T + " caso", "Caso (MIR 2022 #12, reescrita) · Varón de 62 años, fumador de 1 paquete/día desde hace 30 años: masa laterocervical DERECHA que crece y ODINOFAGIA. Boca, OROFARINGE, nariz y oídos NORMALES. Adenopatía de 4 cm en el nivel III, DURA y ADHERIDA. ¿Diagnóstico según la laringoscopia?",
     ["A) Carcinoma transglótico derecho con adenopatía metastásica", "B) Carcinoma de seno piriforme derecho con adenopatía metastásica", "C) Carcinoma de supraglotis derecha con adenopatía metastásica", "D) Carcinoma de amígdala palatina derecha con adenopatía metastásica"],
     "B) Carcinoma de SENO PIRIFORME derecho (hipofaringe) con adenopatía metastásica.",
     ["Paso a paso: 1) fumador + ganglio duro y adherido = metástasis de un carcinoma epidermoide; 2) la OROFARINGE es NORMAL → fuera D (amígdala); 3) en la imagen la masa está en el SENO PIRIFORME derecho (el «bolsillo» al lado de la laringe), con la SUPRAGLOTIS y la GLOTIS (cuerdas) LIBRES → fuera A y C.",
      "Además, sin disfonía es menos probable la laringe. Ganglio cervical = la forma de presentación MÁS FRECUENTE del cáncer de hipofaringe, y el seno piriforme es su zona más frecuente en España."],
     fimg=["OR_T4_MIR2022_img12_seno_piriforme.png"],
     pista="Ganglio cervical duro en fumador + orofaringe normal → mira la HIPOFARINGE.")
case(D, T + " caso", "Caso (MIR 2019 #111, reescrita) · Sobre el cáncer de cabeza y cuello, señala la INCORRECTA:",
     ["A) La mayoría de tumores de parótida son benignos; ~50 % de los de glándulas salivales menores pueden ser malignos", "B) El VPH se relaciona con tumores de orofaringe en no fumadores ni bebedores", "C) En tumores avanzados, RT y QT son menos eficaces si se dan A LA VEZ tras la cirugía", "D) Al diagnóstico, menos del 10 % tiene metástasis a distancia"],
     "C) Es FALSA: la RT y la QT dadas A LA VEZ (concomitantes) tras la cirugía son MÁS eficaces, no menos.",
     ["Por eso, si tras la cirugía hay márgenes positivos o invasión extracapsular → RT + CISPLATINO concomitantes (figura 11).",
      "B verdadera (VPH 16, orofaringe, no fumadores, mejor pronóstico). A verdadera (regla de glándulas salivales, tema 5). D verdadera: casi todos se diagnostican sin metástasis a distancia; lo que importa son los ganglios."])
c2(D, T + " sorpresa", "🎁 Sorpresa (MIR 2017 #111) · La angina de Ludwig es… A) infección del suelo de la boca y espacios submandibulares, grave por el posible compromiso de la VÍA AÉREA · B) la misma infección, grave por su extensión al SENO CAVERNOSO.",
   "A) Infección del suelo de la boca y espacios submandibulares, grave porque puede COMPROMETER LA VÍA AÉREA.",
   ["La extensión al seno cavernoso es típica de las infecciones de la cara (zona del «triángulo peligroso» nasolabial), no del Ludwig."])

save('cards_t4b2.json')
print(len(cards))
