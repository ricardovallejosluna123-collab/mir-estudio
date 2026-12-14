# -*- coding: utf-8 -*-
# DG T34 B1 adenocarcinoma de páncreas (corregido lun 14, 15:45): teóricas 2, 3 ✅; 1 ⚠️ (faltó Courvoisier), 4 ⚠️ (faltó biopsia), 5 ⚠️ (faltaron adyuvancia, localmente avanzado, metastásico y fístula), 6 ⚠️ (faltó prótesis biliar por CPRE); casos 7/8 (fallo 13 → B; dudosa 12 acertada).
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2
lib2.AUTO.update({"TC":"tomografía computarizada","RM":"resonancia magnética","CPRE":"colangiopancreatografía retrógrada endoscópica",
 "PAAF":"punción-aspiración con aguja fina","DM":"diabetes mellitus","HDA":"hemorragia digestiva alta","AMS":"arteria mesentérica superior",
 "VMS":"vena mesentérica superior","QT":"quimioterapia","RT":"radioterapia","PS":"performance status (estado general)",
 "5-FU":"5-fluorouracilo","FOLFIRINOX":"5-FU + irinotecán + oxaliplatino (+ ácido folínico)","NALIRIFOX":"nal-irinotecán (liposomal) + oxaliplatino + 5-FU",
 "iPARP":"inhibidor de PARP (enzima reparadora del ADN)","PET-TC":"tomografía por emisión de positrones + TC","CA 19-9":"antígeno carbohidrato 19-9",
 "CK7":"citoqueratina 7","CK20":"citoqueratina 20","CDX2":"marcador de epitelio intestinal","IgG4":"inmunoglobulina G4",
 "GGT":"gamma-glutamil transferasa","FA":"fosfatasa alcalina"})
D = "MIR::Digestivo::(Top 03) T34 Tumores pancreaticos::B1 Adenocarcinoma de pancreas"
T = "DG_T34 B1"
M = "DG_T34_"
c2(D, T, "Adenocarcinoma de páncreas: frecuencia, origen, localización, edad y pronóstico.",
   "Tumor MÁS FRECUENTE del páncreas (MIR 14, 40; ~90 % de los malignos exocrinos) · nace de los CONDUCTOS · CABEZA 70 %, cuerpo 20 %, cola 10 % · 60-80 años, igual en ambos sexos · supervivencia 20 % al año y 5 % a los 5 años.",
   ["Solo un 9 % se diagnostica LOCALIZADO (resecable): la mayoría llega avanzado",
    "Incidencia en aumento (obesidad, DM tipo 2); en 2030 será la 2.ª causa de muerte por cáncer",
    "Así lo preguntó el MIR 2019 #85: «~90 % de los tumores malignos del páncreas exocrino son adenocarcinomas ductales»"])
c2(D, T, "Cáncer de páncreas: factor de riesgo más claro, otros factores y la trampa de la pancreatitis.",
   "TABACO (el más claro) · otros: dieta, PANCREATITIS CRÓNICA, OBESIDAD, DM (en discusión), familiar de 1.er grado, mutaciones (BRCA2, PALB2, p16), síndrome de LYNCH y PEUTZ-JEGHERS · la pancreatitis AGUDA NO es factor de riesgo.",
   ["Trampa MIR 2018 #87: «tabaco, obesidad y pancreatitis aguda» = FALSO (la aguda no; la CRÓNICA sí)",
    "Dato puntual MIR 2018 #87: alteración genética más frecuente según el MIR = DELECIÓN de p16 (respuesta oficial; KRAS también está mutado en ~90 %)",
    "Ante una pancreatitis crónica que se reagudiza, pensar en un cáncer subyacente",
    "El 14 dic: bien"],
   recuerda="Lynch = autosómico dominante, genes REPARADORES (MLH1, MSH2, MSH6, PMS2): CCR derecho y precoz, endometrio… · Peutz-Jeghers = pólipos HAMARTOMATOSOS + manchas melánicas en labios (STK11) → cribado de páncreas con ecoendoscopia (T30).")
c2(D, T, "Relación entre DM y cáncer de páncreas: qué es verdad y cuál es la regla del «Recuerda» del manual.",
   "ANCIANO + DM DE INICIO RECIENTE y MAL CONTROL → descartar CÁNCER DE PÁNCREAS · la DM es probable factor de riesgo (riesgo hasta 40 % con los años, NUNCA > 50 %) · 1/4 son diabéticos al diagnóstico · el tumor también CAUSA DM y PUEDE desaparecer al resecarlo (no siempre).",
   ["La DM del cáncer aparece TARDE; la ICTERICIA aparece PRONTO",
    "Así lo preguntó el MIR 2019 #85: correcta = «la DM está presente en una parte importante y en muchos es de inicio reciente»; falsas: riesgo > 50 %, DM a la vez que la ictericia, «desaparece siempre»",
    "Glucemia en ayunas normal < 100 mg/dL; DM ≥ 126 mg/dL"],
   img=[M+"recuerda_DM_reciente.png"], pista="DM nueva y difícil de controlar en un anciano → TC de páncreas.")
c2(D, T, "Cáncer de páncreas: tríada clásica, síntoma y signo más frecuentes y por qué la ictericia es precoz en los de cabeza.",
   "Tríada: DOLOR + PÉRDIDA DE PESO + ICTERICIA (MIR 14, 1) · síntoma más frecuente = DOLOR · signo más frecuente = PÉRDIDA DE PESO · la cabeza RODEA al COLÉDOCO DISTAL → lo comprime pronto → ictericia PRECOZ y PROGRESIVA con prurito.",
   ["Dolor: epigástrico, sordo, irradiado a hipocondrios y ESPALDA (como la pancreatitis crónica)",
    "Dolor MUY intenso = invasión retroperitoneal de los NERVIOS ESPLÁCNICOS → típico de CUERPO y COLA",
    "Cuerpo/cola no tocan la vía biliar → sin ictericia → diagnóstico TARDÍO",
    "Excepción: AMPULOMA → ictericia FLUCTUANTE (B2)",
    "El 14 dic: tríada y porqué bien"], mnemo="«Duele, adelgaza y se pone amarillo».")
c2(D, T, "Signo de Courvoisier-Terrier: qué es, qué indica y por qué no aparece en la litiasis.",
   "VESÍCULA PALPABLE e INDOLORA en un paciente ICTÉRICO SIN CÓLICO biliar → OBSTRUCCIÓN MALIGNA de la vía biliar extrahepática (cáncer de cabeza de páncreas, ampuloma, colangiocarcinoma distal) (MIR).",
   ["Porqué: el tumor obstruye LENTAMENTE y la vesícula está SANA → se distiende",
    "En la LITIASIS la vesícula está FIBROSADA por la inflamación crónica → NO crece (y además duele)",
    "El 14 dic no lo pusiste en la teórica 1"],
   mnemo="Vesícula GRANDE e INDOLORA = TUMOR · vesícula PEQUEÑA y DOLOROSA = PIEDRA.", pista="Ictericia + vesícula palpable sin dolor → cáncer de páncreas.")
c2(D, T, "Cáncer de páncreas: otras manifestaciones (pancreatitis, Trousseau, HDA, varices + esplenomegalia) y metástasis.",
   "PANCREATITIS AGUDA (tapona el conducto) · SÍNDROME DE TROUSSEAU (tromboflebitis MIGRATORIA paraneoplásica: flebitis superficiales y profundas que cambian de sitio) · HDA (infiltra duodeno o estómago) · VARICES GÁSTRICAS + ESPLENOMEGALIA por TROMBOSIS de la VENA ESPLÉNICA (MIR 16, 04) · metástasis: HÍGADO > ganglios, peritoneo, pulmón.",
   ["Porqué de las varices: la vena esplénica va POR DETRÁS del cuerpo y la cola → si se ocluye, la sangre del bazo vuelve por las gástricas cortas → HIPERTENSIÓN PORTAL IZQUIERDA (segmentaria): varices GÁSTRICAS + esplenomegalia con HÍGADO NORMAL",
    "El 14 dic: bien"])
c2(D, T, "DETECCIÓN RÁPIDA · Anciano con ictericia sin dolor, pérdida de peso y vía biliar dilatada con estenosis abrupta del colédoco distal.",
   "CÁNCER DE CABEZA DE PÁNCREAS.",
   ["Ictericia INDOLORA + síndrome constitucional = cáncer de páncreas hasta demostrar lo contrario",
    "Dato llave: estenosis ABRUPTA del colédoco distal con dilatación por encima (+ vesícula palpable indolora = Courvoisier)",
    "Coledocolitiasis: DUELE (cólico) y da ictericia fluctuante",
    "Así lo preguntó el MIR 2023 #130: bilirrubina 6 (directa 4), GGT 349 y FA 260 con transaminasas normales (patrón COLESTÁSICO) → «cáncer de páncreas»",
    "Valores: bilirrubina total 0,3-1,2 mg/dL (directa < 0,3) · GGT < 50 U/L · FA 40-130 U/L"],
   pista="Ictericia indolora + adelgazamiento = páncreas.")
c2(D, T, "Cáncer de páncreas: prueba de elección para diagnóstico y estadiaje y papel de ecoendoscopia, CA 19-9, ecografía, CPRE y PET-TC.",
   "TC con CONTRASTE (TC toraco-abdomino-pélvica) o RM pancreática = ELECCIÓN para diagnóstico y ESTADIAJE (MIR 19, 227) · ECOENDOSCOPIA: si TC/RM negativa con alta sospecha, DUDAS vasculares o ganglionares, PAAF y cribado de alto riesgo · CA 19-9: NO diagnostica (pronóstico y seguimiento) · ECOGRAFÍA: poco sensible (> 2 cm) · CPRE: NO diagnóstica (prótesis biliar paliativa; citología por cepillado) · PET-TC: sin papel.",
   ["El cáncer de páncreas es HIPOVASCULAR → HIPODENSO en la TC con contraste (sin contraste no sirve: trampa MIR 2018 #87)",
    "Imagen: TC con contraste con masa hipodensa en la COLA del páncreas, junto al bazo",
    "Así lo preguntó el MIR 2019 #227: lesión de 3 cm en cabeza vista en eco → primer estudio = TC toraco-abdomino-pélvica con contraste (no PET, no ecoendoscopia, no CPRE)",
    "CA 19-9 normal < 37 U/mL",
    "El 14 dic: bien (te faltó la biopsia, en otra tarjeta)"],
   img=[M+"fig1_TC_neoplasia_cola.png"])
c2(D, T, "Cáncer de páncreas: ¿cuándo hace falta biopsia antes de tratar y con qué técnica?",
   "NO antes de la CIRUGÍA si es RESECABLE · SÍ antes de NEOADYUVANCIA o si es IRRESECABLE (antes de la QT) (MIR 18, 87) · mejor técnica: PAAF guiada por ECOENDOSCOPIA (mejor que por TC) (MIR 16, 66).",
   ["Porqué no antes de operar: una masa sospechosa y resecable se opera aunque la biopsia salga negativa (puede ser un falso negativo)",
    "Trampa MIR 2018 #87: «hay que confirmar con anatomía patológica antes de operar con intención curativa» = FALSO",
    "El 14 dic no lo respondiste en la teórica 4"],
   pista="Resecable → se opera sin biopsia · QT (neoadyuvante o paliativa) → biopsia por ecoendoscopia.")
case(D, T + " caso", "Caso (MIR 2022 #3, reescrita) · ver imagen · Mujer de 81 años con ictericia, dolor epigástrico, astenia y anorexia. TC: lesión SÓLIDA, mal delimitada, de 24 × 24 mm en la cabeza del páncreas, que contacta focalmente con la VMS y dilata la vía biliar. Se opera. La imagen muestra la pieza (macro) y la histología (micro). Inmunohistoquímica: CK7 positiva; sinaptofisina, tripsina, CK20 y CDX2 negativas. ¿Diagnóstico? (Acertaste con duda el 14 dic)",
     ["A) Adenocarcinoma ductal","B) Cistoadenoma seroso","C) Neoplasia mucinosa quística","D) Pancreatitis autoinmune asociada a IgG4"],
     "A) ADENOCARCINOMA DUCTAL: masa SÓLIDA + GLÁNDULAS atípicas en estroma fibroso denso (DESMOPLASIA) + CK7 + (epitelio ductal).",
     ["Cómo leer la imagen · MACRO (izquierda): masa SÓLIDA blanco-amarillenta, mal delimitada, SIN QUISTES",
      "Cómo leer la imagen · MICRO (derecha): GLÁNDULAS irregulares y dispersas (rosadas) en un estroma FIBROSO abundante = reacción DESMOPLÁSICA típica del adenocarcinoma",
      "Inmunohistoquímica: CK7 + = DUCTAL (pancreático/biliar) · CK20 y CDX2 − = NO intestinal · sinaptofisina − = NO neuroendocrino · tripsina − = NO acinar",
      "❌ B y C: son tumores QUÍSTICOS; la lesión es SÓLIDA (sin quistes en el macro)",
      "❌ D: la pancreatitis autoinmune da páncreas «en salchicha» con células plasmáticas IgG4+ y responde a corticoides; no forma glándulas tumorales; además, una mujer de 81 años con ictericia y anorexia = tumor",
      "Contacto FOCAL con la VMS → resecable → se opera sin biopsia previa"],
     fimg=[M+"MIR2022_img3_adenocarcinoma.png"], pista="Sólido + glándulas en estroma fibroso + CK7 + = adenocarcinoma ductal.")
c2(D, T, "Tumor de páncreas LOCALIZADO (resecable): cirugía según localización, quimioterapia adyuvante y complicación más frecuente y grave.",
   "CABEZA → DUODENOPANCREATECTOMÍA CEFÁLICA de WHIPPLE con LINFADENECTOMÍA regional (MIR 22, 3; MIR 18, 75; MIR 14, 2) · CUERPO/COLA → PANCREATECTOMÍA CORPOROCAUDAL (distal) · después QT ADYUVANTE: FOLFIRINOX (si no tolera el triplete: GEMCITABINA) · complicación más frecuente y grave del Whipple = FÍSTULA PANCREÁTICA (hasta 30 %, mortalidad 10 %) (MIR 26, 95).",
   ["Whipple: se quitan cabeza del páncreas, duodeno, colédoco distal y vesícula (± antro) y se reconstruye con 3 anastomosis al yeyuno (páncreas, vía biliar, estómago)",
    "Ambas cirugías CONSERVAN la función exocrina (queda páncreas), a diferencia de la pancreatectomía total",
    "Fístula: manejo primero CONSERVADOR → drenajes/endoscopia → reintervención si es grave",
    "Así lo preguntó el MIR 2018 #75: técnica más empleada en cabeza = duodenopancreatectomía cefálica con linfadenectomía regional (no pancreaticoyeyunostomía, no corporocaudal, no enucleación)",
    "El 14 dic: cirugías bien; faltaron la adyuvancia y la fístula (el caso 14 sí lo acertaste)"],
   img=[M+"fig2_Whipple.png", M+"fig3_pancreatectomia_distal.png"], pista="Complicación del Whipple → fístula pancreática.")
c2(D, T, "Cáncer de páncreas: tratamiento del BORDERLINE, del LOCALMENTE AVANZADO y del METASTÁSICO (según PS y BRCA).",
   "BORDERLINE → QT ± RT NEOADYUVANTE → cirugía si se vuelve resecable · LOCALMENTE AVANZADO (irresecable) → QT como en la enfermedad avanzada ± CONSOLIDACIÓN con QT-RT (MIR 21, 147) · METASTÁSICO: PS 0-1 y < 75 años → FOLFIRINOX o NALIRIFOX · PS 2 → GEMCITABINA + NAB-PACLITAXEL · BRCA1-2 mutado (6-7 %) → QT con PLATINO + mantenimiento con OLAPARIB.",
   ["Trampa MIR 2021 #147: la QT-RT NEOADYUVANTE es del BORDERLINE, no del localmente avanzado (pregunta anulada por eso)",
    "Localmente avanzado NO es raro: la mayoría se diagnostica localmente avanzado o metastásico (< 10 % localizados)",
    "El 14 dic solo pusiste el borderline (faltaron localmente avanzado y metastásico; el caso 11 sí lo acertaste)"],
   pista="Borderline → neoadyuvancia · Localmente avanzado → QT (no cirugía).")
c2(D, T, "Ficha de fármacos del cáncer de páncreas: 5-FU, irinotecán, oxaliplatino, gemcitabina, nab-paclitaxel y olaparib (qué son y cómo actúan).",
   "5-FU: antimetabolito, bloquea la TIMIDILATO SINTASA (el ácido folínico lo potencia) · IRINOTECÁN: inhibe la TOPOISOMERASA I · OXALIPLATINO: PLATINO, entrecruza el ADN · GEMCITABINA: análogo de NUCLEÓSIDO, frena la síntesis de ADN · NAB-PACLITAXEL: TAXANO unido a albúmina, congela los MICROTÚBULOS · OLAPARIB: iPARP, LETALIDAD SINTÉTICA en BRCA mutado.",
   ["FOLFIRINOX = 5-FU + irinotecán + oxaliplatino (+ ácido folínico) · NALIRIFOX = nal-irinotecán (forma liposomal) + oxaliplatino + 5-FU",
    "Letalidad sintética: PARP repara roturas de UNA cadena; la célula BRCA mutada no repara las de DOBLE cadena → si bloqueas PARP, acumula roturas y muere",
    "Por eso el BRCA mutado responde especialmente bien al PLATINO y después a OLAPARIB de mantenimiento"])
c2(D, T, "Criterios de IRRESECABILIDAD del cáncer de páncreas (distancia, arteriales y venosos).",
   "METÁSTASIS a distancia (incluye adenopatías NO regionales) · ARTERIALES: contacto > 180° con la AMS · contacto > 180° con el TRONCO CELÍACO · contacto con la 1.ª RAMA YEYUNAL de la AMS · contacto con la AORTA · VENOSOS: OCLUSIÓN venosa (trombosis o tumor) o PORTA/VMS NO RECONSTRUIBLE.",
   ["Contacto FOCAL con la VMS, reconstruible y sin otros vasos → SE OPERA (MIR 2022 #3)",
    "El 14 dic: los 4 arteriales bien"],
   mnemo="Arteria = más de media vuelta (180°) a la AMS o al tronco, o tocar aorta o 1.ª yeyunal · Vena = solo si no se puede reconstruir.")
c2(D, T, "Tratamiento PALIATIVO del cáncer de páncreas: ictericia, obstrucción duodenal y dolor intenso. ¿Qué es la intervención de Puestow?",
   "ICTERICIA → PRÓTESIS BILIAR por CPRE (MIR 11, 42) · OBSTRUCCIÓN DUODENAL → PRÓTESIS duodenal, GASTROYEYUNOSTOMÍA o yeyunostomía · las DOS si se opera → DOBLE DERIVACIÓN (biliodigestiva + gastroyeyunostomía) · DOLOR intenso → NEUROLISIS del PLEXO CELÍACO por ecoendoscopia (MIR 24, 135).",
   ["Porqué drenar la bilis: la colestasis da PRURITO e incluso INSUFICIENCIA RENAL por hiperbilirrubinemia",
    "Neurolisis = inyectar alcohol en el plexo celíaco para destruir los nervios que llevan el dolor",
    "PUESTOW = pancreaticoyeyunostomía LONGITUDINAL (se abre el Wirsung y se cose al yeyuno): es para el DOLOR de la PANCREATITIS CRÓNICA con Wirsung dilatado, no para el cáncer",
    "El 14 dic: duodeno y dolor bien; faltó la prótesis biliar por CPRE"])
case(D, T + " caso", "Caso (MIR 2024 #135, reescrita) · Mujer de 62 años con dolor abdominal persistente, pérdida de 10 kg en 3 meses, ictericia, acolia y vómitos de retención gástrica. TC: masa en la cabeza del páncreas y el proceso uncinado que obstruye la vía biliar, con INFILTRACIÓN VASCULAR que la hace INEXTIRPABLE, y distensión gástrica. Ecoendoscopia con biopsia: adenocarcinoma con estenosis INFRANQUEABLE del duodeno. ¿Mejor actitud? (Fallaste el 14 dic)",
     ["A) Doble derivación biliodigestiva y gastrointestinal","B) Duodenopancreatectomía cefálica de Whipple","C) Intervención de Puestow","D) Coledocoduodenostomía"],
     "A) DOBLE DERIVACIÓN: tumor IRRESECABLE con DOS obstrucciones (vía biliar + duodeno) → se derivan las dos (alternativa: prótesis biliar + prótesis duodenal).",
     ["Paso 1: «infiltración vascular inextirpable» = IRRESECABLE → fuera cualquier cirugía con intención curativa",
      "Paso 2: ¿qué problemas tiene? ICTERICIA + ACOLIA (vía biliar obstruida) y VÓMITOS de retención (duodeno obstruido)",
      "Paso 3: hay que resolver LOS DOS → derivación biliar (bilis al yeyuno) + gastroyeyunostomía (estómago al yeyuno)",
      "❌ B (la que marcaste): el Whipple es CURATIVO y exige un tumor RESECABLE; aquí hay infiltración vascular → solo añadiría la morbilidad de una cirugía mayor (fístula hasta 30 %) sin quitar el tumor",
      "❌ C: el Puestow (pancreaticoyeyunostomía longitudinal) es para el dolor de la PANCREATITIS CRÓNICA; no resuelve ni la ictericia ni el duodeno",
      "❌ D: la coledocoduodenostomía lleva la bilis al DUODENO, que está OBSTRUIDO, y no resuelve los vómitos"],
     pista="«Inextirpable» = NUNCA Whipple · 2 obstrucciones = 2 derivaciones (o 2 prótesis).")
save('cards_DG_T34_B1.json'); print(len(cards))
