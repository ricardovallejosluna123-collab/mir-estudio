# -*- coding: utf-8 -*-
# DM T4 (Top 07) Dermatosis ampollares · CONDENSADO 14 dic: 67 sin ver → tarjetas en formato actual.
# Fuentes: tarjetas viejas, manual AMIR págs. 47-52 (marcas MIR) y Libro Gordo (4 preguntas, PDF 71-72).
from conds import *
import lib2, siglas_dm
lib2.AUTO.update(siglas_dm.DM)
lib2.AUTO.update({"IFD": "inmunofluorescencia directa (biopsia perilesional)", "IFI": "inmunofluorescencia indirecta (anticuerpos en sangre)",
  "C3": "fracción 3 del complemento", "BP180": "antígeno del penfigoide de 180 kDa", "BP230": "antígeno del penfigoide de 230 kDa",
  "Dsg1": "desmogleína 1", "Dsg3": "desmogleína 3", "DH": "dermatitis herpetiforme", "EAA": "epidermólisis ampollar adquirida",
  "HLA": "antígeno leucocitario humano", "IECA": "inhibidores de la enzima convertidora de angiotensina", "DPP-4": "dipeptidil peptidasa 4",
  "HG": "herpes gestationis", "ATP2C1": "gen de una bomba de calcio del queratinocito", "CD20": "proteína de los linfocitos B (diana del rituximab)",
  "G6PD": "glucosa-6-fosfato deshidrogenasa", "SPEE": "síndrome de la piel escaldada estafilocócica", "NET": "necrólisis epidérmica tóxica",
  "DQ2": "variante HLA de la celiaquía", "DQ8": "variante HLA de la celiaquía"})
D = "MIR::Dermatologia::(Top 07) T4 Dermatosis ampollares::Condensado"
T = "DM_T4 condensado_14dic"
TC = T + " caso"
CR = "T4_cuadro_resumen_completo.png"

k(D, T, "Dermatosis AMPOLLARES: qué decide la enfermedad, diferencia PÉNFIGOS vs PENFIGOIDES, cómo se diagnostican y qué es la ACANTOLISIS (MIR).",
  "Lo que decide: el ANTÍGENO DIANA y el NIVEL de la ampolla · Antígeno en los DESMOSOMAS (unión entre queratinocitos) → ampolla INTRAEPIDÉRMICA = PÉNFIGOS · Antígeno en la UNIÓN DERMOEPIDÉRMICA → ampolla SUBEPIDÉRMICA = PENFIGOIDES · Diagnóstico: clínica + histología + IFD (piel PERILESIONAL) + serología.",
  ["ACANTOLISIS = separación de los queratinocitos (fallan los desmosomas): PÉNFIGOS, DARIER y HAILEY-HAILEY (MIR)",
   "Adquiridas = autoanticuerpos; congénitas = déficit de proteínas de la membrana basal"],
  img=["T4_fig2_UDE_esquema.png", "T4_fig3_ampolla_IFD.png"],
  conc=["Desmosoma / desmogleína: el «remache» entre queratinocitos y su proteína (Dsg1 y Dsg3, dianas de los pénfigos)",
        "Subepidérmica: por debajo de toda la epidermis"])

k(D, T, "EPIDERMÓLISIS AMPOLLARES congénitas: 3 tipos según el nivel, la más frecuente, la más grave y tratamiento.",
  "SIMPLES: intraepidérmicas, las MÁS FRECUENTES · JUNTURALES: en la membrana basal (lámina lúcida) · DISTRÓFICAS: en la dermis (sublámina densa), las MÁS GRAVES · Tratamiento: evitar traumatismos e infecciones.",
  ["Piénsalas ante un NIÑO con ampollas por mínimos roces"],
  conc=["Lámina lúcida / densa: capas de la membrana basal; la densa es la más profunda"])

k(D, T, "HAILEY-HAILEY (pénfigo benigno familiar): herencia y gen, dónde salen las lesiones, mucosas, Nikolsky, IFD y tratamiento.",
  "AD, gen ATP2C1 → acantolisis · Adolescentes y adultos: vesículas, ampollas y erosiones con COSTRAS RECURRENTES en PLIEGUES (axilas, submamario, ingles, periné) · Mucosas RESPETADAS · Nikolsky + · IFD NEGATIVA (no hay autoanticuerpos) · Corticoide TÓPICO + antibiótico/antifúngico (a veces toxina botulínica).",
  ["Caso: varón de 28 años con un familiar igual, erosiones con costras en axilas, ingles y periné desde la adolescencia, IFD negativa → Hailey-Hailey (no pénfigo vulgar, foliáceo ni dermatitis herpetiforme)"],
  img=["T4_fig1_hailey_hailey.png"], mnemo="Hereditario + Húmedo (pliegues) + IFD negativa.",
  det="Familiar + erosiones costrosas recurrentes en pliegues + IFD negativa = Hailey-Hailey.")

k(D, T, "PÉNFIGO VULGAR: cómo debuta, mucosas (la más frecuente de las ampollares, MIR 24, 62), lesión cutánea, picor y nivel de la ampolla (MIR).",
  "50-80 % debuta con ESTOMATITIS EROSIVA dolorosa 6-12 MESES antes de la piel · Es la ampollar con afectación MUCOSA más FRECUENTE: oral 70-100 % (trígono retromolar; rara vez encías), faringe/nariz 70-80 %, LARINGE 50 %, conjuntiva 30 % · Piel: AMPOLLAS FLÁCIDAS + erosiones sobre piel NORMAL, SIN PRURITO (MIR) · Ampolla INTRAEPIDÉRMICA SUPRABASAL (MIR), Nikolsky +.",
  ["Frente a un afta: lesiones mal definidas, de bordes irregulares, que tardan en curar",
   "Así lo preguntó el MIR 2024 #62: enfermedad que afecta en ~70-80 % a nariz, boca y orofaringe y en la mitad a la laringe → PÉNFIGO (no penfigoide, policondritis ni sarcoidosis)",
   "Edad media; tronco, cabeza y zonas de roce"],
  img=[CR], pista="Úlceras orales de meses que no curan + luego ampollas flácidas = pénfigo vulgar.",
  conc=["Nikolsky: la piel sana se despega al frotarla", "Trígono retromolar: mucosa detrás del último molar"])

k(D, T, "PÉNFIGO VULGAR: IFD (dónde es positiva, MIR), IFI (MIR), anticuerpos, tratamiento (y el del resistente) y mortalidad.",
  "IFD: IgG INTERCELULAR (sobre la superficie de los queratinocitos), positiva en piel LESIONAL y PERILESIONAL (MIR); no distingue los pénfigos entre sí · IFI positiva en el 75 % (MIR), con título PROPORCIONAL a la actividad · Anti-Dsg3 (± Dsg1) · CORTICOIDES SISTÉMICOS; RITUXIMAB si es dependiente o resistente · Mortalidad 10 %.",
  ["Rituximab: anti-CD20 intravenoso en ciclos; elimina los linfocitos B que fabrican los anticuerpos antidesmogleína; efectos: infecciones y reacción a la infusión (ampliación)"],
  conc=["IFI: busca los autoanticuerpos circulantes en la sangre"])

kc(D, TC, "Caso (MIR 2020 #5, reescrita) · Mujer de 50 años con lesiones dolorosas en lengua, paladar y mucosa oral desde hace 3 meses que no mejoran con tratamientos tópicos; le cuesta comer y ha perdido 7 kg. En las últimas semanas tiene erosiones y alguna costra en el tronco (ver imagen de la boca). Al frotar alrededor de las erosiones, la piel vecina se despega. ¿Qué hallazgo NO esperarías?",
   ["A) Depósitos de IgG y C3 en la membrana basal", "B) Depósitos de IgG y C3 intercelulares", "C) Anticuerpos contra la desmogleína 1", "D) Anticuerpos contra la desmogleína 3"],
   "A) IgG y C3 en la MEMBRANA BASAL (eso es del penfigoide).",
   ["Paso a paso: boca primero durante meses → luego tronco + Nikolsky positivo (la piel se despega al frotar) = PÉNFIGO VULGAR (MIR 20, 5)",
    "En el pénfigo vulgar SÍ hay: IgG/C3 INTERCELULAR (B), anti-Dsg3 (D) y a veces anti-Dsg1 (C)",
    "Lo lineal en la membrana basal es del penfigoide ampolloso (anciano, ampollas tensas, Nikolsky negativo, poca mucosa)",
    "Fallo previo: diagnóstico + IFD → pénfigo vulgar con IgG intercelular; la IgA granular en papilas es de la dermatitis herpetiforme"],
   fimg=["T4_caso9_mucosa_oral.jpg"])

k(D, T, "PÉNFIGO FOLIÁCEO: dónde salen las lesiones, a qué se parece, mucosas, nivel de la ampolla, anticuerpo, IFD y pronóstico.",
  "Áreas SEBORREICAS (cuero cabelludo, cara, centro del tronco): erosiones y COSTRAS sobre base roja, como una «dermatitis SEBORREICA con erosiones» · Mucosas: MUY RARO · Ampolla en la GRANULOSA / SUBCÓRNEA (la más superficial) · Anti-Dsg1 · IFD: IgG intercelular · MEJOR pronóstico de los pénfigos · Corticoides tópicos o sistémicos.",
  ["Fallo previo: lesiones costrosas en cuero cabelludo, cara y tronco central sin boca, Nikolsky + → nivel subcórneo, foliáceo (suprabasal es del vulgar y del paraneoplásico, que sí tienen mucosas)"],
  mnemo="Foliáceo = fino como un folio (superficial) + sin boca.",
  det="Boca durante meses + ampollas flácidas = VULGAR · «seborreica con costras» sin boca = FOLIÁCEO (ambos Nikolsky + e IgG intercelular).")

k(D, T, "PÉNFIGO IATROGÉNICO: fármacos CON y SIN grupo tiol, clínica, tratamiento y recuperación.",
  "Con TIOL (80 %): PENICILAMINA, CAPTOPRIL, sales de ORO · Sin tiol: antibióticos (β-lactámicos), pirazolonas, nifedipino, otros IECA · Clínica como el FOLIÁCEO (pero con mucosas) · RETIRAR EL FÁRMACO · Recuperación espontánea: con tiol 40-50 %, sin tiol 15 %.",
  ["Caso: mujer con artritis reumatoide tratada con penicilamina, erosiones costrosas en cara y tronco, Nikolsky + y acantolisis subcórnea → retirar la penicilamina (no rituximab, dapsona ni plasmaféresis)"],
  mnemo="Tiol = P-C-O: Penicilamina, Captopril, Oro.",
  conc=["Grupo tiol: grupo químico con azufre (SH)"])

k(D, T, "PÉNFIGO PARANEOPLÁSICO: tumores, clínica, histología, qué lo distingue en la IFD, tratamiento y pronóstico.",
  "LINFOMAS, sarcomas, TIMOMAS · ESTOMATITIS INTENSA + lesiones POLIMORFAS (máculas, pápulas, ampollas) en la parte superior del cuerpo y PALMOPLANTARES · Suprabasal + dermatitis de interfase · IFD: IgG INTERCELULAR + en la MEMBRANA BASAL (ataca los 2 niveles) · Resistente: quitar el tumor, inmunosupresores, plasmaféresis · La mayoría MUERE.",
  ["Fallo previo: varón con linfoma no Hodgkin, estomatitis grave y lesiones polimorfas palmoplantares resistentes a corticoides → paraneoplásico (la mortalidad del 10 % es del vulgar)"],
  pista="Linfoma + boca destrozada + lesiones polimorfas en palmas = pénfigo paraneoplásico.",
  conc=["Dermatitis de interfase: inflamación en la unión dermoepidérmica", "Plasmaféresis: filtrar el plasma para quitar anticuerpos"])

k(D, T, "PENFIGOIDE AMPOLLOSO (MIR 26, 19; 17, 10; 14, 215): frecuencia, paciente, dónde, lesión, picor y FASE URTICARIAL.",
  "La ampollar AUTOINMUNE MÁS FRECUENTE · ANCIANO (MIR) · Abdomen y cara interna de brazos y muslos (flexuras) · AMPOLLAS TENSAS sobre piel URTICARIFORME, con PRURITO; Nikolsky − · Suele empezar con una FASE URTICARIAL (placas rojas que pican, SIN ampollas) que puede durar meses.",
  ["Penfigoides (ampolloso, de membranas mucosas, gestacional) = ampolla SUBEPIDÉRMICA, TENSA, Nikolsky NEGATIVO",
   "Anciano con picor y placas urticariformes que NO se van → sospechar penfigoide (biopsia + IFD); la urticaria verdadera cambia en horas"],
  img=["T4_fig5_penfigoide_ampollar.png"],
  mnemo="Penfigoide = Pegado a la basal + Piel tensa + Prurito.",
  conc=["Urticariforme: parecido a habones", "Ampolla tensa: de techo grueso, no se rompe fácil"])

k(D, T, "PENFIGOIDE AMPOLLOSO: mucosas, histología, sangre, IFD, IFI y diana, tratamiento, pronóstico y FÁRMACOS que lo causan.",
  "Mucosas: tardías y raras (oral 10-30 %) · Ampolla SUBEPIDÉRMICA con EOSINÓFILOS; eosinofilia en sangre en el 50 % · IFD: IgG y/o C3 LINEAL en la membrana basal · IFI + en el 75 %: contra el HEMIDESMOSOMA (BP180 y BP230) · Corticoides TÓPICOS de muy alta potencia o SISTÉMICOS (0,5 mg/kg/día) ± inmunosupresores · Autolimitado · Fármacos: GLIPTINAS (inhibidores de la DPP-4: sitagliptina, vildagliptina).",
  ["Las guías actuales no recomiendan empezar con dosis tan altas como 1 mg/kg (comentario del Libro Gordo, MIR 2017 #10)"],
  det="Anciano (diabético con gliptina) + prurito + ampollas tensas en abdomen y flexuras + Nikolsky − + IgG/C3 lineal = penfigoide ampolloso.",
  conc=["Hemidesmosoma: ancla la célula basal a la membrana basal; BP180 y BP230 son sus proteínas"])

kc(D, TC, "Caso (MIR 2026 #19, reescrita) · Hombre de 79 años con insuficiencia cardiaca leve, HTA, dislipemia y DM2 (valsartán, simvastatina, metformina). Picor generalizado intenso de > 6 meses que no cede con antihistamínicos. Lesiones polimorfas urticarianas, excoriadas y descamativas en abdomen y extremidades, sin cara (ver imagen). Biopsia: intenso infiltrado de EOSINÓFILOS SUBEPIDÉRMICO con eosinófilos alineados en la unión dermoepidérmica. ¿Actitud?",
   ["A) Subir los antihistamínicos hasta 4 veces la dosis de ficha técnica", "B) Prednisona oral 0,5-0,75 mg/kg/día", "C) Ivermectina oral", "D) Suspender toda su medicación e iniciar metilprednisolona y dexclorfeniramina parenterales"],
   "B) PREDNISONA ORAL 0,5-0,75 mg/kg/día.",
   ["Anciano + picor de meses + placas urticarianas sin ampollas + eosinófilos subepidérmicos = PENFIGOIDE AMPOLLOSO en FASE URTICARIAL; extenso → corticoides sistémicos de 1.ª línea",
    "❌ A) antihistamínicos a dosis cuádruple → son de la urticaria crónica; no actúan sobre la causa",
    "❌ C) ivermectina → no hay surcos, ni lesiones en muñecas, interdigitales o genitales, ni convivientes con picor",
    "❌ D) demasiado drástico: no toma el fármaco típico (gliptinas), y no hace falta tratamiento intravenoso urgente"],
   fimg=["T4_caso9b2_abdomen.jpg"], pista="Anciano con picor y placas urticarianas que no ceden + eosinófilos subepidérmicos → penfigoide → corticoide.")

kc(D, TC, "Caso (MIR 2017 #10, reescrita) · Mujer de 80 años con HTA, dislipemia y artrosis (enalapril/hidroclorotiazida, simvastatina y algún paracetamol) con lesiones PRURIGINOSAS en tronco y extremidades de 2 semanas, extensas, con erosiones, sin afectación de mucosas. Estable y sin fiebre. ¿Opción correcta?",
   ["A) En la biopsia de una lesión reciente esperarías espongiosis, vesículas espongióticas y eosinófilos",
    "B) Es una pustulosis exantemática aguda generalizada: amoxicilina-clavulánico oral",
    "C) Sospecha de ampollar autoinmune: biopsia para IFD, ingreso y prednisona 1 mg/kg/día",
    "D) Sospecha de eccema diseminado: biopsia con hematoxilina-eosina y prednisona 1 mg/kg/día"],
   "C) Sospecha de AMPOLLAR AUTOINMUNE (penfigoide): biopsia con IFD + ingreso + corticoide.",
   ["Anciana + picor + lesiones extensas sin mucosas → penfigoide; tan extenso → ingresar para estudio y tratamiento",
    "❌ A) es la histología de la fase eccematosa inicial del penfigoide: por eso la pregunta fue controvertida",
    "❌ B) la PEGA son pústulas pequeñas con fiebre y se trata retirando el fármaco; nunca con antibiótico",
    "❌ D) el diagnóstico de la ampollar se hace con IFD, no solo con hematoxilina-eosina",
    "Hoy: corticoide tópico de muy alta potencia o sistémico a 0,5 mg/kg/día (el Libro Gordo lo comenta)"],
   conc=["PEGA: pustulosis exantemática aguda generalizada (toxicodermia, T16)"])

k(D, T, "PÉNFIGO VULGAR vs PENFIGOIDE AMPOLLOSO: diferencias en edad, ampolla, Nikolsky, mucosas, picor e IFD.",
  "VULGAR: EDAD MEDIA, ampolla FLÁCIDA, Nikolsky +, MUCOSAS SÍ (la más frecuente, debuta en boca), SIN prurito, IgG INTERCELULAR · PENFIGOIDE: ANCIANO, ampolla TENSA, Nikolsky −, mucosas RARAS y tardías (oral 10-30 %), CON PRURITO, IgG/C3 LINEAL en la membrana basal.",
  [], img=[CR], pista="Flácida + boca = pénfigo · tensa + picor + anciano = penfigoide.")

k(D, T, "PENFIGOIDE DE MEMBRANAS MUCOSAS (cicatricial): mucosas por orden, qué lo distingue en la ENCÍA, afectación OCULAR, IFD y tratamiento.",
  "Boca (60-90 %) > CONJUNTIVA (40-65 %) > laringe; piel en el 30 % · Afecta las ENCÍAS (gingivoestomatitis), al contrario que el pénfigo vulgar; al curar deja un RETICULADO blanco (diferencial: liquen plano oral erosivo) · Ojo: conjuntivitis crónica, SIMBLÉFARON, anquilobléfaron, triquiasis, úlceras → CEGUERA · ANCIANO; deja CICATRICES y fibrosis.",
  ["IFD como el ampolloso pero A MENUDO NEGATIVA; IFI no siempre positiva (lámina lúcida)",
   "Tratamiento: corticoides tópicos/sistémicos, inmunosupresores y cirugía de secuelas",
   "Es la 2.ª ampollar con más mucosa (tras el pénfigo vulgar)"],
  det="Anciana con erosiones en las ENCÍAS que curan con red blanca + ojo pegado al párpado (simbléfaron) + Nikolsky − = penfigoide de membranas mucosas.",
  conc=["Simbléfaron: el párpado se pega al globo ocular; anquilobléfaron: se pegan los bordes de los párpados",
        "Triquiasis: pestañas que rozan el ojo"])

k(D, T, "PENFIGOIDE GESTACIONAL (herpes gestationis): cuándo, dónde, lesión, IFD, factor HG, tratamiento, evolución, neonato y recurrencia.",
  "EMBARAZO (no es un herpes) · PERIUMBILICAL y piernas · vesículas MUY PRURIGINOSAS · Subepidérmica con eosinófilos · IFD: C3 en la LÁMINA LÚCIDA (± IgG); factor HG = IgG antimembrana basal (hemidesmosoma) · Corticoides + antihistamínicos · INVOLUCIONA TRAS EL PARTO · 5 % de NEONATOS con lesiones · REBROTA en nuevos embarazos.",
  ["Mucosas raras (20 %)",
   "La erupción MÁS FRECUENTE del embarazo NO es esta: son las PÁPULAS Y PLACAS URTICARIFORMES del embarazo (IFD NEGATIVA)"],
  img=["T4_fig6_penfigoide_gestacional.png"],
  mnemo="Gravidez, Guirnalda alrededor del ombligo, Gran prurito.")

k(D, T, "DERMATITIS HERPETIFORME (Duhring-Brocq): con qué enfermedad va, % con clínica intestinal y con biopsia alterada (MIR 15, 145), HLA, paciente y lesiones.",
  "Manifestación cutánea ESPECÍFICA de la ENFERMEDAD CELÍACA · Clínica intestinal solo en el 30 % (MIR), pero biopsia intestinal alterada en el 90 % (MIR 15, 145) · HLA DQ2 y DQ8 · JOVEN · Pápulas-vesículas y COSTRAS SIMÉTRICAS en CODOS, RODILLAS y zona LUMBOSACRA con PRURITO intenso · mucosas raras.",
  [], img=["T4_fig7_dermatitis_herpetiforme.png"], mnemo="Dos codos y dos rodillas (simétrica).",
  det="Joven + picor feroz + vesículas excoriadas simétricas en codos, rodillas y sacro = dermatitis herpetiforme.")

k(D, T, "DERMATITIS HERPETIFORME: histología, IFD (MIR), serología, tratamiento y qué cura la dieta sin gluten (MIR). Ficha de la dapsona.",
  "Ampolla subepidérmica con MICROABSCESOS de neutrófilos y eosinófilos en las PAPILAS dérmicas · IFD: IgA GRANULAR (+ C3) en las PAPILAS (MIR) · Anti-TRANSGLUTAMINASA y antiendomisio + · DAPSONA + DIETA SIN GLUTEN; la dieta CURA la piel Y el intestino (MIR) y permite bajar la dapsona · Buen pronóstico.",
  ["Dapsona: sulfona oral diaria que frena a los NEUTRÓFILOS de los microabscesos; para DH e IgA lineal; efectos: ANEMIA HEMOLÍTICA y metahemoglobinemia (sobre todo con déficit de G6PD) (ampliación)",
   "Caso: varón de 25 años con vesículas pruriginosas simétricas en codos, rodillas y sacro y microabscesos papilares → DH con IgA granular"],
  mnemo="IgA Granular de Gluten.", conc=["Papilas dérmicas: «dedos» de dermis que suben hacia la epidermis"])

k(D, T, "DERMATOSIS IgA LINEAL: edad (su particularidad en niños), lesión característica, IFD, desencadenantes y tratamiento.",
  "Adultos y NIÑOS: es la ÚNICA ampollar ADQUIRIDA del niño (dermatosis ampollar crónica de la infancia) · Placas rojas con ampollas en la periferia en «COLLAR DE PERLAS» · Subepidérmica con IgA LINEAL en la membrana basal · VANCOMICINA, vacunas, neoplasias · DAPSONA o corticoides.",
  ["Caso: niña de 5 años con placas con ampollas periféricas en collar de perlas e IgA lineal → dapsona (no rituximab, ni solo dieta sin gluten, ni ivermectina)"],
  pista="Niño con ampollas autoinmunes = IgA lineal.")

k(D, T, "EPIDERMÓLISIS AMPOLLAR ADQUIRIDA (EAA): dónde y cómo son las lesiones, cómo curan, mucosa, IFD y diana.",
  "FRAGILIDAD: ampollas, erosiones y cicatrices en zonas de TRAUMATISMO (dorso de manos, pies, codos) · curan con CICATRICES y QUISTES DE MILIUM · suele tocar la mucosa ORAL · Subepidérmica con IgG en la membrana basal · Anticuerpos contra el COLÁGENO VII (lámina DENSA).",
  [], pista="Ampollas en zonas de roce que curan con milium + IgG en la basal = EAA → colágeno VII.",
  conc=["Colágeno VII: fibrillas de anclaje que sujetan la membrana basal a la dermis",
        "Quistes de milium: bolitas blancas de queratina"])

k(D, T, "DATOS CLAVE · NIKOLSKY e IFD de todas las ampollares (y dónde más sale el Nikolsky).",
  "Nikolsky + → PÉNFIGOS y HAILEY-HAILEY (intraepidérmicas) · Nikolsky − → todas las SUBEPIDÉRMICAS · IFD: INTERCELULAR = pénfigos · LINEAL = penfigoides (IgG/C3), IgA lineal (IgA) y EAA (IgG) · GRANULAR en papilas = DH · intercelular + basal = paraneoplásico · NEGATIVA = Hailey-Hailey (y a menudo el de membranas mucosas).",
  ["Nikolsky fuera del T4: también en la NET y en el SPEE (T16 y T6)",
   "La fase urticarial del penfigoide se parece a la urticaria (T12), pero no se va y acaba con ampollas"],
  img=[CR, "T4_fig3_ampolla_IFD.png"],
  mnemo="«Niko y NET ESCALDAn al PEN» (Nikolsky: NET, escaldada, pénfigos).")

k(D, T, "DATOS CLAVE · mucosas (orden), la más frecuente, tratamientos «de pregunta», fármacos que las causan y dianas.",
  "Mucosas: 1.º PÉNFIGO VULGAR (MIR 24, 62) · 2.º PENFIGOIDE DE MEMBRANAS MUCOSAS · raras en el ampolloso y el gestacional · Más frecuente: PENFIGOIDE AMPOLLOSO · Niño = IgA LINEAL · Tratamientos: RITUXIMAB = vulgar resistente; DAPSONA = DH e IgA lineal; RETIRAR FÁRMACO = iatrogénico; QUITAR TUMOR = paraneoplásico; DIETA SIN GLUTEN = DH.",
  ["Fármacos: TIOL (penicilamina, captopril, oro) → pénfigo · GLIPTINAS → penfigoide · VANCOMICINA → IgA lineal",
   "Dianas: Dsg1 y Dsg3 (pénfigos) · BP180/BP230 (penfigoide) · COLÁGENO VII (EAA) · TRANSGLUTAMINASA (DH)"],
  img=[CR])

faltan = check('17 Dermatologia::(Top 07) T4 Dermatosis ampollares', 'cards_DM_T4.json')
