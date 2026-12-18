# -*- coding: utf-8 -*-
# DG T11 B4 (17 dic): PBE y síndrome hepatorrenal
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"PBE": "peritonitis bacteriana espontánea", "PBS": "peritonitis bacteriana secundaria", "PMN": "polimorfonucleares (neutrófilos)", "TC": "tomografía computarizada", "LDH": "lactato deshidrogenasa", "ADH": "hormona antidiurética",
 "AINE": "antiinflamatorios no esteroideos (ibuprofeno y similares)", "TIPS": "derivación portosistémica intrahepática transyugular (tubo que une la porta con la suprahepática)"})
TB = [("LA", "líquido ascítico"), ("ATB", "antibiótico"), ("3G", "de tercera generación")]
D = "MIR::Digestivo::(Top 06) T11 Cirrosis y complicaciones::B4 Peritonitis bacteriana y hepatorrenal"
T = "DG_T11 B4"
c2(D, T, "PERITONITIS BACTERIANA ESPONTÁNEA: qué es, cuándo SOSPECHARLA y quién tiene más riesgo. (MIR)",
   "QUÉ ES: el líquido ascítico se infecta SIN perforación ni foco. SOSPECHARLA: todo cirrótico con ascitis y FIEBRE, DOLOR, íleo, ENCEFALOPATÍA, FALLO RENAL o que empeora SIN EXPLICACIÓN. MÁS RIESGO: PBE previa, HEMORRAGIA digestiva, PROTEÍNAS < 15 g/l en el líquido, cirrosis avanzada, desnutrición, alcohol y procedimientos.",
   ["Puede dar muy pocos síntomas", "Mortalidad 20 %", "Complicaciones: fallo renal (30 %), íleo, hemorragia digestiva y shock", "Menos proteínas en el líquido = menos defensas"], pista="La ascitis sola NO duele. Si duele, PINCHA.")
c2(D, T, "PBE (peritonitis bacteriana espontánea): con qué dato se DIAGNOSTICA, gérmenes más frecuentes y sensibilidad del Gram y del cultivo. (MIR)",
   "DIAGNÓSTICO: PMN ≥ 250/mm³, y basta para tratar. GÉRMENES: E. COLI y KLEBSIELLA > neumococo, UNO SOLO. GRAM: positivo en el 25 %. CULTIVO: positivo en el 50 %.",
   ["El cultivo se siembra a pie de cama en frascos de HEMOCULTIVO"], trampa="Cultivo NEGATIVO no la descarta. No se espera al cultivo.")
c2(D, T, "PBE (peritonitis bacteriana espontánea): antibiótico de elección, qué se AÑADE y para qué, duración y control a las 48 horas. (MIR 16, 74)",
   "ANTIBIÓTICO: CEFTRIAXONA o CEFOTAXIMA. SE AÑADE: ALBÚMINA intravenosa; evita el FALLO RENAL y mejora la SUPERVIVENCIA. DURACIÓN: 5-10 días. A LAS 48 H: repetir la paracentesis; los PMN deben bajar MÁS DEL 25 %.",
   ["Si no bajan: piensa en peritonitis SECUNDARIA o en RESISTENCIA", "Cefalosporina de 3.ª generación: rompe la pared de los bacilos gramnegativos"],
   mnemo="La ALBÚMINA salva al riñón 3 veces: paracentesis grande, PBE y hepatorrenal.")
c2(D, T, "PERITONITIS SECUNDARIA en el cirrótico: qué es, los 4 datos del LÍQUIDO que la sugieren y el paso SIGUIENTE. (MIR)",
   "QUÉ ES: víscera PERFORADA o ABSCESO. LOS 4 DATOS: cultivo POLIMICROBIANO + GLUCOSA < 50 mg/dl + PROTEÍNAS > 10 g/l + LDH > 225 U/l. SIGUIENTE: TC de abdomen → antibiótico + CIRUGÍA.",
   ["Es el 15 % de las peritonitis del cirrótico", "Por qué: muchas bacterias se comen la glucosa; la víscera rota vierte proteínas y LDH"],
   img=["DG_T11_tabla6_peritonitis.png"], trampa="La TC NO es un dato del líquido: es el paso siguiente. No olvides los VARIOS GÉRMENES.", siglas=TB)
c2(D, T, "BACTERIASCITIS: cómo se define y qué haces si tiene FIEBRE y si está ASINTOMÁTICO.",
   "DEFINICIÓN: cultivo POSITIVO con PMN < 250/mm³. CON FIEBRE: tratar como una PBE. ASINTOMÁTICO: REPETIR la paracentesis y tratar si los PMN son ≥ 250 o el cultivo sigue positivo.",
   ["El 20-40 % acaba en PBE: no se ignora"], img=["DG_T11_tabla6_peritonitis.png"], mnemo="Con fiebre, TRATA. Sin síntomas, REPITE.", siglas=TB)
c2(D, T, "PROFILAXIS de la PBE (peritonitis bacteriana espontánea): las 3 situaciones, con qué fármaco y cuánto tiempo. (MIR 20, 99)",
   "YA TUVO UNA PBE: NORFLOXACINO INDEFINIDO. HEMORRAGIA DIGESTIVA: ceftriaxona intravenosa o norfloxacino, 5 DÍAS. PROTEÍNAS < 15 g/l + ENFERMEDAD AVANZADA: norfloxacino indefinido o hasta el trasplante.",
   ["Enfermedad avanzada: bilirrubina alta, sodio bajo o fallo renal", "Norfloxacino: quinolona oral que limpia el intestino de gramnegativos sin tocar casi el resto", "Así lo preguntó el MIR 2020 #99: Child B con ascitis y PBE previa → norfloxacino"])
c2(D, T, "SÍNDROME HEPATORRENAL: qué es, por qué falla el riñón y cuál es su desencadenante más importante.",
   "QUÉ ES: fallo renal por FALTA DE RIEGO, no por lesión. POR QUÉ: arterias del intestino dilatadas → poco volumen útil → renina, simpático y ADH → el riñón se CIERRA. DESENCADENANTE: la PBE.",
   ["Otros: diuréticos, hemorragia, diarrea, hepatitis alcohólica y PARACENTESIS GRANDE SIN ALBÚMINA", "Afecta al 10 % de las cirrosis avanzadas", "También influye la inflamación del túbulo renal"])
c2(D, T, "SÍNDROME HEPATORRENAL: ¿cómo lo distingues de un fallo PRERRENAL, de una LESIÓN del riñón y de un TÓXICO?",
   "PRERRENAL: los dos tienen SODIO EN ORINA BAJO, pero el prerrenal MEJORA CON VOLUMEN y el hepatorrenal NO. LESIÓN DEL RIÑÓN: sedimento o ecografía ALTERADOS; en el hepatorrenal son NORMALES. TÓXICO: descartar AINE y diuréticos.",
   ["Es un diagnóstico de EXCLUSIÓN"], trampa="El sodio en orina bajo NO los separa: lo tienen los dos.")
c2(D, T, "SÍNDROME HEPATORRENAL: tratamiento en orden, cómo actúa el tratamiento inicial y cuál es el único CURATIVO.",
   "1) QUITAR el desencadenante y los diuréticos. 2) ALBÚMINA + TERLIPRESINA. 3) TIPS si no responde. 4) CURATIVO: solo el TRASPLANTE.",
   ["Terlipresina: contrae las arterias del intestino. Albúmina: rellena la sangre. Juntas, devuelven riego al riñón", "TIPS: aquí da peores resultados", "Diálisis: casos raros, como puente al trasplante"])
c2(D, T + " deteccion_rapida", "Cirrótico con ascitis, detección rápida: ¿qué es y qué haces? 1) Confuso, sin fiebre ni dolor. 2) PMN 900 y un solo germen. 3) PMN 6.000, varios gérmenes y glucosa 28. 4) Creatinina que sube, sedimento normal y no mejora con volumen.",
   "1) Posible PBE → PARACENTESIS ya. 2) PBE → CEFTRIAXONA + ALBÚMINA. 3) SECUNDARIA → TC y CIRUGÍA. 4) HEPATORRENAL → ALBÚMINA + TERLIPRESINA.", [])
case(D, T + " caso fallada", "Caso · Varón de 63 años con cirrosis y ascitis. Su familia lo nota confuso desde ayer. Afebril y sin dolor abdominal. Creatinina 1,5 mg/dl (normal 0,7-1,2), antes 0,9. ¿Qué prueba es prioritaria?",
   ["A) Paracentesis diagnóstica", "B) TC de abdomen con contraste", "C) Electroencefalograma", "D) Biopsia hepática"],
   "A) PARACENTESIS DIAGNÓSTICA: puede ser una PBE.",
   ["Paso a paso: ascitis + confusión nueva + creatinina que sube = empeora sin explicación → hay que mirar el líquido", "La falta de fiebre y de dolor NO la descarta", "B) se descarta (tu duda): la TC va DESPUÉS, si el líquido sugiere una secundaria; y el contraste puede dañar el riñón", "C) se descarta: no busca la causa", "D) se descarta: no es urgente y puede sangrar"],
   pista="Cirrótico con ascitis que empeora = PINCHA primero.")
case(D, T + " caso fallada", "Caso · Mujer de 55 años con cirrosis y ascitis, asintomática, con una paracentesis programada: PMN 110/mm³. A los 2 días el cultivo crece con E. coli. Sigue sin fiebre ni dolor. ¿Cuál es la actitud?",
   ["A) Cirugía por peritonitis secundaria", "B) Ceftriaxona 10 días en todos los casos", "C) Repetir la paracentesis y tratar si los PMN son ≥ 250 o el cultivo sigue positivo", "D) Ignorar el resultado, porque siempre es contaminación"],
   "C) REPETIR LA PARACENTESIS: es una BACTERIASCITIS asintomática.",
   ["Paso a paso: PMN < 250 = no es PBE → cultivo positivo = bacteriascitis → sin síntomas = repetir", "A) se descarta: la secundaria tiene PMN altos y varios gérmenes", "B) se descarta (tu duda): falla el «en TODOS los casos»; se trata directamente si hay fiebre", "D) se descarta: el 20-40 % acaba en PBE"], pista="Desconfía de «siempre» y «en todos los casos».")
case(D, T + " caso", "Caso · Varón de 70 años con cirrosis, dolor abdominal y fiebre. Líquido ascítico: 6.200 PMN/mm³, glucosa 28 mg/dl, proteínas 34 g/l, LDH 640 U/l. Cultivo con E. coli, Enterococcus y anaerobios. ¿Siguiente paso?",
   ["A) Completar 7 días de ceftriaxona y repetir la paracentesis", "B) TC abdominal y valoración por cirugía", "C) Añadir terlipresina y albúmina", "D) Norfloxacino indefinido"],
   "B) TC ABDOMINAL Y CIRUGÍA: peritonitis SECUNDARIA.",
   ["Paso a paso: VARIOS gérmenes + glucosa < 50 + proteínas > 10 g/l + LDH > 225 = víscera perforada", "A) se descarta: es la pauta de la espontánea; aquí hay un agujero que cerrar", "C) se descarta: es el tratamiento del hepatorrenal", "D) se descarta: es la profilaxis tras una espontánea"])
case(D, T + " caso", "Caso · Varón de 60 años con cirrosis Child C y ascitis. La creatinina pasa de 1 a 2,9 mg/dl (normal 0,7-1,2) en 10 días. Sodio en orina 6 mEq/l (bajo: < 20). Sedimento y ecografía renal normales. Se suspenden los diuréticos y se expande con volumen 48 horas, sin mejoría. No toma otros fármacos. ¿Qué inicias?",
   ["A) Furosemida intravenosa a dosis altas", "B) Corticoides por una glomerulonefritis", "C) Solo suero salino durante una semana más", "D) Albúmina y terlipresina"],
   "D) ALBÚMINA + TERLIPRESINA: síndrome HEPATORRENAL.",
   ["Paso a paso: sodio en orina bajo = falta de riego → no mejora con volumen = no es prerrenal → sedimento y ecografía normales = no hay lesión → hepatorrenal", "A) se descarta: le quita aún más volumen", "B) se descarta: el sedimento tendría sangre y proteínas", "C) se descarta: ya no respondió al volumen"])
save('/home/claude/mir-estudio/bloques/2026-12-17/cards_DG_T11_B4.json'); print(len(cards))
