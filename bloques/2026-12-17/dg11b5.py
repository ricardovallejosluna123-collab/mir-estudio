# -*- coding: utf-8 -*-
# DG T11 B5 (17 dic): encefalopatía, gastropatía, trombosis portal y cuadro resumen
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"PBE": "peritonitis bacteriana espontánea", "PMN": "polimorfonucleares (neutrófilos)", "TC": "tomografía computarizada", "AINE": "antiinflamatorios no esteroideos", "HTP": "hipertensión portal",
 "MELD": "escala de gravedad del hígado que ordena la lista de trasplante", "INR": "medida del tiempo de coagulación (normal ≈ 1)", "IBP": "inhibidor de la bomba de protones", "MARS": "diálisis con albúmina que limpia la sangre",
 "TIPS": "derivación portosistémica intrahepática transyugular (tubo que une la porta con la suprahepática)"})
C = [("GPVH", "gradiente de presión venosa hepática"), ("Hb", "hemoglobina")]
D = "MIR::Digestivo::(Top 06) T11 Cirrosis y complicaciones::B5 Encefalopatia, gastropatia y trombosis portal"
T = "DG_T11 B5"
c2(D, T, "ENCEFALOPATÍA HEPÁTICA: por qué aparece, un dato de cada uno de los 4 GRADOS y en cuáles hay ASTERIXIS.",
   "POR QUÉ: la sangre del intestino SE SALTA EL HÍGADO y el AMONIO llega al cerebro. GRADO 1: euforia o depresión, SUEÑO ALTERADO. GRADO 2: ASTERIXIS, somnolencia, conducta rara. GRADO 3: muy dormido pero DESPIERTA, habla ininteligible. GRADO 4: COMA. ASTERIXIS: grados 1 a 3, en el coma no.",
   ["Diagnóstico CLÍNICO: ni el amonio ni el electroencefalograma hacen falta", "Electroencefalograma: ondas LENTAS y de ALTO voltaje", "Focalidad neurológica: rara; si la hay, busca otra causa"],
   trampa="EDEMA CEREBRAL: en el fallo hepático AGUDO sí; en la CIRROSIS, no.", recuerda="asterixis = temblor aleteante: al extender las manos, caen a sacudidas.")
c2(D, T, "ENCEFALOPATÍA HEPÁTICA: ¿qué desencadenante descartas PRIMERO y con qué pruebas? Nombra OTROS 4. (MIR 15, 43; 26, 208)",
   "PRIMERO: INFECCIÓN. PRUEBAS: PARACENTESIS si hay ascitis, HEMOCULTIVOS, ORINA y a veces radiografía de tórax. OTROS 4: HEMORRAGIA digestiva, ESTREÑIMIENTO, BENZODIACEPINAS y POTASIO BAJO.",
   ["También: diuréticos, AINE, alcalosis, deshidratación, falta de oxígeno, urea alta y exceso de proteínas", "La encefalopatía puede ser el ÚNICO síntoma de la infección", "Quitar el desencadenante es lo más importante del tratamiento"],
   mnemo="SEPB: Sangre, Estreñimiento, Potasio bajo, Benzodiacepinas.", pista="Fármaco recién empezado en el enunciado = suele ser el culpable.")
c2(D, T, "ENCEFALOPATÍA HEPÁTICA: los pasos del TRATAMIENTO en orden. ¿Cómo actúan la LACTULOSA y la RIFAXIMINA y cuándo se añade esta? (MIR 26, 208)",
   "1) QUITAR el desencadenante. 2) LACTULOSA o lactitol, 1.ª línea: las bacterias la FERMENTAN, el colon se ACIDIFICA y se absorbe MENOS AMONIO; además es LAXANTE. 3) RIFAXIMINA, se añade tras el 2.º EPISODIO: antibiótico que no se absorbe, menos bacterias que fabrican amonio y MENOS RECAÍDAS. 4) SIGUE RECAYENDO: mirar el MELD.",
   ["Lactulosa: por boca, por sonda si está muy dormido, o en enema", "MARS y Prometheus: mejoran la encefalopatía, NO la supervivencia"], img=["DG_T11_flujograma_encefalopatia.png", "DG_T11_recuerda_rifaximina.png"],
   trampa="La rifaximina va JUNTO a la lactulosa, no en su lugar.")
c2(D, T, "ENCEFALOPATÍA que RECAE pese a lactulosa y rifaximina: ¿qué haces si el MELD es BAJO y si es ALTO? ¿Qué 3 datos forman el MELD? ¿Y el TIPS?",
   "MELD BAJO + comunicación grande: EMBOLIZARLA (puede subir la presión portal). MELD > 15: TRASPLANTE. DATOS DEL MELD: BILIRRUBINA, INR y CREATININA. TIPS: NO, la EMPEORA.",
   ["El trasplante es el mejor tratamiento a largo plazo", "Así lo preguntó el MIR 2019 #77: ¿cuál NO entra en el MELD? → la hemoglobina"], mnemo="MELD = BIC: Bilirrubina, INR, Creatinina. MELD bajo, TAPA; MELD alto, TRASPLANTA.")
c2(D, T, "GASTROPATÍA de la hipertensión portal: imagen en la endoscopia, dónde está, qué clínica da y TRATAMIENTO.",
   "IMAGEN: mucosa en «MOSAICO» o «PIEL DE SERPIENTE». DÓNDE: CUERPO y FUNDUS. CLÍNICA: sangra poco a poco → ANEMIA FERROPÉNICA crónica. TRATAMIENTO: BETABLOQUEANTE + HIERRO.",
   ["Cómo leer la imagen: red de líneas BLANCAS que encierra casillas rosadas", "A veces sangrado agudo, más leve que el de las varices"], img=["DG_T11_endoscopia_gastropatia_mosaico_1.png"])
c2(D, T, "TROMBOSIS PORTAL: clínica de la AGUDA y de la CRÓNICA, tratamiento y qué 2 causas es OBLIGATORIO buscar si NO hay cirrosis. (MIR 25, 17)",
   "AGUDA: DOLOR + ASCITIS + empeora el hígado; Doppler SIN FLUJO. CRÓNICA: asintomática, CAVERNOMATOSIS. TRATAMIENTO: ANTICOAGULACIÓN; si fracasa, trombólisis por catéter. SIN CIRROSIS, BUSCAR: 1.º INFLAMACIÓN del abdomen (pancreatitis, diverticulitis), 2.º TROMBOFILIA.",
   ["Se trata sobre todo si es aguda con síntomas o candidato a trasplante", "En el cirrótico: sangre lenta + coagulación alterada", "Cavernomatosis = ovillo de venitas que sustituye a la porta", "La trombosis puede ser la PRIMERA manifestación de la trombofilia"],
   img=["DG_T11_MIR2025_17_trombosis_portal_anotada.png"])
c2(D, T + " cuadro", "Cuadro resumen de la cirrosis (1/3) · VARICES SIN SANGRAR, HEMORRAGIA AGUDA y YA SANGRÓ: ¿cuál es el tratamiento de cada una?",
   "SIN SANGRAR: CARVEDILOL. HEMORRAGIA AGUDA: somatostatina o terlipresina + CEFTRIAXONA → LIGADURA < 12 H; si falla, TIPS. YA SANGRÓ: CARVEDILOL + LIGADURA.", [], img=["DG_T11_cuadro_parte1.png"], siglas=C)
c2(D, T + " cuadro", "Cuadro resumen de la cirrosis (2/3) · ASCITIS, PERITONITIS ESPONTÁNEA y PERITONITIS SECUNDARIA: ¿dato llave del líquido y tratamiento de cada una?",
   "ASCITIS: gradiente > 1,1 y proteínas < 2,5 g/dl; sin sal → ESPIRONOLACTONA ± furosemida. ESPONTÁNEA: PMN ≥ 250 y UN germen; CEFTRIAXONA + ALBÚMINA. SECUNDARIA: VARIOS gérmenes y GLUCOSA < 50; TC → CIRUGÍA.", [], img=["DG_T11_cuadro_parte2.png"])
c2(D, T + " cuadro", "Cuadro resumen de la cirrosis (3/3) · HEPATORRENAL, ENCEFALOPATÍA, GASTROPATÍA y TROMBOSIS PORTAL: ¿dato llave y tratamiento de cada una?",
   "HEPATORRENAL: no mejora con volumen; ALBÚMINA + TERLIPRESINA. ENCEFALOPATÍA: ASTERIXIS; LACTULOSA, y rifaximina al 2.º episodio. GASTROPATÍA: MOSAICO + anemia; BETABLOQUEANTE + HIERRO. TROMBOSIS PORTAL: Doppler SIN FLUJO; ANTICOAGULAR.", [], img=["DG_T11_cuadro_parte3.png"])
case(D, T + " caso", "Caso (MIR 2026 #208, reescrita; anulada en el original) · Mujer de 66 años con cirrosis y ascitis, con espironolactona y furosemida. Somnolienta, desorientada y con asterixis. Afebril, sin foco infeccioso aparente. ¿Qué medida NO está indicada al ingreso?",
   ["A) Paracentesis diagnóstica", "B) Antibiótico intravenoso de amplio espectro de entrada", "C) Lactulosa por vía oral", "D) Revisar los diuréticos y medir sodio, potasio y creatinina"],
   "B) ANTIBIÓTICO DE AMPLIO ESPECTRO sin foco: se BUSCA la infección, no se trata «por si acaso».",
   ["A) sí: la PBE puede dar solo encefalopatía", "C) sí: es la 1.ª línea", "D) sí: los diuréticos y el potasio bajo la desencadenan", "Se anuló porque otra opción era medir el AMONIO, que tampoco aporta: el diagnóstico es clínico"])
case(D, T + " caso", "Caso (MIR 2024 #133, reescrita) · Varón de 58 años con cirrosis por hígado graso. 4 ingresos por confusión pese a lactulosa y rifaximina. La TC muestra una comunicación portosistémica grande. MELD 18 (trasplante si > 15), Child-Pugh B8. Sin contraindicaciones para cirugía. ¿Tratamiento más apropiado?",
   ["A) Embolizar la comunicación portosistémica", "B) Colocar un TIPS", "C) MARS cada semana", "D) Trasplante hepático"],
   "D) TRASPLANTE HEPÁTICO: MELD > 15.",
   ["A) se descarta: sería lo indicado con MELD BAJO; aquí el problema es un hígado muy dañado", "B) se descarta: empeora la encefalopatía", "C) se descarta: no mejora la supervivencia"], pista="El MELD decide: alto = trasplante.")
case(D, T + " caso fallada", "Caso · Varón de 61 años con cirrosis Child A, sin ascitis. Hace 3 días empezó a tomar lorazepam para dormir. Hoy está somnoliento y con asterixis. Analítica, orina, hemocultivos y radiografía normales; deposiciones normales. Es su PRIMER episodio. ¿Qué haces?",
   ["A) Retirar el lorazepam y dar lactulosa", "B) Iniciar rifaximina sola de forma indefinida", "C) Mantener el lorazepam y añadir una dieta sin proteínas", "D) Pedir un electroencefalograma y no tratar hasta confirmar"],
   "A) RETIRAR EL LORAZEPAM y dar LACTULOSA.",
   ["Paso a paso: asterixis = encefalopatía → sin infección ni estreñimiento → ¿qué ha cambiado? Una BENZODIACEPINA → se quita + 1.ª línea", "B) se descarta (la que marcaste): es para el 2.º episodio, va junto a la lactulosa y no quita el desencadenante", "C) se descarta: mantiene al culpable; y sin proteínas el cirrótico se desnutre", "D) se descarta: el diagnóstico es clínico"],
   pista="1.º quita la causa. Fármaco recién empezado = culpable.")
case(D, T + " caso fallada", "Caso · Varón de 52 años con cirrosis y encefalopatía que se repite cada mes pese a lactulosa y rifaximina, sin desencadenante. MELD 8 (trasplante si > 15). La TC muestra una comunicación esplenorrenal de gran tamaño. ¿Qué opción es razonable?",
   ["A) TIPS", "B) Embolizar la comunicación, vigilando que no empeore la hipertensión portal", "C) Trasplante hepático urgente", "D) Anticoagulación indefinida"],
   "B) EMBOLIZAR LA COMUNICACIÓN: MELD BAJO + comunicación grande.",
   ["Paso a paso: falla lo habitual → MELD 8 = el hígado aún funciona → recae porque la sangre se lo salta → se TAPA", "A) se descarta (tu duda): el TIPS ABRE otra comunicación, justo lo contrario", "C) se descarta: con MELD 8 no está indicado", "D) se descarta: no hay trombosis"])
case(D, T + " caso", "Caso · Mujer de 63 años con cirrosis. Hemoglobina 8,6 g/dl (normal 12-16), ferritina 7 ng/ml (normal 15-150). No ha visto sangre en las heces ni ha vomitado. Gastroscopia sin varices ni úlceras; el cuerpo del estómago se ve como en la imagen. ¿Cuál es la base del tratamiento?",
   ["A) Betabloqueante y hierro", "B) IBP y erradicar Helicobacter pylori", "C) Cianoacrilato en el fundus", "D) Gastrectomía por linitis plástica"],
   "A) BETABLOQUEANTE + HIERRO: gastropatía de la hipertensión portal.",
   ["Cómo leer la imagen: red de líneas BLANCAS que encierra casillas rosadas = MOSAICO; no hay variz ni úlcera", "B) se descarta: no hay úlcera", "C) se descarta: es para las varices gástricas", "D) se descarta: la linitis da un estómago rígido, con pliegues gruesos que no se distienden"],
   fimg=["DG_T11_endoscopia_gastropatia_mosaico_2.png"], img=["DG_T11_endoscopia_gastropatia_mosaico_2_anotada.png"], pista="Cirrosis + ferropenia sin sangrado visible + mosaico = gastropatía.")
case(D, T + " caso", "Caso · Mujer de 33 años sana, que toma anticonceptivos. Dolor abdominal desde hace 4 días. Doppler: vena porta sin flujo, con hígado de aspecto normal. La TC no encuentra inflamación ni tumor. ¿Cuál es la conducta más adecuada?",
   ["A) Observar, porque en pacientes sin cirrosis no se trata", "B) Trombólisis por catéter como primera medida", "C) Anticoagular y estudiar una trombofilia", "D) TIPS urgente"],
   "C) ANTICOAGULAR + ESTUDIAR TROMBOFILIA.",
   ["Paso a paso: trombosis portal aguda sin cirrosis → sin inflamación en el abdomen → buscar trombofilia", "A) se descarta: aguda y con síntomas SÍ se trata", "B y D) se descartan: solo si fracasa la anticoagulación"])
save('/home/claude/mir-estudio/bloques/2026-12-17/cards_DG_T11_B5.json'); print(len(cards))
