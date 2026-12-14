# -*- coding: utf-8 -*-
# DM T16 (Top 06) Toxicodermias · CONDENSADO 14 dic: 33 sin ver → tarjetas en formato actual.
# Fuentes: tarjetas viejas, manual AMIR págs. 105-110 (marcas MIR) y Libro Gordo (5 preguntas, PDF 82-84).
from conds import *
import lib2, siglas_dm
lib2.AUTO.update(siglas_dm.DM)
lib2.AUTO.update({"DRESS": "reacción a fármacos con eosinofilia y síntomas sistémicos", "PEGA": "pustulosis exantemática generalizada aguda",
  "UCI": "unidad de cuidados intensivos", "TNF": "factor de necrosis tumoral", "SPEE": "síndrome de la piel escaldada estafilocócica",
  "GOT": "transaminasa (AST; normal &lt; 40 U/l)", "GPT": "transaminasa (ALT; normal &lt; 40 U/l)", "EM": "eritema multiforme"})
D = "MIR::Dermatologia::(Top 06) T16 Toxicodermias::Condensado"
T = "DM_T16 condensado_14dic"
TC = T + " caso"

k(D, T, "TOXICODERMIA: qué es, mecanismo habitual y latencia; y el EXANTEMA MACULOPAPULAR (cómo es, qué NO debe tener y tratamiento).",
  "Cualquier reacción en piel, mucosas o anejos por un FÁRMACO; casi siempre HIPERSENSIBILIDAD RETARDADA (tipo IV, linfocitos T) · Latencia habitual 4-14 DÍAS · MACULOPAPULAR (morbiliforme): la MÁS CLÁSICA; máculas y pápulas que confluyen en tronco y raíz de miembros, SIN clínica sistémica ni analítica alterada · Retirar el fármaco + corticoide sistémico.",
  ["La urticaria aguda por fármacos también es toxicodermia, pero INMEDIATA (T12)",
   "En niños: diferencial con los exantemas virales"],
  conc=["Latencia: tiempo entre empezar el fármaco y la reacción", "Morbiliforme: parecido al sarampión"])

k(D, T, "ERITEMA FIJO MEDICAMENTOSO: lesión, latencia, qué lo caracteriza y tratamiento.",
  "Placa OVAL de centro VIOLÁCEO y borde eritemato-marronáceo · A las 24 h de cada nueva toma reaparece SIEMPRE EN EL MISMO SITIO · Corticoide TÓPICO.",
  ["Variantes raras: múltiple o ampollosa",
   "Caso: cada vez que toma un antiinflamatorio, placa violácea oval en el mismo sitio del dorso de la mano → eritema fijo (no urticaria, eccema numular ni eritema multiforme)"],
  img=["T16_fig1_eritema_fijo.png"], mnemo="Fijo = mismo sitio.",
  det="AINE + a las 24 h placa oval violácea + siempre en el mismo lugar = eritema fijo.")

k(D, T, "SÍNDROME DE STEVENS-JOHNSON / NET: lesión inicial, signo, mucosas, pródromos, corte por superficie (MIR 24, 41), mortalidad y fármacos.",
  "Espectro de la MISMA enfermedad · DIANAS ATÍPICAS → ampollas FLÁCIDAS, erosiones y DESPEGAMIENTO · NIKOLSKY + · MUCOSAS casi SIEMPRE (boca, ojos, genitales; secuelas) · Pródromos: FIEBRE y DOLOR CUTÁNEO · Corte (manual): SSJ < 10 % de superficie despegada, NET (Lyell) ≥ 10 % · NET: mortalidad hasta 50 %, sobre todo INFECCIOSA.",
  ["El Libro Gordo usa SSJ < 10 % y NET > 30 % (10-30 % = superposición): si el caso dice > 30 %, NET seguro",
   "Fármacos: ANTIBIÓTICOS (betalactámicos, SULFAMIDAS como el cotrimoxazol), ANTIEPILÉPTICOS (carbamazepina, fenitoína, lamotrigina) y ALOPURINOL"],
  img=["T16_fig2_NET.png"], mnemo="Las 3 A: Antibióticos, Antiepilépticos, Alopurinol.",
  det="Fármaco de hace 1-2 semanas + fiebre y dolor de piel + dianas atípicas con ampollas + mucosas + Nikolsky + = SSJ/NET.",
  conc=["Diana atípica: solo 2 zonas y bordes mal definidos (la típica tiene 3 anillos)", "Nikolsky: la piel se despega al frotarla"])

k(D, T, "SSJ/NET: manejo (MIR 20, 49; 16, 30) y ficha de los inmunosupresores que se usan.",
  "INGRESO + RETIRADA PRECOZ del fármaco · SOPORTE en UCI o UNIDAD DE QUEMADOS · INMUNOSUPRESOR: corticoides, CICLOSPORINA, INMUNOGLOBULINAS intravenosas o ETANERCEPT (anti-TNF); NO hay consenso sobre cuál es mejor.",
  ["Cómo actúan: frenan a los linfocitos T y los mediadores que matan queratinocitos (las inmunoglobulinas neutralizan señales de muerte celular); riesgo: infecciones",
   "Caso: 10 días tras empezar alopurinol, fiebre, ampollas, erosiones orales, Nikolsky + y 8 % despegado (SSJ) → retirar alopurinol + ingreso en quemados/UCI + inmunosupresor (no alta con antihistamínico ni mantener el fármaco)"])

kc(D, TC, "Caso (MIR 2024 #41, reescrita) · Mujer de 63 años que toma trimetoprim-sulfametoxazol oral por una cistitis. Acude por lesiones en piel y mucosas oral, conjuntival y genital: máculas irregulares oscuras con desprendimiento cutáneo en MÁS DEL 30 % de la superficie. ¿Diagnóstico más probable?",
   ["A) Eritema multiforme", "B) Síndrome de Stevens-Johnson", "C) Necrólisis epidérmica tóxica", "D) Síndrome de hipersensibilidad a fármacos (DRESS)"],
   "C) NECRÓLISIS EPIDÉRMICA TÓXICA.",
   ["Sulfamida + 3 mucosas + despegamiento → espectro SSJ/NET; lo que decide es el % despegado: > 30 % = NET (urgencia: UCI/quemados, retirar el fármaco e inmunosupresor)",
    "❌ B) SSJ → < 10 %",
    "❌ A) eritema multiforme → dianas típicas sin despegamiento, causado por herpes; NO progresa a SSJ/NET",
    "❌ D) DRESS → edema facial, eosinofilia y órganos; sin mucosas, sin dianas ni despegamiento",
    "Fallo previo: mira siempre el % de superficie despegada"])

kc(D, TC, "Caso (MIR 2020 #49, reescrita) · Hombre de 60 años con epilepsia tratada con carbamazepina, con fiebre de 38,8 °C, odinofagia, conjuntivitis y lesiones parduzcas en diana en gran parte del cuerpo que se desprenden al menor roce (> 30 %). ¿Cuadro más probable?",
   ["A) Urticaria aguda farmacológica", "B) Eritema exudativo minor por fármacos", "C) Síndrome de Stevens-Johnson farmacológico", "D) Necrólisis epidérmica tóxica"],
   "D) NET.",
   ["La carbamazepina da DRESS y SSJ/NET: el fármaco no decide, decide la CLÍNICA",
    "Fiebre y odinofagia (pródromos) + conjuntivitis (mucosa) + dianas + despegamiento al roce (Nikolsky +) = SSJ/NET; > 10-30 % → NET",
    "❌ C) SSJ → < 10 % de superficie",
    "❌ B) eritema multiforme → sin despegamiento; la clasificación minor/major está obsoleta",
    "❌ A) urticaria → habones pasajeros, sin despegamiento",
    "Fallo previo: no era DRESS (no hay edema facial, eosinofilia ni hígado; el DRESS no despega ni toca mucosas)"],
   pista="Fármaco que vale para ambos: despegamiento + mucosas = NET; edema facial + eosinofilia + hígado = DRESS.")

k(D, T, "ERITEMA MULTIFORME (MIR 17, 67): causa típica, lesión, Nikolsky, mucosas, tratamiento y diferencias con SSJ/NET.",
  "Causa: RECIDIVAS DE HERPES SIMPLE (fármacos, menos) · DIANAS TÍPICAS MONOMORFAS (todas iguales) en EXTREMIDADES (dorso de manos, codos) · Nikolsky NO · Mucosas: poca (ORAL, ~25 %) · Corticoide TÓPICO · SSJ/NET: FÁRMACOS, dianas ATÍPICAS → ampollas y despegamiento, Nikolsky SÍ, mucosas graves casi siempre, UCI + inmunosupresor.",
  ["Así lo preguntó el MIR 2017 #67: la FALSA era «el SSJ (forma major) no afecta a las mucosas» (SÍ las afecta casi siempre); la clasificación minor/major está OBSOLETA",
   "El eritema multiforme NO progresa a SSJ/NET",
   "Fallo previo: niño con herpes labial de repetición y, 10 días tras un brote, dianas típicas iguales en manos y codos, sin Nikolsky → eritema multiforme, corticoide tópico"],
  img=["T16_fig3_eritema_multiforme.png"],
  det="Herpes labial + 10 días + dianas de 3 anillos todas iguales en manos = eritema multiforme.",
  conc=["Monomorfas: todas las lesiones iguales"])

k(D, T, "DRESS (MIR 20, 6; 19, 74): siglas, clínica, órgano más afectado, LATENCIA, fármacos y tratamiento.",
  "Drug Rash with Eosinophilia and Systemic Symptoms · Exantema morbiliforme EXTENSO + EDEMA FACIAL + FIEBRE + ADENOPATÍAS + EOSINOFILIA (y linfocitos atípicos) + órganos: sobre todo HÍGADO (transaminasas), también riñón, pulmón, miocardio · Latencia LARGA: 2-8 SEMANAS · Fármacos: ANTIEPILÉPTICOS (lamotrigina, carbamazepina, fenitoína), ALOPURINOL, MINOCICLINA · Retirar + CORTICOIDES SISTÉMICOS (respuesta LENTA).",
  ["Sin mucosas, sin dianas y sin despegamiento (eso es SSJ/NET)"],
  img=["T16_fig4_DRESS.png"],
  mnemo="DRESS: Dos a Ocho semanas · Rostro hinchado · Eosinofilia · Sistémico (hígado) · Sin despegamiento.",
  det="Fármaco empezado hace 2-8 semanas + cara hinchada + fiebre y ganglios + eosinofilia + transaminasas altas = DRESS.")

kc(D, TC, "Caso (MIR 2020 #6, reescrita) · Paciente de 25 años con epilepsia que tomaba carbamazepina y fenitoína y hace 2 semanas cambió a LAMOTRIGINA. Desde hace 24 h: EDEMA FACIAL y luego rash maculopapular generalizado, mal estado general, poliadenopatías y fiebre de 38,5 °C. GOT 230 U/l, GPT 253 U/l, GGT 145 U/l, EOSINÓFILOS 1.200/µl. ¿Diagnóstico más probable?",
   ["A) Sarampión", "B) Síndrome DRESS", "C) Síndrome de Stevens-Johnson", "D) Angioedema"],
   "B) DRESS.",
   ["Valores: GOT/GPT normales < 40 U/l; GGT normal < 50 U/l; eosinófilos normales < 500/µl",
    "Antiepiléptico + edema facial + exantema + adenopatías + fiebre + hígado + eosinofilia = DRESS (ya preguntado en 2019)",
    "❌ A) sarampión → no explica la eosinofilia ni el antecedente farmacológico",
    "❌ C) SSJ → dianas, ampollas y mucosas",
    "❌ D) angioedema → edema sin exantema, fiebre, ganglios ni hígado"])

kc(D, TC, "Caso (MIR 2019 #74, reescrita) · Mujer de 27 años que trabaja en una guardería donde 4 niños tienen un cuadro viral con exantema malar marcado. Toma MINOCICLINA 100 mg/día desde hace 1 MES por acné e ibuprofeno los 2 últimos días. Enrojecimiento generalizado, fiebre, EDEMA FACIAL, adenopatías axilares y cervicales; leucocitosis con EOSINOFILIA, leve linfocitosis y transaminasas algo altas. ¿Causa más probable?",
   ["A) Toxina de Staphylococcus aureus", "B) Coxsackie B4", "C) Minociclina", "D) Un virus difícil de filiar, probablemente el de la guardería"],
   "C) MINOCICLINA (DRESS).",
   ["El dato epidemiológico (eritema infeccioso de la guardería) es un DESPISTE",
    "Fármaco empezado hace 1 mes (latencia 2-8 semanas) + edema facial + adenopatías + eosinofilia + hígado = DRESS",
    "El ibuprofeno lleva solo 2 días: latencia demasiado corta",
    "❌ A) toxina estafilocócica → piel escaldada/shock tóxico, sin eosinofilia",
    "❌ B y D) un virus no explica la eosinofilia"])

k(D, T, "PEGA (pustulosis exantemática generalizada aguda): lesión, dónde predomina, a qué se parece, latencia, analítica y tratamiento.",
  "Exantema generalizado de MICROPÚSTULAS ESTÉRILES no foliculares, de predominio en PLIEGUES · Parece una PSORIASIS PUSTULOSA GENERALIZADA · Latencia CORTA (pocos días; típico tras ANTIBIÓTICO) · FIEBRE y NEUTROFILIA · CORTICOIDES SISTÉMICOS.",
  ["La EOSINOFILIA es del DRESS, no de la PEGA",
   "Frente a la psoriasis pustulosa: la PEGA aparece tras un fármaco y se resuelve al retirarlo",
   "Caso: antibiótico hace 3 días + fiebre, neutrofilia y micropústulas estériles en pliegues → PEGA (no impétigo, psoriasis en gotas ni foliculitis)"],
  img=["T16_fig5_PEGA.png"], mnemo="PEGA: Pústulas Estériles en pliegues, Generalizada, Aguda («pega» rápido).",
  det="Antibiótico hace 2-3 días + fiebre + neutrofilia + mil pustulitas en ingles y axilas = PEGA.")

k(D, T, "Toxicodermias ORDENADAS POR LATENCIA (de menor a mayor) con su tratamiento.",
  "1) ERITEMA FIJO: 24 h tras reexponerse → corticoide tópico 2) PEGA: pocos días → corticoide sistémico 3) MACULOPAPULAR: 4-14 días → retirar + corticoide sistémico 4) SSJ/NET: 4-14 días → ingreso, UCI/quemados, inmunosupresor 5) DRESS: 2-8 SEMANAS → corticoide sistémico (lento).",
  ["Eritema multiforme: no es de latencia (sale ~10 días tras un herpes); corticoide tópico",
   "Regla común a las graves: ingreso y retirada del fármaco"],
  mnemo="Cuanto más sistémico, más tarda.")

k(D, T, "DETECCIÓN RÁPIDA · Toxicodermias graves: SSJ/NET vs DRESS vs PEGA vs eritema multiforme (y dónde más sale el Nikolsky).",
  "SSJ/NET → MUCOSAS + DIANAS ATÍPICAS + DESPEGAMIENTO (Nikolsky +), 4-14 días · DRESS → EDEMA FACIAL + EOSINOFILIA + HÍGADO + ganglios, 2-8 semanas, sin mucosas · PEGA → PÚSTULAS en pliegues + NEUTROFILIA, pocos días · EM → HERPES + dianas TÍPICAS iguales, sin Nikolsky.",
  ["Nikolsky +: NET, síndrome de la piel ESCALDADA estafilocócica (sin mucosas, por infección, T6) y PÉNFIGOS (T4)"],
  mnemo="«Niko y NET ESCALDAn al PEN».")

faltan = check('17 Dermatologia::(Top 06) T16 Toxicodermias', 'cards_DM_T16.json')
