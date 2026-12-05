# -*- coding: utf-8 -*-
# CD T13 B5 (3 dic): ventrículo único (Norwood, Glenn, Fontan), Tabla 1 resumen, asociaciones, Rx típicas y profilaxis. Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.CD)
lib2.AUTO.update({"AP": "arteria pulmonar", "VCS": "vena cava superior", "VCI": "vena cava inferior", "PGE1": "prostaglandina E1 (mantiene abierto el ductus)",
                  "CoA": "coartación de aorta", "DVPAT": "drenaje venoso pulmonar anómalo total", "TSVD": "tracto de salida del ventrículo derecho",
                  "BRD": "bloqueo de rama derecha", "HTP": "hipertensión pulmonar", "WPW": "Wolff-Parkinson-White", "Qp/Qs": "flujo pulmonar / flujo sistémico (normal = 1)"})
D = "MIR::Cardiologia::(Top 09) T13 Cardiopatias congenitas::B5 Ventriculo unico y repaso"
T = "CD_T13 B5"

c2(D, T, "VENTRÍCULO ÚNICO: qué es y cómo se mantiene la circulación.",
   "Solo funciona UN ventrículo; el otro es HIPOPLÁSICO. La sangre de las DOS aurículas llega a ese ventrículo y se mezcla por una CIA, CIV o el DUCTUS. El ventrículo bueno bombea a las DOS circulaciones (sistémica y pulmonar) y se SOBRECARGA.",
   ["Necesitan varias cirugías PALIATIVAS por etapas hasta una «circulación univentricular»."])
c2(D, T, "Ventrículo funcional DERECHO (VI hipoplásico): entidades, qué es el síndrome de SHONE y clínica neonatal.",
   "Entidades: HIPOPLASIA DE CAVIDADES IZQUIERDAS, síndrome de SHONE (hipoplasia de MITRAL + AÓRTICA + VI + AORTA) y canal AV no balanceado con dominancia derecha. Todo va al VD y al pulmón → HIPERAFLUJO pulmonar con IC GRAVE en el recién nacido.",
   [], mnemo="Falta el VI → mucho pulmón → IC → NORWOOD.")
c2(D, T, "⭐ Ventrículo funcional DERECHO (VI hipoplásico): las 3 ETAPAS quirúrgicas, en orden y con su edad.",
   "1) NORWOOD (RECIÉN NACIDO) → 2) GLENN (3-6 MESES) → 3) FONTAN (3 AÑOS).",
   ["NORWOOD: nuevo arco aórtico (AP + aorta) + agrandar la CIA + controlar el flujo pulmonar.",
    "GLENN: cava SUPERIOR → AP. FONTAN: cava INFERIOR → AP."],
   img=["CD_T13_fig11_Norwood.png", "CD_T13_fig12_Glenn_Fontan.png"],
   mnemo="Orden alfabético y de arriba abajo: Norwood (nace) → Glenn (cava de ARRIBA) → Fontan (cava de ABAJO).")
c2(D, T, "Cirugía de NORWOOD: sus 3 componentes y la diferencia entre Norwood CLÁSICO y Norwood-SANO.",
   "1) NUEVO ARCO AÓRTICO uniendo la ARTERIA PULMONAR con la AORTA 2) AGRANDAR la CIA 3) CONTROLAR el flujo pulmonar: con una FÍSTULA DE BLALOCK-TAUSSIG (NORWOOD CLÁSICO) o con un TUBO del VD a la AP (NORWOOD-SANO).",
   [], img=["CD_T13_fig11_Norwood.png"],
   trampa="Glenn y Fontan NO son parte del Norwood: son las etapas 2 y 3 que vienen después.")
c2(D, T, "DERIVACIÓN CAVOPULMONAR TOTAL: en qué consiste, qué se conecta en GLENN y en FONTAN y a qué edad.",
   "Las VENAS CAVAS se conectan DIRECTAMENTE a la ARTERIA PULMONAR, sin ventrículo que empuje (flujo PASIVO); el único ventrículo queda para el cuerpo. GLENN (3-6 MESES): cava SUPERIOR → AP. FONTAN (3 AÑOS): cava INFERIOR → AP.",
   [], img=["CD_T13_fig12_Glenn_Fontan.png"])
c2(D, T, "Ventrículo funcional IZQUIERDO (VD hipoplásico): entidades, clínica neonatal y tratamiento.",
   "ATRESIA TRICUSPÍDEA, HIPOPLASIA DE CAVIDADES DERECHAS, canal AV no balanceado con dominancia izquierda. HIPOAFLUJO pulmonar con CIANOSIS GRAVE neonatal. Recién nacido: FÍSTULA DE BLALOCK-TAUSSIG (subclavia derecha → AP) o FÍSTULA CENTRAL (aorta → AP); después GLENN + FONTAN.",
   [], mnemo="Falta el VD → poco pulmón → cianosis → BLALOCK-TAUSSIG; los dos tipos de ventrículo único acaban en Glenn + Fontan.",
   recuerda="La Blalock-Taussig también rescata la crisis de cianosis refractaria del FALLOT y el EBSTEIN con VD muy hipoplásico (B4).")
c2(D, T, "Shunts izquierda→derecha (CIA, CIV, DAP): las 3 indicaciones de CIERRE y las cifras de «grande».",
   "1) SÍNTOMAS (p. ej., embolias por la CIA) 2) DILATACIÓN del VD (en la CIA) o del VI (en la CIV y el DAP) 3) Shunt «GRANDE»: CIA > 6-7 MM; CIV con Qp/Qs > 2.",
   ["Si se dejan evolucionar: IC, neumonías e HTP → EISENMENGER (y entonces el cierre está contraindicado)."],
   trampa="La CIA «grande» es > 6-7 MILÍMETROS (no cm), y el cociente es Qp/Qs (flujo pulmonar / sistémico).")
c2(D, T, "Tabla 1 (resumen): ACIANÓTICAS — CIA, canal AV, CIV, DAP y coartación (clínica clave y tratamiento con edad).",
   "CIA (ostium secundum 90 %): ↑VD, BRD; percutáneo > cirugía a los 3-6 años. CANAL AV: Down, IC grave; cirugía a los 4-6 meses. CIV: ↑VI, soplo SISTÓLICO; percutáneo/cirugía a los 6-12 meses. DAP: ↑VI, soplo CONTINUO; prematuros → IBUPROFENO i.v.; a término → percutáneo. CoA neonatal: shock, ↓pulsos femorales → PGE1 → cirugía; postductal: HTA en joven, Roesler y signo del 3; tratar si síntomas o gradiente > 20 mmHg.",
   [], img=["CD_T13_tabla1_resumen_congenitas.png"])
c2(D, T, "Tabla 1 (resumen): CIANÓTICAS — TGA, DVPAT, truncus, Fallot, Ebstein y atresia tricuspídea (clave y tratamiento).",
   "TGA: RN con hipoxia aguda, «huevo»; PGE1 → atrioseptostomía → SWITCH de Jatene < 3 semanas. DVPAT: «8/muñeco de nieve»; cirugía (URGENTE si obstruido). TRUNCUS: Di George. FALLOT: lactancia, crisis cianóticas, «zueco»; cuclillas + O2 + betabloqueante; cirugía 4-6 meses. EBSTEIN: tricúspide baja + WPW; cirugía. ATRESIA TRICUSPÍDEA: Blalock-Taussig → Glenn → Fontan.",
   [], img=["CD_T13_tabla1_resumen_congenitas.png"])
c2(D, T, "Cardiopatías congénitas: ASOCIACIONES típicas y SIGNOS RADIOLÓGICOS típicos.",
   "ASOCIACIONES: CANAL AV completo → DOWN · DAP → PREMATUROS y RUBÉOLA · CoA → TURNER y VÁLVULA AÓRTICA BICÚSPIDE · EBSTEIN → WPW · TRUNCUS → DI GEORGE. Rx: CoA → signo del «3» y muescas de ROESLER · TGA → HUEVO colgando de un hilo · DVPAT → «8» o MUÑECO DE NIEVE · FALLOT → ZUECO.",
   [], img=["CD_T13_recuerda_asociaciones_Rx.png", "CD_T13_fig10_Rx_zueco_huevo_munieco.jpg"])
c2(D, T, "PROFILAXIS de endocarditis en cardiopatías congénitas: antes de qué procedimiento y en qué grupos.",
   "SOLO antes de procedimientos DENTALES de riesgo (encía, región periapical o perforación de la mucosa oral) y SOLO en congénitas de ALTO RIESGO: 1) CIANÓTICAS no corregidas, con correcciones PALIATIVAS (shunts, conductos) o corregidas con DEFECTOS RESIDUALES 2) corregidas con MATERIAL PROTÉSICO durante los 6 MESES siguientes 3) corregidas con material protésico con DEFECTOS RESIDUALES.",
   [], img=["CD_T13_recuerda_profilaxis_endocarditis.png"])
# --- Casos
case(D, T + " caso", "Caso (MIR 2025 #97, reescrita) · ¿Qué hallazgo NO esperarías en una mujer de 28 años con una CIA EVOLUCIONADA?",
     ["A) Soplo mesosistólico", "B) Silueta cardiaca aumentada en la Rx", "C) BRD en el ECG", "D) HIPERTROFIA del VENTRÍCULO IZQUIERDO"],
     "D) Hipertrofia del VI: en la CIA lo que se sobrecarga es el lado DERECHO.",
     ["La sangre pasa de AI a AD → sobrecarga de volumen de AD, VD y arteria pulmonar; el VI recibe incluso menos.",
      "A sí se espera: soplo MESOSISTÓLICO PULMONAR por HIPERAFLUJO (pasa más sangre por una válvula pulmonar normal; no es del agujero). B: cardiomegalia por AD y VD grandes. C: BRD por la dilatación del VD."])
case(D, T + " caso", "Caso (MIR 2024 #119, reescrita) · RN a término CIANÓTICO, pO2 30 mmHg (normal en RN 60-90), HVD en el ECG e imagen «DE HUEVO» en la Rx. ¿Diagnóstico?",
     ["A) D-transposición de grandes arterias", "B) DAP", "C) Tetralogía de Fallot", "D) Ebstein"],
     "A) D-TRANSPOSICIÓN de grandes arterias.",
     ["Cianosis DESDE EL NACIMIENTO + «huevo colgando de un hilo» = TGA. El Fallot cianosa en la LACTANCIA (con el llanto) y da «zueco»."],
     siglas=[("HVD", "hipertrofia del ventrículo derecho")])
case(D, T + " caso", "Caso (MIR 2022 #81, reescrita) · Sobre las CIV en la infancia, señala la INCORRECTA:",
     ["A) Salvo la aórtica bicúspide, la CIV es la congénita más frecuente", "B) Las de la porción media y apical son musculares", "C) La repercusión depende del tamaño", "D) Las MEMBRANOSAS son las más frecuentes Y las que MÁS se cierran solas"],
     "D) Falsa: las MEMBRANOSAS son las MÁS FRECUENTES (80 %), pero las que MÁS se cierran solas son las MUSCULARES.",
     ["A, B y C son verdaderas. La CIV es la congénita más frecuente en neonatos y la 2.ª en adultos (tras la aórtica bicúspide)."],
     pista="Membranosa = la más frecuente; muscular = la que más se cierra sola.")
case(D, T + " caso", "Caso (MIR 2019 #175, reescrita) · Chico de 15 años con CIA OSTIUM SECUNDUM y shunt I→D significativo. ¿Qué hallazgo apoya el diagnóstico?",
     ["A) Cianosis", "B) Soplo sistólico de eyección PULMONAR + DESDOBLAMIENTO AMPLIO y FIJO del 2.º ruido", "C) PA diastólica cercana a 0", "D) Ausencia de pulsos en las piernas"],
     "B) Soplo eyectivo pulmonar + DESDOBLAMIENTO AMPLIO Y FIJO del 2.º ruido (el «mantra» de la CIA).",
     ["A: la cianosis solo aparece si el shunt se invierte (Eisenmenger). D: coartación. C: no corresponde."])
case(D, T + " caso", "Caso (MIR 2017 #174, reescrita) · Niño de 9 años con FATIGABILIDAD y DISNEA de esfuerzo; soplo al nacer sin seguimiento. CARA y MANOS ROSADAS, PIERNAS CIANÓTICAS. ¿Qué lo explica?",
     ["A) Tetralogía de Fallot", "B) CIV con hipertensión pulmonar", "C) DAP con síndrome de EISENMENGER", "D) Coartación de aorta"],
     "C) DUCTUS ARTERIOSO PERSISTENTE en situación de EISENMENGER (cianosis DIFERENCIAL).",
     ["Paso a paso: 1) la diferencia brazos-piernas es de COLOR (cianosis), no de pulsos o presión → no es coartación (D); 2) cianosis tardía en un niño con soplo sin seguimiento → un shunt I→D que se INVIRTIÓ (Eisenmenger); 3) el ductus une la AP con la aorta DESPUÉS de la subclavia izquierda → la sangre sin oxigenar va solo a ABDOMEN y PIERNAS; cabeza y brazos siguen rosados.",
      "B: una CIV con Eisenmenger daría cianosis en TODO el cuerpo (la mezcla ocurre dentro del corazón). A: el Fallot da crisis cianóticas desde la lactancia, no pasa desapercibido hasta los 9 años."],
     pista="Cianosis SOLO en las PIERNAS = DAP con Eisenmenger. Diferencia de PULSOS/PA en las piernas = coartación.")
case(D, T + " caso", "Caso (propia) · RN de 2 días que, al CERRARSE EL DUCTUS, entra en IC grave y SHOCK; eco: mitral y aórtica diminutas, VI diminuto y aorta ascendente hipoplásica. Tras PGE1, ¿primera cirugía del plan?",
     ["A) Switch de Jatene", "B) NORWOOD", "C) Fontan", "D) Cierre percutáneo de la CIA"],
     "B) NORWOOD (después Glenn a los 3-6 meses y Fontan a los 3 años).",
     ["Hipoplasia de cavidades izquierdas / Shone = ventrículo funcional DERECHO: depende del ductus para llevar sangre al cuerpo; por eso se cae al cerrarse y se mantiene con PGE1.",
      "A: es para la TGA. C: es la 3.ª etapa, a los 3 años. D: la CIA hay que AGRANDARLA (parte del Norwood), no cerrarla."])

save('cards_t13b5.json')
print(len(cards))
