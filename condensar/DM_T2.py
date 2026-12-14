# -*- coding: utf-8 -*-
# DM T2 (Top 03) Manifestaciones sistémicas · CONDENSADO 14 dic: 113 sin ver → tarjetas en formato actual.
# Fuentes: tarjetas viejas (DM_OR_sin_ver.json), manual AMIR págs. 17-38 (marcas MIR) y Libro Gordo (7 preguntas, PDF 67-70).
from conds import *
import lib2, siglas_dm
lib2.AUTO.update(siglas_dm.DM)
D = "MIR::Dermatologia::(Top 03) T2 Manifestaciones sistemicas::Condensado"
T = "DM_T2 condensado_14dic"
TC = T + " caso"

# ───────────── PORFIRIAS ─────────────
k(D, T, "PORFIRIAS: ¿qué son, qué enzima de la vía del hemo falla en cada una (en orden) y por qué todas tiñen la orina?",
  "Fallo de una enzima de la vía del hemo → se acumula lo que hay ANTES de la enzima rota (precursores o porfirinas) · Orina rojiza o violácea = denominador común de todas · Piel SIEMPRE fotodistribuida.",
  ["Orden de la vía: ALA sintasa (paso inicial, la que activan los desencadenantes) → ALA deshidratasa = ALAd (Doss/plumboporfiria) → PBG desaminasa = PAI → uroporfirinógeno III cosintetasa = PEC (Günther) → UROD = PCT → coproporfirinógeno oxidasa = coproporfiria hereditaria → protoporfirinógeno oxidasa = variegata → ferroquelatasa = PE",
   "Casi todas genéticas; las 2 ADQUIRIDAS: PCT y ALAd",
   "Las manifestaciones cutáneas dependen de las propiedades físico-químicas del metabolito acumulado (Recuerda del manual)"],
  img=["T2_fig13_via_hemo.png"],
  mnemo="Las 2 primeras (ALAd, PAI) = agudas puras · las 2 del final de la vía hepática (coproporfiria, variegata) = mixtas · PEC, PCT y PE = cutáneas.",
  conc=["Vía del hemo: cadena de enzimas que fabrica el hemo (pigmento de la hemoglobina); cada porfiria es el fallo de una de ellas",
        "Fotodistribuido: en zonas expuestas al sol (cara, escote, dorso de manos), respetando lo cubierto"])

k(D, T, "Porfirias (Tabla 14): las 3 más frecuentes, la aguda más frecuente, cuáles son hepáticas/eritropoyéticas (y cuándo debutan) y dónde se miden las porfirinas.",
  "1.ª PCT · 2.ª PAI (la AGUDA más frecuente) · 3.ª PE (la más frecuente en NIÑOS) · Hepáticas (ALAd, PAI, PCT, coproporfiria, variegata) → tras la PUBERTAD · Eritropoyéticas (PEC y PE) → desde la INFANCIA.",
  ["Porfirinas en ORINA: aumentadas en todas",
   "En HECES y SANGRE: solo en las que tienen piel (PEC, PCT, mixtas, PE); en ALAd y PAI son normales",
   "Clínica: ALAd y PAI = aguda · PCT, PEC, PE = cutánea · coproporfiria y variegata = mixta",
   "La ALAd es rarísima: nunca es «la aguda más frecuente»"],
  img=["T2_tabla14_porfirias.png"], mnemo="Las 3 P en orden: PCT, PAI, PE.",
  conc=["Porfiria hepática: la enzima falla en el hígado (síntomas tras la pubertad); eritropoyética: falla en la médula ósea (desde la infancia)"])

k(D, T, "Regla de oro de los casos de porfiria: ¿cuáles dan solo PIEL, solo CRISIS o AMBAS, y por qué las agudas no tienen piel?",
  "Solo piel: PCT, PEC, PE · Solo crisis: PAI, ALAd · Piel + crisis (MIXTAS): variegata y coproporfiria hereditaria.",
  ["Por qué: en PAI y ALAd la enzima rota está al PRINCIPIO de la vía → se acumulan ALA y PBG, que son LINEALES, no absorben luz (sin piel) pero son neurotóxicos (crisis)",
   "Las porfirinas son CIRCULARES, absorben luz → fototoxicidad → piel",
   "Las cutáneas NO hacen crisis aguda (PEC y PE pueden tener síntomas viscerales, pero no la crisis)"],
  mnemo="Lineal = sin luz = sin piel · Circular = con luz = con piel.",
  det="Ampollas fotodistribuidas + ingresos por dolor abdominal sin diagnóstico = porfiria MIXTA (variegata).",
  conc=["ALA y PBG: precursores lineales del inicio de la vía; tóxicos para los nervios",
        "Porfirina: molécula circular intermedia; absorbe luz y daña la piel expuesta"])

k(D, T, "CRISIS AGUDA DE PORFIRIA: tríada, síntoma más frecuente, cómo es la exploración abdominal y por qué.",
  "Tríada: 1) DOLOR ABDOMINAL intenso (el más frecuente) con abdomen ANODINO (sin peritonismo), náuseas, vómitos, estreñimiento 2) NEUROPATÍA periférica axonal sensitivo-motora (puede llegar a cuadriparesia y parálisis respiratoria, como un Guillain-Barré) 3) PSIQUIÁTRICAS/neurológicas: confusión, convulsiones, alucinaciones, psicosis.",
  ["Misma clínica en todas las agudas y con RIESGO VITAL",
   "Además: disautonomía simpática (HTA, taquicardia, agitación) e hiponatremia (se postula SIADH)",
   "Sin peritonismo porque el daño es NEUROVISCERAL (ALA/PBG sobre nervios), no inflamación del peritoneo",
   "Sospechar ante todo dolor abdominal o síntoma neurovisceral no filiado: suele haber años de retraso diagnóstico"],
  pista="Dolor abdominal brutal con abdomen blando + HTA/taquicardia + neuropatía o psicosis = crisis de porfiria.",
  conc=["SIADH: retiene agua y baja el sodio (hiponatremia)"])

k(D, T, "Desencadenantes de la crisis aguda de porfiria (Tabla 15, MIR 15, 92): los 5 grupos y por qué la mujer hace crisis premenstruales.",
  "Todos ACTIVAN la ALA sintasa 1 hepática → más ALA y PBG · 1) FÁRMACOS porfirogénicos (benzodiacepinas, inductores del citocromo P450) 2) DROGAS (alcohol, cannabis) 3) HORMONAS: PROGESTERONA y derivados (fase lútea, anticonceptivos) 4) DIETA hipocalórica y pobre en glúcidos 5) Estrés e infecciones.",
  ["Fase lútea = 2.ª mitad del ciclo (sube la progesterona) → crisis premenstruales o con anticonceptivos",
   "Por eso el tratamiento lleva GLUCOSA (frena la ALA sintasa 1)"],
  img=["T2_tabla15_desencadenantes.png"],
  conc=["ALA sintasa 1: primera enzima de la vía en el hígado",
        "Citocromo P450: enzimas hepáticas que metabolizan fármacos; sus inductores consumen hemo y empujan a fabricar más ALA sintasa"])

k(D, T, "Crisis aguda de porfiria: prueba de CRIBADO, reactivo de Ehrlich, confirmación y cómo recoger las muestras.",
  "Cribado: PBG y ALA en ORINA (suben rápido en la crisis) · Ehrlich: la orina vira a ROSA intenso (por el PBG) · Confirmación: estudio GENÉTICO (y actividad enzimática; sirve también para detectar familiares).",
  ["Orina, sangre y heces PROTEGIDAS DE LA LUZ (falsos negativos) y, si se puede, ANTES del hem arginato",
   "En asintomáticos las muestras pueden ser normales: no sirven para descartar",
   "Así lo preguntó el MIR 2023 #35: mujer joven con dolor abdominal catamenial «operada de endometriosis» sin mejoría, dolor generalizado y debilidad (neuropatía), depresión, Na 132 → comprobar que se hizo PBG y ALA en orina (no gen MEFV, ni antimitocondriales, ni calprotectina)"],
  img=["T2_caso_ehrlich_tubos.jpg"],
  conc=["Reactivo de Ehrlich: p-dimetilaminobenzaldehído en ácido clorhídrico; con PBG vira a rosa",
        "Catamenial: que coincide con la menstruación"])

k(D, T, "Tratamiento de la crisis aguda de porfiria (de elección y cómo actúa), de mantenimiento y único curativo.",
  "Retirar el desencadenante + SUERO GLUCOSADO (frena la ALA sintasa 1) + HEM ARGINATO intravenoso = de ELECCIÓN (MIR 19, 16) · Mantenimiento (crisis frecuentes): GIVOSIRÁN · Curativo: TRASPLANTE HEPÁTICO (solo refractarios).",
  ["Hem arginato: aporta hemo, que frena la ALA sintasa 1 por RETROALIMENTACIÓN → bajan ALA y PBG; remisión rápida",
   "Se empieza con el PBG urinario alto, SIN esperar a la genética",
   "Givosirán: ARN de interferencia que apaga la ALA sintasa 1 hepática; previene crisis",
   "Ojo: «ALAd» es una porfiria, no un fármaco"],
  pista="Crisis de porfiria → glucosa + hem arginato intravenoso.",
  conc=["Hem arginato: hemo (producto final de la vía) por vía intravenosa"])

k(D, T, "PAI («porfiria sueca») y déficit de ALA deshidratasa (ALAd, porfiria de Doss): datos clave de cada una.",
  "PAI: la aguda más frecuente (2.ª global); crisis SIN piel; debuta tras la PUBERTAD, más en MUJERES; la mayoría de portadores NUNCA hace crisis · ALAd: aguda rarísima, casi siempre SECUNDARIA (DM, ERC, alcohol, tabaco, PLOMO = plumboporfiria).",
  ["PAI con crisis recurrentes → riesgo de ERC, cirrosis y hepatocarcinoma (MIR 23, 135)",
   "PAI: herencia AD con baja penetrancia (necesita desencadenante) (ampliación, no viene en el manual)",
   "Las que debutan en la INFANCIA son las eritropoyéticas (PEC, PE), no la PAI",
   "Plumboporfiria: su causa se trata quelando el plomo (edetato), pero la CRISIS se trata igual: glucosa + hem arginato"])

kc(D, TC, "Caso (MIR 2026 #20, reescrita) · Mujer de 35 años que toma anticonceptivos orales. Unos días después de un ingreso por dolor abdominal sin diagnóstico (ha tenido otros ingresos iguales) le salen las lesiones de la imagen en el dorso de las manos y el cuello. Dice que lesiones parecidas le salen con el sol y con mínimos golpes. ¿Diagnóstico más probable?",
   ["A) Porfiria aguda intermitente", "B) Porfiria variegata", "C) Porfiria cutánea tarda", "D) Déficit de ALA deshidratasa"],
   "B) PORFIRIA VARIEGATA (mixta: piel + crisis).",
   ["Imagen: ampollas y erosiones en zonas fotoexpuestas con fragilidad → hay PORFIRINAS (piel)",
    "Ingresos repetidos por dolor abdominal sin causa = CRISIS AGUDAS; el anticonceptivo (progesterona) la desencadena",
    "Piel + crisis = MIXTA (variegata o coproporfiria hereditaria) (MIR 26, 20)",
    "❌ A) PAI y ❌ D) ALAd → se descartan porque NO tienen piel",
    "❌ C) PCT → se descarta porque, aunque es la más frecuente y tiene la misma piel, NO hace crisis"],
   fimg=["T2_caso_porfiria_mixta.jpg"], pista="Piel sola → PCT · crisis sola → PAI · piel + crisis → variegata.")

kc(D, TC, "Caso (MIR 2019 #16, reescrita) · Pintor de 30 años con dolor abdominal y parestesias en las extremidades. Agitado, PA 185/100 mmHg, FC 120 lpm. A su orina (tubo A) se le añade reactivo de Ehrlich y cambia de color (tubo B, imagen). En espera de la confirmación, ¿actitud terapéutica más correcta?",
   ["A) Soluciones glucosadas y hem arginato intravenoso", "B) Edetato cálcico disódico intravenoso", "C) Fenoxibenzamina y después labetalol", "D) Sustitución enzimática con agalsidasa alfa"],
   "A) SUERO GLUCOSADO + HEM ARGINATO intravenoso.",
   ["Valores: PA normal < 140/90 mmHg; FC normal 60-100 lpm",
    "Tubo B rosa con Ehrlich = PBG en orina → crisis de porfiria aguda (PAI); el tratamiento se empieza sin esperar a la genética",
    "❌ B) edetato → es el quelante del PLOMO: el pintor invita a pensar en plumbismo, pero el Ehrlich positivo apunta a PBG",
    "❌ C) fenoxibenzamina → es para el FEOCROMOCITOMA (HTA + taquicardia engañan, pero no explica Ehrlich ni neuropatía)",
    "❌ D) agalsidasa → es para la enfermedad de FABRY",
    "Flebotomías e hidroxicloroquina a dosis bajas son de la PCT, no de la crisis"],
   fimg=["T2_caso_ehrlich_tubos.jpg"], pista="Ehrlich rosa → hem arginato.",
   conc=["Fabry: enfermedad de depósito lisosomal (déficit de alfa-galactosidasa) con dolor en manos y angioqueratomas"])

k(D, T, "PORFIRIA CUTÁNEA TARDA (PCT): enzima, causas, hallazgo hepático, clínica, rasgo característico, histología y riesgo.",
  "La porfiria MÁS FRECUENTE (MIR 11, 132): déficit ADQUIRIDO de UROD hepática en predispuestos · Causas: VHC, ALCOHOL, HEMOCROMATOSIS → casi todos con HIERRO hepático ↑ (hepcidina baja) · Ampollas y erosiones en DORSO DE MANOS con FRAGILIDAD + HIPERTRICOSIS malar y periorbitaria · NO hace crisis.",
  ["Mecanismo: la luz activa las porfirinas en la unión dermoepidérmica → ampolla",
   "Histología: ampolla SUBEPIDÉRMICA con depósitos PAS (+) en la pared y alrededor del plexo vascular dérmico superficial (MIR 12, 171)",
   "Riesgo aumentado de HEPATOCARCINOMA",
   "Cribado: porfirinas en orina, sangre y heces; también aparece en la ERC"],
  img=["T2_caso_porfiria_mixta.jpg"],
  mnemo="Las 3 H: Hepatitis C/alcohol/Hemocromatosis (causas) · Hierro hepático ↑ · Hipertricosis.",
  det="Varón con VHC o alcohol + ampollas en el dorso de las manos + vello en los pómulos, sin dolor abdominal = PCT.",
  conc=["Hepcidina: hormona hepática que frena la absorción de hierro; si baja, se acumula hierro",
        "PAS (+): se tiñe de rosa-magenta con la tinción PAS en la biopsia"])

k(D, T, "PCT: tratamiento si no se corrige la causa (1.ª y 2.ª línea), cómo actúa cada uno y ficha de los antipalúdicos.",
  "Corregir VHC, alcohol e hierro · 1.ª: FLEBOTOMÍAS (bajan el hierro hepático → sube la actividad de UROD, y bajan las porfirinas) · 2.ª: ANTIPALÚDICOS a DOSIS BAJAS (cloroquina, hidroxicloroquina).",
  ["Antipalúdicos en la PCT: QUELANTES (se unen a las porfirinas y las sacan del hígado) + FOTOPROTECTORES; vía oral; alta eficacia",
   "A dosis ALTAS EMPEORAN la PCT; efecto adverso a largo plazo: retinopatía; en la artritis psoriásica pueden empeorar la piel",
   "Estos tratamientos SOLO sirven en la PCT (no en la crisis aguda)"],
  trampa="Flebotomías o hidroxicloroquina como opción para una crisis aguda: FALSO, son de la PCT.",
  conc=["Flebotomía: sangría terapéutica (~450 ml cada cierto tiempo) para bajar el hierro"])

k(D, T, "Porfirias eritropoyéticas: PEC (Günther) vs PE (protoporfiria): frecuencia, primer signo, piel, extracutáneo y por qué la PE no hace ampollas.",
  "PEC: la MÁS GRAVE, debut precoz (hasta hydrops fetal); 1.er signo: manchas rojas en el PAÑAL; piel como la PCT pero MUTILANTE (nariz, dedos); ERITRODONCIA; anemia hemolítica + esplenomegalia · PE: la más frecuente en NIÑOS; DOLOR + EDEMA a los MINUTOS del sol, SIN ampollas ni fragilidad, se resuelve en 12-24 h.",
  ["PE sin ampollas: la protoporfirina se fotoactiva DENTRO DE LOS CAPILARES (no en la unión dermoepidérmica)",
   "PE: es la fotosensibilidad más INMEDIATA; exposición repetida → engrosamiento céreo facial y del dorso de manos con cicatrices varioliformes; mucha protoporfirina IX → hepatopatía colestásica grave; tratamiento: fotoprotección",
   "PEC: osteólisis y calcificaciones; síntomas viscerales marcados pero SIN crisis aguda",
   "Ninguna de las cutáneas (PCT, PEC, PE) cursa con crisis aguda"],
  det="Niño que llora de dolor a los minutos de estar al sol, con edema y sin ampollas = PE · Pañal rojo + dientes rojos + dedos mutilados + hemólisis = PEC.",
  conc=["Hydrops fetal: edema generalizado del feto por anemia grave", "Eritrodoncia: dientes rojizos por porfirina en el esmalte",
        "Cicatrices varioliformes: pequeñas cicatrices hundidas, como de viruela"])

kc(D, TC, "Caso (propia) · Varón de 55 años con hepatitis C y consumo de alcohol, con ampollas y erosiones en el dorso de las manos que salen con pequeños golpes y vello aumentado en los pómulos. Nunca ha tenido dolor abdominal. ¿Diagnóstico?",
   ["A) Porfiria aguda intermitente", "B) Porfiria cutánea tarda", "C) Protoporfiria eritropoyética", "D) Porfiria variegata"],
   "B) PCT.",
   ["Factores de riesgo (VHC, alcohol) + ampollas con fragilidad en el dorso de las manos + hipertricosis malar + sin crisis",
    "❌ A) PAI → no tiene piel", "❌ C) PE → no hace ampollas y es de niños", "❌ D) variegata → tendría crisis abdominales"])

k(D, T, "PSEUDOPORFIRIA: en qué se parece a la PCT, en qué se diferencia, causa y tratamiento.",
  "Igual que la PCT en el DORSO DE LAS MANOS (ampollas subepidérmicas tensas sin base inflamatoria, erosiones, fragilidad, cicatrices y quistes de milium), pero SIN hipertricosis, SIN cambios esclerodermiformes y con PORFIRINAS NORMALES · Casi siempre por FÁRMACOS (AINE) · Retirar el fármaco + fotoprotección estricta.",
  ["También aparece en la ERC (como la PCT)"],
  conc=["Quistes de milium: quistes blanquecinos diminutos de queratina"])

# ───────────── DIABETES Y ENDOCRINOPATÍAS ─────────────
k(D, T, "Diabetes: DERMOPATÍA DE BINKLEY vs BULLOSIS DIABETICORUM (clínica, causa y pronóstico).",
  "BINKLEY: la manifestación cutánea MÁS FRECUENTE de la DM; máculas atróficas HIPERPIGMENTADAS en las piernas (prominencias óseas), en «oleadas» tras traumatismos; varones con DM de larga evolución · BULLOSIS: rara; AMPOLLAS TENSAS grandes, no pruriginosas, sobre PIEL SANA, en pies y dedos; tras bipedestación prolongada; curan sin secuelas.",
  ["Ambas por MICROANGIOPATÍA",
   "Binkley es banal: el buen control metabólico ni la mejora ni la previene",
   "Bullosis sin base inflamatoria, a diferencia de las ampollares autoinmunes"],
  img=["T2_fig1_binkley.png", "T2_fig2_bullosis.png"],
  conc=["Microangiopatía: daño de capilares y arteriolas"])

k(D, T, "NECROBIOSIS LIPOÍDICA: paciente típico, lesión, relación con la DM y tratamiento.",
  "MUJER de 30-50 años · Placas ovaladas en las PIERNAS (pretibiales) con BORDE rojo sobreelevado y CENTRO ATRÓFICO AMARILLO-ANARANJADO con telangiectasias, asintomáticas · Solo el 10-66 % tiene DM al diagnóstico, pero casi todos desarrollarán intolerancia a la glucosa (la NL suele PRECEDER a la DM) → seguimiento.",
  ["Avanzada: esclerosis, pérdida de anejos y ÚLCERA",
   "Diagnóstico clínico; sin tratamiento eficaz; el control glucémico es controvertido",
   "Diferencial: el GA es anular sin centro atrófico; Binkley son máculas pardas pequeñas; la sarcoidosis da pápulas con «jalea de manzana»"],
  img=["T2_fig3_necrobiosis.png"],
  det="Mujer + pierna + placa con centro amarillo-anaranjado atrófico y telangiectasias = necrobiosis lipoídica.",
  conc=["Necrobiosis: degeneración de un foco de colágeno", "Telangiectasia: vaso superficial dilatado visible"])

k(D, T, "GRANULOMA ANULAR (MIR 19, 73): lesión, localización típica, histología y cuál se asocia a enfermedades.",
  "JÓVENES · Placas ANULARES eritematoedematosas con aclaramiento central y SIN DESCAMACIÓN (epidermis respetada), asintomáticas · DORSO DE LAS MANOS (y extensoras, yuxtaarticular) · Biopsia: granuloma en EMPALIZADA alrededor de colágeno degenerado (NECROBIOSIS) + mucina.",
  ["El GA GENERALIZADO (> 10 lesiones) es el que se asocia: DM (más evidencia), dislipemia, tiroiditis autoinmune, lupus",
   "Así lo preguntó el MIR 2019 #73: varón de 37 años con pápulas arciformes asintomáticas en el dorso de la mano y necrobiosis del colágeno en la biopsia → granuloma anular (no liquen plano, xantoma tuberoso ni sarcoidosis)"],
  img=["T2_fig4_granuloma_anular.png"], pista="Anillo sin escamas en el dorso de la mano + necrobiosis = granuloma anular.",
  conc=["Granuloma en empalizada: histiocitos ordenados en fila alrededor de un foco, como estacas"])

k(D, T, "Diabetes: ERITEMA ACRO (erisipeloide), ESCLEREDEMA DE BUSCHKE (3 tipos) y otras manifestaciones cutáneas de la DM.",
  "ERITEMA ACRO: ancianos con DM larga; manchas rojas en manos y pies que parecen erisipela pero FRÍAS y SIN fiebre (hiperemia por microangiopatía) · BUSCHKE: engrosamiento simétrico NO PELLIZCABLE de nuca, cuello, tórax y raíz de brazos, piel de naranja, RESPETA manos y pies.",
  ["Buschke tipo I (55 %): niños/jóvenes 2-3 semanas tras infección estreptocócica respiratoria; brusco; se resuelve en 6 meses-2 años",
   "Tipo II (25 %): GAMMAPATÍA monoclonal, > 40 años, crónico · Tipo III: DM insulinodependiente larga y MAL CONTROLADA, > 40 años, crónico",
   "Buschke grave: insuficiencia respiratoria restrictiva y derrame pericárdico; depósito de glucosaminoglucanos con fibroblastos normales",
   "Otras de la DM: xantomas eruptivos (hipertrigliceridemia), acantosis nigricans (resistencia a la insulina), Dupuytren y queiroartropatía"],
  trampa="La esclerosis sistémica afecta a las MANOS (esclerodactilia); Buschke las respeta.",
  conc=["Glucosaminoglucanos: azúcares largos que retienen agua en la dermis",
        "Piel de naranja: piel engrosada con los folículos hundidos"])

k(D, T, "DETECCIÓN RÁPIDA · Piel del diabético: 6 entidades con su dato llave.",
  "BINKLEY → la más frecuente, manchas pardas atróficas en tibias · BULLOSIS → ampolla tensa sobre piel sana en pies · NECROBIOSIS LIPOÍDICA → mujer, placa amarillo-anaranjada atrófica, precede a la DM · GRANULOMA ANULAR → anillo sin escamas en dorso de mano; generalizado = DM · ERITEMA ACRO → «erisipela» fría sin fiebre · BUSCHKE → espalda/nuca dura no pellizcable; tipo III = DM mal controlada.",
  [])

k(D, T, "HIPOTIROIDISMO: manifestaciones cutáneas (piel, pelo, uñas), signo de Hertoghe, carotinemia vs ictericia y causas de MADAROSIS (MIR 14, 18).",
  "Piel SECA, FRÍA, PÁLIDA y AMARILLA (carotinemia), MIXEDEMA generalizado (periorbitario, labios, macroglosia, acral), queratodermia palmoplantar · Pelo: efluvio telógeno, quebradizo, pérdida del TERCIO LATERAL de las cejas (signo de HERTOGHE) · Uñas frágiles.",
  ["Carotinemia RESPETA las escleras; la ictericia las tiñe (MIR)",
   "Causas de madarosis de las cejas (Tabla 2): HIPOTIROIDISMO, LEPRA y SÍFILIS; otras: dermatitis atópica, lupus, déficit de Zn o Fe, tricotilomanía, fármacos, talio",
   "Asociadas: alopecia areata y vitíligo",
   "Por qué: menos proliferación de queratinocitos y fibroblastos + depósito dérmico de glucosaminoglucanos"],
  mnemo="Hipo = seco, frío y amarillo. Madarosis = las 3 de la cara que se «comen» las cejas: hipotiroidismo, lepra, sífilis.",
  det="Piel fría y seca + palmas amarillas con escleras blancas + cejas sin su tercio lateral = hipotiroidismo.",
  conc=["Madarosis: pérdida de cejas o pestañas", "Mixedema: engrosamiento duro de la piel por glucosaminoglucanos",
        "Carotinemia: piel amarilla por exceso de carotenos"])

k(D, T, "HIPERTIROIDISMO: manifestación cutánea más frecuente, mixedema PRETIBIAL, pelo, uñas y diferencia con el mixedema del hipotiroidismo.",
  "HIPERHIDROSIS generalizada = la más frecuente (MIR) · Piel húmeda, caliente y con picor · MIXEDEMA PRETIBIAL (GRAVES): pápulas rosadas translúcidas y edema duro en la espinilla que confluyen en placas con piel de naranja · Pelo fino · Uñas de PLUMMER (onicólisis distal del 4.º-5.º dedo), coiloniquia, acropaquias.",
  ["Mixedema = depósito de glucosaminoglucanos en ambos: GENERALIZADO en el hipo; PRETIBIAL en el Graves",
   "Asociadas: alopecia areata, urticaria crónica, vasculitis urticarial",
   "Fallo previo: mujer con Graves y placas pretibiales con piel de naranja → mixedema pretibial (no necrobiosis lipoídica, que es amarillo-anaranjada atrófica con DM; ni eritema nodoso, que son nódulos dolorosos; ni celulitis, unilateral, caliente y con fiebre)"],
  mnemo="Hiper = hiperhidrosis y pretibial.", pista="Graves + placa en la espinilla con piel de naranja = mixedema pretibial.",
  conc=["Onicólisis: la uña se despega del lecho", "Coiloniquia: uña en cuchara"])

# ───────────── PARANEOPLÁSICAS Y PRURITO ─────────────
k(D, T, "Dermatosis PARANEOPLÁSICAS: qué son, qué NO son y cuándo sospecharlas en un caso MIR.",
  "Lesiones cutáneas causadas por el tumor A DISTANCIA (respuesta inmune, factores de crecimiento, metabolismo) · NUNCA por células tumorales en la piel (ni invasión ni metástasis) · Sospechar ante lesión cutánea + SÍNDROME CONSTITUCIONAL (pérdida de peso, hiporexia, sudoración nocturna).",
  ["Pueden aparecer antes, durante o después del diagnóstico del tumor",
   "Son el 2.º síndrome paraneoplásico más frecuente, tras los endocrinos"])

k(D, T, "ACANTOSIS NIGRICANS benigna vs MALIGNA (Tabla 11): lesión común y diferencias (edad, causa, inicio, extensión, palmas, mucosas).",
  "Ambas: placas MARRONES HIPERQUERATÓSICAS de tacto ATERCIOPELADO (MIR) en axilas y cuello · BENIGNA (80 %): jóvenes, RESISTENCIA A LA INSULINA (DM2, SOP, hiperandrogenismo), subaguda, sin palmas ni boca · MALIGNA (20 %): ~40 años, ADENOCARCINOMA GÁSTRICO, ABRUPTA, extensa, verrugosa, TRIPE PALMS (25 %) y MUCOSA ORAL.",
  ["Fallo previo: varón de 55 años adelgazado con placas marrones aterciopeladas extensas y bruscas, palmas engrosadas y labios afectados → buscar ADENOCARCINOMA GÁSTRICO (pulmón = erythema gyratum repens; ovario y próstata no se asocian)"],
  img=["T2_tabla11_acantosis.png", "T2_fig12_acantosis.png"],
  pista="Acantosis + palmas «de callos de vaca» + boca + adelgazamiento = maligna → estómago.",
  conc=["Tripe palms: palmas engrosadas y aterciopeladas con surcos marcados, como el estómago de vaca"])

k(D, T, "ERITEMA NECROLÍTICO MIGRATORIO: tumor, clínica, mucosas, pronóstico y su gran diferencial.",
  "GLUCAGONOMA (páncreas); más en mujeres · Placas rojas POLICÍCLICAS EROSIONADAS y COSTROSAS con ampollas en el borde, en PLIEGUES y rodillas, con picor o dolor · Mucosas: QUEILITIS ANGULAR y GLOSITIS atrófica · Malo: la MITAD ya tiene METÁSTASIS HEPÁTICAS.",
  ["Caso típico: pérdida de peso + diabetes de inicio reciente (el glucagón sube la glucemia; ampliación) + placas costrosas en ingles",
   "Diferencial: ACRODERMATITIS ENTEROPÁTICA (casi igual, pero LACTANTE tras el destete y sin tumor)"],
  mnemo="GLUCAgonoma → GLUCAgón → eritema necrolítico migratorio (no confundir con glaucoma).",
  conc=["Queilitis angular: grietas en las comisuras", "Glositis atrófica: lengua lisa y roja"])

k(D, T, "ACROQUERATOSIS PARANEOPLÁSICA DE BAZEX: paciente, tumor, lesiones y cómo se distingue de una psoriasis.",
  "VARÓN de edad media-avanzada · Carcinomas de VÍAS DIGESTIVAS Y RESPIRATORIAS SUPERIORES · Lesiones PSORIASIFORMES de tinte VIOLÁCEO en DEDOS con DISTROFIA UNGUEAL, luego NARIZ y OREJAS, palmas y plantas (queratodermia violácea).",
  ["Se distingue de la psoriasis por la distribución ACRAL y porque no responde a su tratamiento",
   "Difícil al principio: clínica inespecífica"],
  det="Varón con lesiones psoriasiformes violáceas en dedos, nariz y orejas + uñas distróficas + odinofagia = Bazex (cáncer de vía aerodigestiva alta).",
  conc=["Acral: las puntas del cuerpo (nariz, dedos, orejas)"])

k(D, T, "QUERATODERMIA PALMOPLANTAR: definición, cuándo pensar en paraneoplásica (MIR 15, 27-28) y diferencial (Tabla 12, MIR 23, 16).",
  "Hiperqueratosis NO FRICCIONAL de ≥ 50 % de palma o planta · Paraneoplásica: DE NOVO en un ADULTO con síndrome constitucional (cáncer digestivo o pulmonar); también en el Bazex.",
  ["Diferencial: psoriasis palmoplantar, eccema crónico, liquen plano, PRP; infecciones (SÍFILIS, lepra, dermatofitos); sistémicas (ARTRITIS REACTIVA = queratodermia blenorrágica, hipotiroidismo, lupus); fármacos (litio, quimioterapia); genética; arsenicismo; climatérica",
   "Así lo preguntó el MIR 2023 #16 (imagen): varón de 40 años con placas eritematodescamativas palmoplantares de 0,5-2 cm asintomáticas; la MENOS probable → GONORREA (la piel gonocócica son pústulas con halo; la uretritis no aparece). Sí entran psoriasis, liquen plano y SÍFILIS secundaria (clavos sifilíticos con collarete de descamación)",
   "Queratodermia blenorrágica (artritis reactiva): por Yersinia u otras infecciones intestinales o genitales NO gonocócicas"],
  conc=["Clavos sifilíticos: pápulas palmoplantares de la sífilis secundaria con descamación periférica «en collarete»"])

k(D, T, "ERYTHEMA GYRATUM REPENS e HIPERTRICOSIS LANUGINOSA ADQUIRIDA: tumor asociado y clínica.",
  "GYRATUM REPENS: CARCINOMA DE PULMÓN (> 70 %); placas anulares concéntricas generalizadas «en VETAS DE MADERA» con descamación periférica; crece ~1 cm/DÍA; respeta palmas y plantas; se resuelve al quitar el tumor · LANUGO: más en mujeres; COLORRECTAL (mujer) o PULMÓN (varón); lanugo abrupto de la cara hacia abajo, respetando genitales.",
  [], mnemo="Vetas de madera = ramas del árbol bronquial → pulmón.",
  conc=["Lanugo: pelo muy fino, claro y largo, como el del recién nacido"])

k(D, T, "Paraneoplásicas: ICTIOSIS ADQUIRIDA, signo de TROUSSEAU y signo de LESER-TRÉLAT (tumor de cada una).",
  "Ictiosis adquirida → LINFOMA DE HODGKIN · Trousseau (tromboflebitis MIGRATORIA superficial de repetición) → ADENOCARCINOMA DUCTAL DE PÁNCREAS · Leser-Trélat (aparición BRUSCA de muchas queratosis seborreicas) → ADENOCARCINOMAS DIGESTIVOS.",
  ["Fallo previo: varón de 66 años adelgazado, con dolor epigástrico y tromboflebitis superficiales en distintos sitios → signo de TROUSSEAU (no Leser-Trélat, Bazex ni tripe palms)"],
  conc=["Queratosis seborreica: lesión benigna marrón, verrugosa, «pegada» a la piel"])

k(D, T, "DETECCIÓN RÁPIDA · Paraneoplásicas: cada lesión con su tumor (por órgano).",
  "ESTÓMAGO → acantosis nigricans maligna (y Leser-Trélat digestivo) · PULMÓN → erythema gyratum repens; lanugo en varones · PÁNCREAS → eritema necrolítico (glucagonoma) y Trousseau (ductal) · HODGKIN → ictiosis adquirida y prurito · COLORRECTAL → lanugo en mujeres · VÍA AERODIGESTIVA ALTA → Bazex.", [])

k(D, T, "PRURITUS SINE MATERIA (Tabla 13, MIR 15, 84): definición, causa identificable más frecuente, causa tumoral, otras causas y qué pruebas pedir.",
  "Picor (a menudo generalizado) SIN lesiones que lo expliquen · Causa identificable más frecuente: FERROPENIA · Tumoral (raro): LINFOMA DE HODGKIN (puede preceder 5 años) · Primero ANALÍTICA BÁSICA; imagen (Rx, ecografía, TC) solo si hay síndrome constitucional · Ofrecer SEGUIMIENTO.",
  ["Otras (MIR): ERC, insuficiencia HEPÁTICA, neoplasias sólidas (abrupto, precede al tumor), hematológicas: POLIGLOBULIA (prurito ACUAGÉNICO, con el agua), micosis fungoide/Sézary, carcinoide, mastocitosis",
   "Fármacos: OPIÁCEOS, cloroquina, inhibidores PD-1/PD-L1 (efecto adverso típico y frecuente); desaparece meses después de suspenderlos",
   "Otras: conectivopatías (dermatomiositis: incoercible; esclerosis sistémica: neuropático; Sjögren: por xerosis), DM, tiroides, VIH avanzado, esquistosomiasis",
   "La búsqueda exhaustiva de cáncer NO es útil"],
  pista="Picor sin lesiones en mujer de 65 años → analítica (hemograma y ferritina), no TC corporal.",
  conc=["Inhibidores PD-1/PD-L1: inmunoterapia que quita el «freno» a los linfocitos T"])

# ───────────── SARCOIDOSIS Y NEUTROFÍLICAS ─────────────
k(D, T, "SARCOIDOSIS CUTÁNEA (Tabla 6): lugar de la piel en la enfermedad, específicas vs no específicas, signo de la jalea de manzana y tipos específicos.",
  "Granulomas NO caseificantes; la piel es el 2.º órgano más afectado y a menudo el DEBUT (gran simuladora) · ESPECÍFICAS (granulomas en la biopsia): papular, en placas, de las cicatrices, LUPUS PERNIO, paniculitis sarcoidea · NO ESPECÍFICAS (sin granulomas): ERITEMA NODOSO (la más frecuente, 25 %).",
  ["Jalea de manzana: al presionar con un cristal (diascopia) el granuloma se ve AMARILLO-ANARANJADO (también en otras granulomatosas)",
   "Papular: brusca → sarcoidosis AGUDA · En placas: insidiosa, a veces anular → CRÓNICA · De las cicatrices: cicatrices antiguas (y tatuajes) que se hipertrofian y enrojecen"],
  img=["T2_fig8_sarcoidosis_placas.png", "T2_fig7_jalea_manzana.png"],
  conc=["Granuloma no caseificante: sin necrosis central «como queso» (la tuberculosis sí la tiene)",
        "Diascopia: presionar la lesión con un cristal para ver su color de fondo"])

k(D, T, "LUPUS PERNIO (MIR): paciente, lesión, por qué es el peor de la sarcoidosis cutánea y con qué se asocia.",
  "MUY SUGERENTE de sarcoidosis · MUJER AFROAMERICANA de mediana edad · Placas y nódulos indurados VIOLÁCEOS en PUNTA DE LA NARIZ, mejillas y orejas, con telangiectasias grandes · ÚNICA manifestación cutánea de la sarcoidosis que NO se resuelve sin cicatriz.",
  ["Puede destruir hueso y cartílago y afectar la vía respiratoria alta",
   "Se asocia a afectación PULMONAR CRÓNICA y UVEAL; responde mal a los tratamientos sistémicos"],
  det="Afroamericana + nariz violácea con telangiectasias + tos crónica + uveítis = lupus pernio.")

k(D, T, "PANICULITIS SARCOIDEA (Darier-Roussy) vs ERITEMA NODOSO (Tabla 7): frecuencia, dolor, eritema, localización, síntomas, infiltrado y granulomas.",
  "ERITEMA NODOSO (MIR): FRECUENTE; nódulos ROJOS, CALIENTES y DOLOROSOS PRETIBIALES; artralgias, febrícula, edema (LÖFGREN); infiltrado en SEPTOS; SIN granulomas · DARIER-ROUSSY: RARA; nódulos SIN dolor ni eritema en BRAZOS y TRONCO; infiltrado en LOBULILLOS; CON granulomas sarcoideos.",
  ["Fallos previos: mujer de 28 años con nódulos rojos dolorosos en ambas espinillas, artralgias y febrícula, biopsia sin granulomas → ERITEMA NODOSO; varón con nódulos indoloros en brazos y tronco con granulomas lobulillares → PANICULITIS SARCOIDEA",
   "El Sweet da placas rojo-edematosas en cara y brazos (no nódulos pretibiales); el PG es una úlcera"],
  img=["T2_tabla7_paniculitis_vs_EN.png"],
  mnemo="EN = Espinillas, dolor, Septos, Sin granulomas · Darier-Roussy = brazos, indoloro, Lobulillos, Los granulomas.",
  conc=["Paniculitis: inflamación de la grasa subcutánea; septos = tabiques entre lóbulos; lobulillos = los lóbulos de grasa"])

k(D, T, "PIODERMA GANGRENOSO (PG): concepto de dermatosis neutrofílica, paciente, cómo empieza y cómo es la úlcera.",
  "Dermatosis NEUTROFÍLICA (autoinflamatoria, neutrófilos sin infección; las 2 grandes: PG y Sweet; requieren biopsia) · MUJER (4:1) de edad media · Pápula o nódulo MUY DOLOROSO, a menudo tras un TRAUMATISMO → pústula → ÚLCERA en piernas · Bordes VIOLÁCEOS, irregulares y EXCAVADOS, crecimiento rápido, lecho purulento; cicatriz CRIBIFORME.",
  ["Forma clásica ulcerativa = 85 %",
   "Sospecharlo ante toda úlcera no filiada con CULTIVOS REPETIDAMENTE NEGATIVOS (MIR 26, 18)",
   "El nombre engaña: no es infeccioso ni suele haber gangrena"],
  img=["T2_fig9_pioderma.png"],
  conc=["Cicatriz cribiforme: con muchos agujeritos, como un colador"])

k(D, T, "PIODERMA GANGRENOSO: causas (la más frecuente en < 65 años), maniobra PROHIBIDA y por qué, diagnóstico y tratamiento de elección.",
  "50-70 % secundario: COLITIS ULCEROSA (la más frecuente en < 65 años, MIR 14, 4), hematológicas: LMA, SMD (MIR 14, 3), gammapatía IgA; artritis reumatoide; posquirúrgico · PROHIBIDO el DESBRIDAMIENTO (MIR) por PATERGIA · Diagnóstico de EXCLUSIÓN con biopsia PEQUEÑA y profunda (descartar hongos y micobacterias) · CORTICOIDES SISTÉMICOS.",
  ["Patergia: la úlcera empeora con cualquier traumatismo (bisturí, biopsia grande)",
   "En la EII, el PG es la única manifestación cutánea más frecuente en CU que en Crohn",
   "PG posquirúrgico: «dehiscencia de herida» tórpida que no responde",
   "Corticoides: mejoran tamaño y dolor desde el primer mes"],
  pista="Úlcera que empeora al desbridarla y cultivos negativos = PG → corticoides, nunca bisturí.")

kc(D, TC, "Caso (MIR 2026 #18, reescrita) · Mujer de 62 años, hipertensa y diabética, con dos úlceras MUY dolorosas en la pierna derecha desde hace 6 meses, que han crecido pese a curas locales, antibióticos de amplio espectro y analgesia. Aspecto como el de la imagen (bordes violáceos sobreelevados, superficie irregular). ¿Actitud más adecuada?",
   ["A) Biopsia de piel solo para estudio microbiológico de micobacterias y micosis profundas",
    "B) Cultivos seriados, desbridamiento quirúrgico, ertapenem intravenoso y compresión",
    "C) Eco-Doppler venoso y compresión",
    "D) Biopsia de piel para confirmar y después prednisona oral 0,5-1,5 mg/kg/día"],
   "D) BIOPSIA y PREDNISONA ORAL.",
   ["Úlcera dolorosa, bordes violáceos sobreelevados, que no responde a curas ni antibióticos = PIODERMA GANGRENOSO (aunque no haya EII ni SMD)",
    "La biopsia confirma y además permite estudiar hongos y micobacterias; luego se trata la sospecha principal con corticoides",
    "❌ B) desbridar → contraindicado por PATERGIA; seguir con antibióticos sin diagnóstico no tiene sentido",
    "❌ C) Doppler → la úlcera venosa es más uniforme y sin bordes sobreelevados",
    "❌ A) razonable, pero se queda corta: no incluye el tratamiento de la sospecha principal"],
   fimg=["T2_fig9_pioderma.png"])

k(D, T, "SÍNDROME DE SWEET (MIR 10, 135): clínica, biopsia, analítica, tratamiento y la regla de las 72 h.",
  "Dermatosis neutrofílica FEBRIL AGUDA · Placas y nódulos ERITEMATOEDEMATOSOS DOLOROSOS, bruscos, asimétricos, en zonas fotoexpuestas del HEMICUERPO SUPERIOR (cara, brazos), superficie ondulada «en MONTAÑA RUSA» + FIEBRE y artromialgias · Biopsia: edema de dermis papilar + infiltrado NEUTROFÍLICO difuso SIN vasculitis · CORTICOIDES SISTÉMICOS.",
  ["Reactantes de fase aguda altos; la ausencia de neutrofilia NO lo descarta (las paraneoplásicas cursan con citopenias)",
   "Respuesta muy rápida a corticoides: si no mejora claramente en 72 h, dudar del diagnóstico"],
  det="Mujer joven con fiebre y placas rojo-edematosas dolorosas en cara y brazos 2 semanas después de una faringitis + neutrofilia = Sweet.")

k(D, T, "Síndrome de Sweet IDIOPÁTICO vs SECUNDARIO (Tabla 8): paciente, causas, gravedad, hemograma y respuesta.",
  "IDIOPÁTICO (50-70 %): MUJER joven; PARAINFECCIOSO (estreptococo de vía respiratoria alta 1-3 semanas antes); NEUTROFILIA; excelente respuesta a corticoides · SECUNDARIO (30-50 %): sin sexo; EII (la sistémica más asociada), LMA (la NEOPLASIA más asociada), G-CSF, embarazo; más grave, visceral (pulmón); CITOPENIAS; a menudo refractario.",
  ["Trombocitosis en un Sweet → sospechar VEXAS",
   "Caso: paciente con SMD, fiebre y placas rojo-edematosas dolorosas SIN neutrofilia → biopsia y pensar en Sweet paraneoplásico (la falta de neutrofilia no lo excluye)"],
  img=["T2_tabla8_sweet.png"],
  conc=["G-CSF: factor que estimula la fabricación de neutrófilos (se da tras la quimioterapia)"])

# ───────────── ERC, HÍGADO, EII ─────────────
k(D, T, "ERC: manifestaciones cutáneas (xerosis, prurito, color), DERMATOSIS PERFORANTE ADQUIRIDA y ESCARCHA URÉMICA.",
  "Xerosis (tronco, extensoras) · PRURITO generalizado, muy frecuente, ligado al hiperparatiroidismo secundario, NO responde a antihistamínicos · PALIDEZ (la más frecuente: anemia por déficit de eritropoyetina) o color GRISÁCEO (hemocromatosis por transfusiones).",
  ["DPA: ERC IV-V, hemodiálisis y DM; nódulos MUY PRURIGINOSOS hiperqueratósicos con costra amarilla en extensoras, KOEBNER +; eliminación transepidérmica de colágeno; tratar la causa o corticoides tópicos + antihistamínicos",
   "Escarcha urémica: rara, urea > 430 mg/dl (normal 15-45); cristales BLANCOS de urea en cara y zonas seborreicas",
   "También en la ERC: PCT y pseudoporfiria"],
  conc=["Koebner: aparecen lesiones nuevas donde se rasca o traumatiza la piel"])

k(D, T, "CALCIFILAXIS URÉMICA vs CALCINOSIS CUTIS (Tabla 4) y piel del hiper/hipoparatiroidismo (Tabla 3).",
  "CALCIFILAXIS: 1-4 % de ERC avanzada (hemodiálisis); placa/nódulo AGUDO, MUY DOLOROSO, con LIVEDO RACEMOSA en piernas → úlcera con costra negra; calcio en paredes de arteriolas con NECROSIS; normalizar calcio y fósforo + TIOSULFATO SÓDICO; mortalidad 60-80 % (sepsis de las úlceras) · CALCINOSIS: pápulas BLANQUECINAS y nódulos duros yuxtaarticulares y en dedos; sin necrosis; buen pronóstico (se resuelve al normalizar calcio y fósforo).",
  ["Hiperparatiroidismo: calcinosis cutis metastásica (la más importante), calcifilaxis (secundario y terciario) y prurito",
   "Hipoparatiroidismo: xerosis, pelo y uñas frágiles"],
  img=["T2_tabla4_calcifilaxis_calcinosis.png", "T2_fig5_calcifilaxis.png"],
  pista="Paciente en hemodiálisis + placa violácea muy dolorosa con livedo en la pierna = calcifilaxis → tiosulfato sódico.",
  conc=["Livedo racemosa: dibujo violáceo en red, ramificado", "Tiosulfato sódico: quelante que disuelve el calcio depositado"])

k(D, T, "HEPATOPATÍA: prurito (cómo es y tratamiento de elección) e ICTERICIA (cifra de bilirrubina y cómo distinguirla de la carotinemia).",
  "PRURITO: la manifestación cutánea más frecuente, sobre todo COLESTÁSICA; empieza PALMOPLANTAR y empeora de NOCHE; no depende de la gravedad; apenas responde a antihistamínicos → COLESTIRAMINA · ICTERICIA: bilirrubina > 2,5-3 mg/dl (MIR) (normal < 1,2); escleras AMARILLAS (MIR), a veces sudor y encías verdosos.",
  ["Carotinemia: piel amarilla con escleras BLANCAS"],
  conc=["Colestiramina: resina que atrapa ácidos biliares en el intestino"])

k(D, T, "HEPATOPATÍA: alteraciones vasculares (nevus araña, papel moneda), melasma y uñas (Muehrcke, Terry, Beau, lúnula azul).",
  "NEVUS ARAÑA: arteriola central con capilares alrededor, en territorio de la cava SUPERIOR; se BLANQUEA al comprimir el centro; la mayoría idiopáticos (también hepatopatía, estrógenos, Rendu-Osler) · PIEL EN PAPEL MONEDA: telangiectasias finas erráticas en tronco superior (VHC) · Eritema palmar, circulación colateral y cabeza de medusa.",
  ["Melasma (cloasma hepático): manchas marrones malares fotoexpuestas; mujeres jóvenes, embarazo o anticonceptivos",
   "Uñas: acropaquias · MUEHRCKE (bandas blancas = HIPOALBUMINEMIA) · TERRY (cirrosis avanzada) · BEAU en varias uñas (descartar hepatopatía) · LÚNULA AZUL = específica de WILSON",
   "Pelo fino y quebradizo, alopecia"],
  img=["T2_fig6_papel_moneda.png"],
  conc=["Líneas de Beau: surcos horizontales por una pausa en el crecimiento de la uña"])

k(D, T, "EII (Tabla 5): manifestaciones cutáneas específicas, reactivas y asociadas; la mucocutánea más frecuente y cuál es más de colitis ulcerosa.",
  "ESPECÍFICAS (misma histología, granulomas): contiguas (perianal, periorificial, periestomal) y metastásicas (Crohn metastásico) · REACTIVAS: PG y Sweet · ASOCIADAS: ERITEMA NODOSO y AFTOSIS ORAL recidivante (la mucocutánea extraintestinal MÁS FRECUENTE, 10 %; precede al diagnóstico en 1 de cada 4).",
  ["Todas son más frecuentes en CROHN, EXCEPTO el PIODERMA GANGRENOSO (más en CU)"])

# ───────────── XANTOMAS, AMILOIDOSIS, CARENCIALES, RENDU-OSLER, CONECTIVO ─────────────
k(D, T, "XANTOMAS (MIR 12, 89): qué son, con qué se asocian, el más frecuente y localizaciones PATOGNOMÓNICAS de los planos.",
  "Lípidos dentro de macrófagos de la dermis (células ESPUMOSAS) · Hiperlipidemias y gammapatías monoclonales · El más frecuente: XANTELASMA (párpados; la mitad idiopáticos).",
  ["Pliegues INTERDIGITALES de las manos → hipercolesterolemia familiar HOMOCIGOTA (patognomónico)",
   "SURCOS PALMARES → DISBETALIPOPROTEINEMIA (tipo III) (patognomónico)",
   "PALMOPLANTAR → colestasis",
   "Hemicuerpo superior (párpados, cuello) → gammapatía monoclonal o LMMC"])

k(D, T, "XANTOMAS (Tabla 9): eruptivos, planos, tuberosos y tendinosos (causa y localización) y cuáles remiten rápido.",
  "ERUPTIVOS: HIPERTRIGLICERIDEMIA (> 3.000-4.000 mg/dl), primaria o por DM; pápulas 1-5 mm agrupadas con halo rojo y Koebner en NALGAS, codos, rodillas · PLANOS: idiopáticos, hiperlipidemias, colestasis (CBP, Alagille), gammapatía/LMMC · TUBEROSOS: DISBETALIPOPROTEINEMIA; codos y rodillas · TENDINOSOS: HIPERCOLESTEROLEMIA FAMILIAR; tendón de AQUILES y extensores de la mano.",
  ["Los ERUPTIVOS remiten RÁPIDO al corregir la causa; el resto, lento",
   "Triglicéridos normales < 150 mg/dl"],
  img=["T2_fig10_xantomas_eruptivos.png"])

k(D, T, "AMILOIDOSIS: qué es el amiloide (MIR), las 3 cutáneas primarias (Tabla 10) y la sistémica que da piel (ojos de mapache).",
  "Amiloide: proteína en configuración β ANÓMALA, resistente a la fagocitosis, con tinciones específicas (MIR) · MACULAR (roce, región ESCAPULAR, prurito) · LIQUEN AMILOIDEO (roce, pápulas en pretibial/extensoras, prurito) · NODULAR (cadenas ligeras, gammapatía localizada, nódulo céreo) · SISTÉMICA: solo la AL da piel con frecuencia.",
  ["AL: PÚRPURA con traumatismos mínimos (Valsalva, toser) en PÁRPADOS («OJOS DE MAPACHE») y zona anogenital, a veces ampollas hemorrágicas; pápulas céreas translúcidas; engrosamiento esclerodermiforme; uñas tipo liquen plano",
   "Por qué la púrpura: el amiloide infiltra la pared de los capilares y los vuelve frágiles"],
  det="Mieloma + equimosis periorbitarias tras toser = amiloidosis AL.",
  conc=["Amiloidosis AL: por cadenas ligeras de inmunoglobulinas (mieloma, gammapatía)"])

k(D, T, "ACRODERMATITIS ENTEROPÁTICA (déficit de zinc): herencia y gen, cuándo empieza, tríada, analítica y tratamiento.",
  "AR, mutación de SLC39A4 (transportador de zinc Zip4 del duodeno) · Empieza tras el DESTETE (la leche materna ayuda a absorber zinc) · Tríada: DIARREA + dermatitis PERIORIFICIAL y ACRAL + ALOPECIA (completa solo en 20 %) · ZINC bajo y FOSFATASA ALCALINA baja · ZINC oral a dosis altas de por vida (mejora en 24 h).",
  ["Placas eritematocostrosas con vesículas que se erosionan, «cara de payaso»; irritabilidad y fotofobia",
   "Sin tratamiento: muerte por inmunodeficiencia secundaria",
   "Sospechar ante toda dermatitis periorificial que empieza tras el destete"],
  det="Lactante tras el destete + diarrea + dermatitis alrededor de boca, ano y manos + alopecia = acrodermatitis enteropática.",
  conc=["Fosfatasa alcalina: enzima que necesita zinc; por eso baja en el déficit"])

k(D, T, "ESCORBUTO (déficit de vitamina C): función de la vitamina, causa, signo cutáneo PATOGNOMÓNICO y primero, resto de clínica y tratamiento.",
  "Vitamina C: cofactor del COLÁGENO, la absorción de hierro y la queratina folicular; clínica tras ~3 meses sin ella · Causa: mala ingesta (cítricos) · HIPERQUERATOSIS FOLICULAR PURPÚRICA con PELOS EN SACACORCHOS (glúteos, piernas) = patognomónico y PRIMER signo.",
  ["Fragilidad cutánea, mala cicatrización (se abren cicatrices antiguas), GINGIVITIS hiperplásica sangrante, dientes mal colocados, astenia; puede haber hipotensión y muerte súbita",
   "Reposición de vitamina C: responde en días"],
  det="Alcohólico desnutrido + encías que sangran + pelos en sacacorchos con púrpura folicular = escorbuto.")

k(D, T, "RENDU-OSLER-WEBER (MIR 11, 19-20): herencia y gen, lesiones mucocutáneas, sangrados, diagnóstico y diferencial.",
  "AD, mutación de la ENDOGLINA (angiogénesis) · Desde la PUBERTAD, progresiva · TELANGIECTASIAS y máculas rojas en LABIOS, LENGUA y dorso de manos y pies (figura 15, imagen del MIR 2011) · EPISTAXIS de repetición = causa más frecuente de su ANEMIA FERROPÉNICA; digestivas por malformaciones arteriovenosas.",
  ["Poliglobulia hipoxémica rara: fístulas arteriovenosas pulmonares",
   "Diagnóstico CLÍNICO (clínica + familia); COAGULACIÓN NORMAL",
   "Diferencial de telangiectasias: esclerosis sistémica limitada, hepatopatías, ataxia-telangiectasia"],
  img=["T2_fig15_rendu_osler.png"],
  det="Epistaxis repetidas + anemia ferropénica + puntos rojos en labios y lengua + padre igual + coagulación normal = Rendu-Osler.",
  conc=["Endoglina: proteína endotelial que regula la formación de vasos"])

k(D, T, "Trastornos del colágeno y del tejido elástico: EHLERS-DANLOS, PSEUDOXANTOMA ELÁSTICO (signo ocular MIR) y MARFAN (piel MIR).",
  "EHLERS-DANLOS: mutación del COLÁGENO; piel hiperlaxa, articulaciones hiperextensibles, cicatrices atróficas «en PAPEL DE FUMAR», hemorragias · PSEUDOXANTOMA ELÁSTICO: AR, ATPasa MRP6 → fibras elásticas que se calcifican; pápulas amarillas en caras laterales del cuello «PIEL DE POLLO DESPLUMADO»; fondo de ojo: ESTRÍAS ANGIOIDES (MIR); HTA, aterosclerosis, sangrados · MARFAN: AD, FIBRILINA 1; piel: ESTRÍAS DE DISTENSIÓN = la más frecuente (MIR); ELASTOSIS PERFORANTE SERPIGINOSA = la más específica.",
  ["Marfan además: subluxación SUPEROTEMPORAL del cristalino, queratocono, aracnodactilia, constitución longilínea, cifoescoliosis, aneurisma y disección de aorta, prolapso mitral"],
  mnemo="Pseudoxantoma: «pollo desplumado» por fuera, estrías angioides por dentro (membrana de Bruch rota).",
  conc=["Estrías angioides: grietas en la membrana de Bruch (capa profunda de la retina) visibles en el fondo de ojo",
        "Elastosis perforante serpiginosa: placas anulares por eliminación de fibras elásticas a través de la epidermis"])

kc(D, TC, "Caso (MIR 2017 #69, reescrita) · Mujer de 45 años con ojo seco y boca seca de años, que en julio, tras unas vacaciones en la playa, presenta desde hace 15 días placas eritematosas ANULARES con borde más activo en el escote y la parte alta de la espalda. Algunas se resuelven SIN cicatriz. Buen estado general. ¿Diagnóstico más probable?",
   ["A) Lupus eritematoso cutáneo subagudo", "B) Tiña corporis", "C) Porfiria cutánea tarda", "D) Eritema anular centrífugo"],
   "A) LUPUS ERITEMATOSO CUTÁNEO SUBAGUDO (LECS).",
   ["Mujer + Sjögren (xeroftalmía y xerostomía) + lesiones ANULARES eritematodescamativas en zonas FOTOEXPUESTAS (escote, espalda) tras el sol + curan SIN cicatriz = LECS (se asocia a anti-Ro)",
    "❌ B) tiña → no explica la fotodistribución ni el Sjögren; serían pocas lesiones pruriginosas",
    "❌ C) PCT → ampollas y fragilidad en el dorso de las manos, no anillos",
    "❌ D) eritema anular centrífugo → anillos con descamación por DENTRO del borde, sin relación con el sol",
    "Lupus (MIR 17, 69; 12, 71) y dermatomiositis (MIR 15, 146; 12, 72) se estudian en Reumatología: el discoide SÍ deja cicatriz; el subagudo NO"],
   pista="Anillos en escote tras el sol que curan sin cicatriz + Sjögren = lupus cutáneo subagudo.",
   conc=["Xeroftalmía y xerostomía: ojo seco y boca seca (síndrome de Sjögren)"])

k(D, T, "DERMATOMIOSITIS (MIR 15, 146; 12, 72; ver Reumatología): signos cutáneos típicos, picor y asociación con cáncer.",
  "Eritema en HELIOTROPO (párpados violáceos con edema) · PÁPULAS DE GOTTRON (sobre nudillos) · Eritema en V del escote y en «chal» (espalda) · Telangiectasias periungueales · «Manos de mecánico» · PRURITO INCOERCIBLE (Tabla 13).",
  ["En el ADULTO se asocia a CÁNCER (buscarlo: ovario, pulmón, digestivo…) (ver Reumatología)",
   "Debilidad muscular proximal con CK alta"],
  pista="Párpados violáceos + pápulas en nudillos + debilidad proximal = dermatomiositis → buscar tumor.",
  conc=["CK: creatina cinasa, enzima muscular (normal < 170-190 U/l)"])

faltan = check('17 Dermatologia::(Top 03) T2 Manifestaciones sistemicas', 'cards_DM_T2.json')
