# -*- coding: utf-8 -*-
import sys,re,os; RAIZ='/home/claude/mir-estudio'; sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"OCI":"orificio cervical interno","CRL":"longitud del embrión, de la cabeza a la nalga","CID":"coagulación intravascular diseminada","β-HCG":"hormona del embarazo","MTX":"metotrexato","EIP":"enfermedad inflamatoria pélvica","DIU":"dispositivo intrauterino","SAF":"síndrome antifosfolípido","HTA":"hipertensión arterial","PA":"presión arterial","PAS":"presión arterial sistólica","PAD":"presión arterial diastólica","CIR":"crecimiento intrauterino restringido","HELLP":"hemólisis, transaminasas altas y plaquetas bajas","LDH":"lactato deshidrogenasa","AST":"transaminasa GOT","ALT":"transaminasa GPT","PlGF":"factor de crecimiento placentario","sFlt-1":"proteína que bloquea al PlGF","AAS":"ácido acetilsalicílico","IECA":"inhibidores de la enzima convertidora de angiotensina","ARA-II":"antagonistas del receptor de la angiotensina II","HBPM":"heparina de bajo peso molecular","IMC":"índice de masa corporal","FIV":"fecundación in vitro"})
G="MIR::Ginecologia::";RS=" reserva suspender_claude"
P5=G+"(Top 04) T5 Hemorragias del primer trimestre::"
D=P5+"B1 Aborto e incompetencia cervical";T="GC_T5 B1 deuda"
# ===== T5 B1 · 7 activas
c2(D,T+" fallo repe","Gestante del 1.er trimestre que sangra: ¿qué dato de la EXPLORACIÓN separa una AMENAZA de aborto de un aborto EN CURSO?","El CUELLO: CERRADO en la amenaza, ABIERTO en el aborto en curso.",
 ["Tu fallo: respondiste «el latido». En el aborto en curso el embrión sigue dentro y a veces aún tiene latido","Amenaza: sangrado + OCI cerrado + latido positivo","En curso: contracciones + OCI abierto → inevitable","Incompleto: expulsó una parte y quedan RESTOS","Completo: útero vacío; ceden el dolor y el sangrado","Diferido: OCI cerrado y embrión MUERTO sin expulsar"],img=["GC_T5_tabla2_hemorragias_1T.png"],
 pista="«Cuello abierto» = no hay vuelta atrás.")
c2(D,T+" fallo repe","¿Qué 2 hallazgos de la ecografía confirman un aborto DIFERIDO?","1) Embrión con CRL > 7 mm SIN LATIDO. 2) Saco > 25 mm VACÍO (sin embrión ni vesícula vitelina).",
 ["Te faltaron los «apellidos»: sin latido y vacío. Sin ellos, son embarazos normales","El saco vacío se llama HUEVO HUERO o gestación anembrionada","Dato de la profesora: si el CRL mide MENOS de 7 mm y no hay latido, PACIENCIA → repetir la ecografía en 7-10 días","Se sospecha si desaparecen los síntomas, el útero es pequeño para la fecha y baja la β-HCG"])
c2(D,T+" fallo","Aborto DIFERIDO (embrión muerto retenido): ¿qué complicación de la sangre se busca y qué se pide para detectarla?","CID. Se piden los PRODUCTOS DE DEGRADACIÓN DEL FIBRINÓGENO.",
 ["Por qué: la placenta muerta retenida suelta TROMBOPLASTINAS, que gastan los factores de coagulación","Tu fallo: «bajan las gonadotropinas» sirve para SOSPECHAR el diferido, no es su complicación"])
c2(D,T+" fallo repe","CERCLAJE cervical: ¿cuáles son sus 2 indicaciones, en qué semana se pone y cuándo se quita? (MIR 2014 #184)","1) ≥ 3 pérdidas → semana 12-14. 2) ≥ 1 pérdida + cérvix < 25 MM → antes de la semana 24.",
 ["Las pérdidas son del 2.º trimestre o partos pretérmino","Se quita en la semana 37, o antes si hay infección, rotura de la bolsa, sangrado o parto","NUNCA en gemelares ni si el cérvix corto es un hallazgo casual sin antecedentes → PROGESTERONA vaginal","Pesario: mismas indicaciones que el cerclaje","Dato de la profesora: antes, analítica para descartar infección (corioamnionitis)"],
 mnemo="De Claude: «3 → 12-14 · 1 + 25 → antes de 24 · se quita a la 37».")
case(D,T+" caso fallo","Caso (propia) · Gestante de 10 semanas, asintomática y Rh NEGATIVA. El cuello está cerrado y la ecografía muestra un embrión de CRL 12 mm SIN LATIDO. ¿Qué haces?",
 ["A) Repetir la ecografía en 7 días antes de decidir","B) Evacuación (aspiración o misoprostol) + gammaglobulina anti-D","C) Progesterona vaginal y reposo","D) Conducta expectante sin anti-D por tener menos de 12 semanas"],"B) EVACUAR + ANTI-D: es un aborto diferido confirmado.",
 ["Paso 1: CRL 12 mm (> 7) sin latido → diagnóstico HECHO","Paso 2: menos de 12 semanas → aspiración, legrado o misoprostol","Paso 3: Rh negativa → siempre ANTI-D, para proteger el siguiente embarazo","A) dudaste con ella: repetir solo sirve si el CRL es < 7 mm; aquí retrasa y aumenta el riesgo de CID","C) también dudaste: la progesterona es para la AMENAZA, con embrión vivo","D) se descarta: el anti-D se pone también antes de la semana 12"],
 pista="Más de 12 semanas → primero prostaglandinas y después legrado.")
case(D,T+" caso fallo","Caso (propia) · Gestante de 18 semanas con una conización hace 3 años. Perdió el embarazo anterior a las 19 semanas, SIN DOLOR. Hoy el cérvix mide 18 mm y no tiene contracciones. ¿Qué indicas?",
 ["A) Reposo absoluto y control en 2 semanas","B) Cerclaje cervical ahora","C) Tocolisis con atosibán","D) Nada: el cerclaje solo se pone en la semana 12-14"],"B) CERCLAJE AHORA: 1 pérdida + cérvix < 25 mm, antes de la semana 24.",
 ["Es una INCOMPETENCIA CERVICAL: dilatación INDOLORA del 2.º trimestre, con conización previa","D) fue tu respuesta: la semana 12-14 es para quien ya tiene 3 PÉRDIDAS","A) se descarta: el reposo no cierra el cuello","C) se descarta: no hay contracciones que frenar"],
 pista="Cuenta las pérdidas: 3 → por historia. 1 → mide el cérvix.")
case(D,T+" caso fallo","Caso (propia) · Gestación GEMELAR de 20 semanas, sin antecedentes obstétricos. En la ecografía el cérvix mide 20 mm. ¿Qué indicas?",
 ["A) Cerclaje cervical","B) Pesario cervical","C) Progesterona vaginal 200 mg por la noche hasta la semana 36","D) Cerclaje y retirarlo en la semana 34"],"C) PROGESTERONA VAGINAL nocturna hasta la semana 36.",
 ["A) fue tu respuesta: en GEMELARES nunca se pone cerclaje, mida lo que mida el cérvix","B) se descarta: el pesario tiene las mismas indicaciones que el cerclaje","D) se descarta por lo mismo que la A"],pista="Gemelar + cérvix corto → progesterona.")
# reserva
c2(D,T+RS+" repe","¿Cuál es la causa más frecuente de aborto PRECOZ y cuál la de aborto TARDÍO de repetición?","PRECOZ: anomalías CROMOSÓMICAS del embrión (trisomía). TARDÍO: INCOMPETENCIA CERVICAL.",
 ["Trisomía de un autosoma 44 % (la profesora: sobre todo la 16), monosomía X 24 %, triploidía 15 %","Precoz: antes de la semana 12. Tardío: entre la 12 y la 22","Otras causas: SAF y lupus, hipotiroidismo, diabetes, miomas, Mycoplasma"],mnemo="De Claude: precoz = falla el EMBRIÓN. Tardío = falla el CUELLO.")
case(D,T+RS+" caso repe","Caso (MIR 2018 #104, reescrita) · Mujer de 36 años con 3 abortos espontáneos en el 1.er trimestre. ¿Qué estudio NO pides en primer lugar?",
 ["A) Histerosalpingografía","B) Cariotipo de los dos miembros de la pareja","C) Anticuerpos antifosfolípido","D) Ecografía vaginal"],"A) La HISTEROSALPINGOGRAFÍA.",
 ["Mira si las trompas son permeables; si se queda embarazada, ya lo son","Aborto de repetición = ≥ 3 consecutivos","B), C) y D) sí forman parte del estudio (tabla)"],img=["GC_T5_tabla1_abortos_repeticion.png"],pista="De Claude, «TACÚ»: Tiroides, Anticuerpos, Cariotipo, Útero.")
case(D,T+RS+" caso repe","Caso (MIR 2019 #170, reescrita) · Mujer de 51 años con sangrado vaginal intenso desde hace 2 horas. Última regla hace 2 meses. Endometrio de 28 mm en la ecografía. ¿Qué pides PRIMERO?",
 ["A) β-HCG en sangre","B) Histeroscopia diagnóstica","C) Legrado diagnóstico-terapéutico","D) Estudio hormonal ginecológico"],"A) β-HCG: primero, descartar EMBARAZO.",
 ["Vale para cualquier sangrado en edad fértil, aunque tenga 51 años","B) y C) se descartan: no se entra en el útero sin descartar embarazo","D) se descarta: no cambia la urgencia"],pista="Edad fértil + sangrado o desmayo con dolor → test de embarazo antes que nada.")
c2(D,T+RS,"Aborto: ¿cómo se trata cada forma y qué 3 contraindicaciones absolutas tiene el MISOPROSTOL?","INCOMPLETO y DIFERIDO: aspiración, legrado o misoprostol. Contraindicado si hay ECTÓPICO, INFECCIÓN o INESTABILIDAD.",
 ["Misoprostol: análogo de prostaglandina; contrae el útero y abre el cuello. En < 12 semanas","Amenaza: reposo; la progesterona no está demostrada","Anti-D si es Rh negativa, en todos menos en la amenaza (dato de la profesora)"],mnemo="De Claude, «E-I-I»: Ectópico, Infección, Inestabilidad.")
c2(D,T+RS,"Tras un aborto incompleto: fiebre de 39 °C, dolor suprapúbico y restos MALOLIENTES. ¿Qué es, cómo se trata y cuándo se quita el útero?","ABORTO SÉPTICO: LEGRADO inmediato + ANTIBIÓTICOS intravenosos.",
 ["Gérmenes: E. coli, bacteroides y estreptococos","Histerectomía solo si hay Clostridium welchii o SHOCK séptico","Otras complicaciones: síndrome de ASHERMAN (adherencias tras un legrado) y perforación del útero (más en multíparas y abortos tardíos)"])
# ===== T5 B2 · ectópico
D=P5+"B2 Gestación ectópica";T="GC_T5 B2 deuda"
case(D,T+" caso fallo","Caso (propia) · Mujer de 25 años con amenorrea de 7 semanas y dolor BRUSCO en la fosa ilíaca derecha. Está pálida, con PA 75/40 mmHg y 130 lpm (normal 60-100). El fondo de saco de Douglas duele y el test de embarazo es positivo. ¿Qué haces?",
 ["A) Metotrexato intramuscular","B) β-HCG y ecografía de control en 48 horas","C) Laparotomía urgente con salpinguectomía","D) Conducta expectante"],"C) QUIRÓFANO YA: ectópico ROTO con shock hemorrágico.",
 ["Paso 1: test positivo + amenorrea + dolor en fosa ilíaca = ectópico","Paso 2: PA 75/40 + palidez + Douglas doloroso = sangre en el peritoneo","B) fue tu respuesta: las pruebas seriadas son para la paciente ESTABLE; aquí se desangra","A) y D) se descartan: exigen estabilidad","Laparotomía porque está inestable; si estuviera estable, laparoscopia"],
 pista="Test positivo + SHOCK → quirófano, sin más pruebas.")
case(D,T+" caso repe imagen","Caso (MIR 2025 #5, reescrita, con imagen) · Mujer de 18 años con dolor abdominal intenso, febrícula, test de embarazo positivo y manchado vaginal de 3 días. En la ecografía hay líquido libre. Tras aspirar sangre del abdomen, la laparoscopia muestra esta imagen. ¿Diagnóstico?",
 ["A) Gestación ectópica","B) Quiste de ovario complicado","C) Apendicitis aguda","D) Enfermedad inflamatoria pélvica"],"A) GESTACIÓN ECTÓPICA: trompa ABULTADA en el centro.",
 ["La sangre irrita el peritoneo y puede dar FEBRÍCULA: es la trampa","B) se descarta: el ovario se ve sano","C) y D) se descartan: test positivo + sangre en el abdomen"],
 fimg=["GC_T5_MIR2025_5_laparoscopia.png"],img=["GC_T5_MIR2025_5_laparoscopia_anotada.png"],pista="Test positivo + dolor + líquido libre → ectópico hasta demostrar lo contrario.")
c2(D,T+" fallo repe","Sospecha de embarazo ECTÓPICO: ¿qué 2 pruebas pides primero y qué resultado lo apoya mucho?","β-HCG + ECOGRAFÍA TRANSVAGINAL. β-HCG > 1.500 con el útero VACÍO.",
 ["Te faltó la ecografía: la β-HCG dice SI hay embarazo; la ecografía, DÓNDE está","En 48 h la β-HCG sube poco o hace MESETA (en el embarazo normal se duplica)","Endometrio engrosado (decidualizado), pero sin saco"],img=["GC_T5_fig7_algoritmo_metrorragia_1T.png"],
 det="Amenorrea de 6-7 semanas + sangrado escaso y OSCURO + dolor → ECTÓPICO.")
c2(D,T+" fallo repe","Embarazo ECTÓPICO: ¿qué da el diagnóstico de CERTEZA? (MIR 2025 #5)","LAPAROSCOPIA + ANATOMÍA PATOLÓGICA.",
 ["Tu fallo: la ecografía transvaginal es la de elección para la SOSPECHA; solo confirma si se ve el saco fuera del útero","No se le hace a todas: solo si hay dudas"],pista="«De elección» = ecografía. «Certeza» = laparoscopia.")
c2(D,T+" fallo","¿Qué es el signo de ARIAS-STELLA y es patognomónico del ectópico?","DECIDUA SIN VELLOSIDADES CORIALES en el contenido del útero. NO es patognomónico.",
 ["El útero se preparó, pero el embrión no está ahí","Es MUY SUGESTIVO de ectópico"],trampa="Te faltó la segunda parte: la opción «es patognomónico» es falsa.")
c2(D,T+" repe","Ectópico en la TROMPA: ¿qué 4 condiciones hay que cumplir para dar METOTREXATO?","ESTABLE, trompa < 3-4 CM, SIN LATIDO y β-HCG < 5.000.",
 ["Tienen que cumplirse TODAS","Es un antifolato: frena la división del trofoblasto","Con ÁCIDO FOLÍNICO, para proteger la médula","Contraindicado: enfermedad del hígado, anemia grave, leucopenia o plaquetas bajas","Dato de la profesora: es teratógeno; no debe quedarse embarazada en 4 meses","Fuera de la trompa (cornual, cervical): metotrexato aunque no cumpla todo, si está estable, porque operar sangra muchísimo"],
 mnemo="De Claude, «E-3-0-5»: Estable, 3 cm, 0 latidos, 5.000.")
c2(D,T+" fallo","Ectópico que hay que OPERAR: ¿qué técnica y qué vía?","SALPINGUECTOMÍA por LAPAROSCOPIA.",
 ["Te faltó la vía. Laparotomía solo si está INESTABLE","Se opera si no cumple los criterios del metotrexato: ≥ 4 cm, CON latido, β-HCG > 5.000 o roto","La fertilidad queda a cargo de la otra trompa","Salpingotomía (abrir y vaciar): en desuso, porque el ectópico repite en esa trompa"])
c2(D,T+RS+" repe","¿Dónde se implanta el ectópico con más frecuencia y qué localización se rompe antes?","TROMPA (97 %), porción AMPULAR.",
 ["Ístmica (12 %): es estrecha, se rompe ANTES y da shock","Cervical 1 %, ovárica 1-2 %, abdominal < 1 %","HETEROTÓPICA: uno dentro y otro fuera a la vez","Hasta el 50 % no da síntomas"],img=["GC_T5_fig3_localizaciones_ectopico.png"])
c2(D,T+RS,"¿Qué 4 factores de riesgo ELEVADO tiene el embarazo ectópico?","CIRUGÍA TUBÁRICA, ECTÓPICO PREVIO, ENFERMEDAD TUBÁRICA y DIETILESTILBESTROL.",
 ["Todos dañan la trompa: el embrión llega tarde y se implanta por el camino (día 5-7)","Moderado: EIP, esterilidad o reproducción asistida, DIU","Bajo: tabaco, duchas vaginales, abortos previos, primer coito antes de los 18","Más frecuente en multíparas"],trampa="El DIU es de riesgo MODERADO, no elevado.")
c2(D,T+RS,"Ectópico: ¿cuándo basta con VIGILAR?","Paciente ASINTOMÁTICA y ESTABLE, con β-HCG < 1.000 que va BAJANDO.",
 ["Se siguen la β-HCG y la ecografía","La trompa puede resolverlo sola: «aborto tubárico» (dato de la profesora)","Escalera: estable y β-HCG baja → vigilar; intermedio → metotrexato; roto, con latido o > 5.000 → cirugía"])
# ===== T10 B1
P10=G+"(Top 05) T10 Estados hipertensivos del embarazo::"
D=P10+"B1 Preeclampsia, cribado y gravedad";T="GC_T10 B1 deuda"
c2(D,T+" fallo repe","PREECLAMPSIA: ¿es obligatoria la proteinuria? ¿Cómo se define y qué otros criterios valen? (MIR 2011 #164)","NO es obligatoria. HTA nueva tras la semana 20 + UNO: proteinuria, fallo de un ÓRGANO o CIR.",
 ["Proteinuria: ≥ 300 mg en 24 h, o cociente proteínas/creatinina > 0,3","Tu fallo: la tira de 1+ o > 30 mg/dl NO bastan; hay que CONFIRMARLAS con una de las dos anteriores","Órgano: cefalea, fotopsias, epigastralgia, creatinina alta u oliguria, transaminasas altas, plaquetas bajas, hemólisis","HTA en el embarazo: ≥ 140/90 mmHg"],
 det="Gestante > 20 semanas + HTA nueva + ve LUCES o le duele el epigastrio → PREECLAMPSIA.")
c2(D,T+" fallo repe","Síndrome HELLP: ¿cuáles son sus 3 criterios con cifras y su complicación típica? (MIR 2016 #163)","HEMÓLISIS + TRANSAMINASAS > 2 VECES + PLAQUETAS < 100.000. Complicación: CID.",
 ["Hemólisis: ESQUISTOCITOS en el frotis, LDH > 600, bilirrubina alta, haptoglobina baja","Te faltaron el «× 2», los esquistocitos y la CID","Es una forma GRAVE de preeclampsia"],mnemo="Las siglas: Hemolysis, Elevated Liver enzymes, Low Platelets.")
c2(D,T+" fallo repe","CRIBADO de preeclampsia del 1.er trimestre: ¿qué incluye y cuál es su marcador ECOGRÁFICO más importante? (MIR 2022 #69 y MIR 2026 #55)","El ÍNDICE DE PULSATILIDAD de las ARTERIAS UTERINAS.",
 ["Incluye: factores maternos + tensión arterial media + arterias uterinas + PlGF","Te faltó justo el ecográfico. Añadirlo AUMENTA la detección","Se hace entre las semanas 11 y 13+6, con el de cromosomopatías"],trampa="El sFlt-1 NO entra en este cribado (y es malo cuando está ALTO).")
c2(D,T+" fallo repe","AAS para prevenir la preeclampsia: ¿a quién, qué dosis y de qué semana a qué semana? (MIR 2026 #55)","Riesgo ALTO (> 1/100): 150 MG por la NOCHE, de la semana 12 a la 36.",
 ["A quién (te faltó): riesgo alto en el cribado, o 1 factor ELEVADO, o 2 MODERADOS (tabla)","Lupus: riesgo elevado, basta él solo (lo dudaste)","Primigesta de 38 años: solo 1 moderado (la edad cuenta desde los 40) → no","Baja el tromboxano A2: mejora el riego de la placenta. Reduce un 84 % la preeclampsia antes de la semana 34"],img=["GC_T10_tabla1_FR_preeclampsia_AAS.png"],
 trampa="«Desde la semana 16» es falso: empieza en la 12.")
case(D,T+" caso fallo","Caso (propia) · Gestante de 32 semanas, antes con tensión normal, con PA 150/95 mmHg, SIN proteinuria y con plaquetas de 85.000 (normal 150.000-400.000). ¿Diagnóstico?",
 ["A) HTA gestacional","B) Preeclampsia con criterios de gravedad","C) Preeclampsia sin criterios de gravedad","D) HTA crónica"],"B) PREECLAMPSIA CON CRITERIOS DE GRAVEDAD.",
 ["Las plaquetas < 100.000 cuentan DOS VECES: hacen que sea preeclampsia y que sea GRAVE","A) dudaste con ella: exige HTA SOLA, sin nada más","C) dudaste con ella: con plaquetas < 100.000 ya es grave","D) se descarta: antes tenía la tensión normal"],
 pista="Sin proteinuria, busca un órgano que falle: plaquetas, hígado, riñón, cerebro.")
case(D,T+" caso fallo","Caso (propia) · Gestante con HTA CRÓNICA conocida que en la semana 30 pasa de un cociente proteínas/creatinina normal a 0,5 (normal < 0,3). ¿Diagnóstico?",
 ["A) HTA crónica mal controlada","B) HTA gestacional","C) Preeclampsia sobreañadida a HTA crónica","D) Síndrome HELLP"],"C) PREECLAMPSIA SOBREAÑADIDA.",
 ["Ya era hipertensa + aparece PROTEINURIA nueva","B) fue tu respuesta: «gestacional» exige que antes tuviera la tensión NORMAL","A) se descarta: hay proteinuria nueva","D) se descarta: no hay hemólisis ni plaquetas bajas","También cuenta si la HTA empeora DE GOLPE o falla un órgano. Caso de clase: 142/85 en la semana 19 → 184/89 con proteinuria en la 24"],
 pista="HTA antes de la semana 20 = ya la traía (crónica).")
c2(D,T+" repe","Preeclampsia: ¿cuáles son los criterios de GRAVEDAD con sus cifras? (basta uno)","PA > 160/110, PLAQUETAS < 100.000, TRANSAMINASAS × 2, LDH > 600, CREATININA > 1, ORINA < 500 ml/24 h.",
 ["Síntomas: cefalea intensa, fotopsias, epigastralgia","Edema pulmonar","Para qué sirven (profesora): 1) adelantan el final a la semana 34; 2) obligan a dar SULFATO DE MAGNESIO"])
c2(D,T+RS+" repe","HTA en el embarazo: ¿qué separa la CRÓNICA, la GESTACIONAL y la PREECLAMPSIA?","La SEMANA 20 y si hay ALGO MÁS que hipertensión.",
 ["Crónica: antes del embarazo o antes de la semana 20 (MIR 2016 #166)","Gestacional: después de la 20, HTA SOLA; el 25 % pasa a preeclampsia","Preeclampsia: después de la 20 + proteinuria, órgano o CIR","Eclampsia: preeclampsia + CONVULSIONES","En el embarazo normal la tensión BAJA (progesterona): si está alta antes de la 20, ya la traía"],
 pista="«Preeclampsia» ANTES de la semana 20 → piensa en MOLA.")
c2(D,T+RS,"Cociente sFlt-1/PlGF: ¿para qué sirve y qué significan < 38, 38-85 y > 85?","< 38 DESCARTA la preeclampsia (valor predictivo negativo del 99 %).",
 ["PlGF = Protege (forma vasos). sFlt-1 = Fastidia (lo bloquea)","Datos extra de la profesora («lo van a preguntar»): < 38 → tranquila 4 semanas; 38-85 → control en 1 semana; > 85 → riesgo alto; > 655 → valorar terminar ya","Es PRONÓSTICO: no lo mezcles con el diagnóstico ni con los criterios de gravedad"],img=["GC_T10_recuerda_regla.png"])
c2(D,T+RS+" repe","Preeclampsia: ¿por qué duele el EPIGASTRIO y por qué hay edemas, cefalea y hemólisis?","EPIGASTRALGIA: se distiende la CÁPSULA del hígado.",
 ["Origen: la placenta se implanta mal → vasos cerrados y microcoágulos por todo el cuerpo","Riñón: pierde proteínas → EDEMAS","Cerebro: microinfartos → cefalea, fotopsias, convulsión","Vasos: los hematíes se rompen (HEMÓLISIS) y se gastan las plaquetas → HELLP"],img=["GC_T10_fig1_fisiopatologia_preeclampsia.png"])
# ===== T10 B2
D=P10+"B2 Tratamiento, eclampsia y HELLP";T="GC_T10 B2 deuda"
case(D,T+" caso fallo repe","Caso (MIR 2025 #61, reescrita) · PUÉRPERA de 4 días con cefalea de 12 horas y edemas. PA 165/100 mmHg en dos tomas, AST 172 y ALT 154 UI/l (normal < 35), plaquetas 254.000 (normales) y creatinina 0,9 mg/dl. ¿Qué es primera línea INMEDIATA?",
 ["A) Sulfato de magnesio intravenoso","B) Labetalol oral","C) Corticoides a dosis altas","D) Diuréticos intravenosos"],"A) SULFATO DE MAGNESIO: preeclampsia grave.",
 ["Paso 1: PAS > 160 + cefalea + transaminasas × 2 → criterios de GRAVEDAD","Paso 2: ser puérpera no la protege: el 25 % de las eclampsias son DESPUÉS del parto","Paso 3: lo primero es evitar la convulsión","B) fue tu respuesta: el antihipertensivo va DESPUÉS; en el posparto se prefiere el ENALAPRIL","C) se descarta: los corticoides maduran el pulmón del feto, y ya nació","D) se descarta: no forman parte del tratamiento"],
 pista="Preeclampsia grave + «lo más urgente» → MAGNESIO.")
case(D,T+" caso fallo repe","Caso (MIR 2022 #74, reescrita) · Primigesta de 34 SEMANAS con PA 165/95 mmHg y cefalea. Plaquetas 98.000, AST 356 UI/l (0-31), LDH 878 UI/l (125-243) y ESQUISTOCITOS. Recibió la 2.ª dosis de corticoides hace 24 h. Feto en el percentil 1, con flujo telediastólico ausente. ¿Qué haces?",
 ["A) Expectante con antihipertensivos y magnesio hasta que mejoren las plaquetas","B) Expectante con antihipertensivo en casa y control cada 48 h","C) Terminar la gestación cuando complete la maduración pulmonar","D) Terminar la gestación de forma inmediata"],"D) TERMINAR YA: HELLP con 34 semanas.",
 ["Paso 1: esquistocitos + LDH alta + transaminasas + plaquetas < 100.000 = HELLP","Paso 2: HELLP = preeclampsia grave → desde la semana 34 se termina","C) fue tu respuesta: la maduración YA está hecha (2 dosis, la última hace 24 h)","A) y B) se descartan: esperar empeora a la madre, y el feto también sufre (CIR con flujo ausente)"],
 pista="HELLP + ≥ 34 semanas → no se espera.")
case(D,T+" caso fallo repe","Caso (MIR 2019 #168, reescrita) · Primigesta de 34+1 semanas. Feto en el percentil 5 con DOPPLER ALTERADO. PA 135/91 mmHg, náuseas y vómitos. ALT 109 y AST 110 UI/l (normal < 35), plaquetas 77.000, ESQUISTOCITOS y cociente sFlt-1/PlGF 577 (< 38 descarta). ¿Qué es correcto?",
 ["A) Feto pequeño con preeclampsia no grave: prolongar hasta la semana 37","B) Feto pequeño con HELLP: prolongar hasta la semana 35","C) CIR con HTA gestacional: prolongar hasta la semana 36","D) CIR con HELLP: terminar mediante inducción del parto"],"D) CIR + HELLP → INDUCIR el parto.",
 ["Percentil bajo + DOPPLER ALTERADO = CIR, no un simple feto pequeño → fuera A) y B)","Plaquetas < 100.000 + transaminasas + esquistocitos = HELLP → fuera C)","A) dudaste con ella: con HELLP nunca es «no grave»","Vía vaginal, porque nada la contraindica"],
 pista="La PA casi normal (135/91) es la trampa: manda la analítica.")
c2(D,T+" fallo repe","ECLAMPSIA: la gestante convulsiona. ¿Qué haces PRIMERO, después y si no cede?","1) ESTABILIZAR a la madre. 2) SULFATO DE MAGNESIO. 3) Si no cede, DIAZEPAM.",
 ["Estabilizar: decúbito lateral IZQUIERDO, vía aérea libre, oxígeno, evitar golpes","El magnesio va a dosis más altas que en la prevención","Luego: terminar la gestación en 24-48 h (cesárea si el cuello no está favorable)","Tu fallo: el gluconato cálcico es el ANTÍDOTO del magnesio, no trata la convulsión","Cuándo aparece: 50 % antes del parto, 25 % durante y 25 % DESPUÉS"],mnemo="De Claude: «ABC → Magnesio → Diazepam» (ABC = vía aérea, respiración y circulación).")
c2(D,T+" fallo repe","SULFATO DE MAGNESIO: ¿cuánto tiempo se da, cómo se ve su TOXICIDAD y cuál es el antídoto?","Toxicidad: pierde los REFLEJOS → orina poco → deja de RESPIRAR. Antídoto: GLUCONATO CÁLCICO.",
 ["Tiempo: hasta el parto (máximo 48 h) y 24 h después","Se elimina por el riñón: si orina poco, se acumula","Se vigilan 3 cosas: reflejos, diuresis y frecuencia respiratoria"],mnemo="De Claude, las 3 R: Reflejos → Riñón → Respiración.")
c2(D,T+" fallo repe","Preeclampsia CON y SIN criterios de gravedad: ¿dónde se trata y en qué SEMANA se termina la gestación?","SIN gravedad: en casa, semana 37. CON gravedad: INGRESO, semana 34 (o antes si se complica).",
 ["Con gravedad se añade: SULFATO DE MAGNESIO, corticoides si < 35 semanas, control de diuresis y HBPM","Te faltaron la semana 34, el magnesio y los corticoides","Las dos: antihipertensivo, dieta NORMOSÓDICA (no se quita la sal) y mejor parto vaginal","El único tratamiento DEFINITIVO es terminar la gestación: la causa es la placenta"])
c2(D,T+" fallo","Preeclampsia: ¿cuándo se dan antihipertensivos, para qué y cuál es el OBJETIVO de tensión?","Si la PAD > 100. Objetivo: 140-145 / 90-95 mmHg.",
 ["Te faltó el objetivo. No se baja más: la placenta necesita presión para recibir sangre","No cambian la enfermedad: solo evitan los PICOS (ictus, desprendimiento de placenta)"])
c2(D,T+RS+" repe","Embarazo e hipertensión: ¿qué 4 fármacos se PUEDEN dar y qué 3 están PROHIBIDOS?","SÍ: LABETALOL (elección), HIDRALACINA, ALFAMETILDOPA, NIFEDIPINO. NO: IECA, DIURÉTICOS, ATENOLOL.",
 ["Labetalol: bloquea alfa y beta. Hidralacina: abre las arteriolas. Alfametildopa: frena el simpático desde el cerebro. Nifedipino: calcioantagonista","IECA y ARA-II: teratógenos, poco líquido amniótico y CIR","Diuréticos: menos sangre a la placenta. Atenolol: CIR","Embarazada que toma enalapril → cambiar a LABETALOL","En el POSPARTO el enalapril sí se puede","Dato de la profesora: si el labetalol no basta, se añade hidralacina; la alfametildopa es lenta y el nifedipino baja la tensión demasiado rápido"],
 mnemo="De Claude: «LA HIja ALFA de NIFE» sí · «IDA» no (IECA, Diuréticos, Atenolol).")
c2(D,T+RS,"SULFATO DE MAGNESIO en obstetricia: ¿en qué 3 situaciones se usa y a quién protege? (dato de la profesora)","PREECLAMPSIA GRAVE y ECLAMPSIA: a la MADRE. PARTO PRETÉRMINO inminente < 32 semanas: al FETO.",
 ["Madre: evita o trata la convulsión, a cualquier semana","Feto: baja el riesgo de parálisis cerebral"])
save(RAIZ+'/deudas/cards_GC_T5_T10.json')
import collections
C=collections.defaultdict(lambda:[0,0])
for f,b,t,d in cards: C[d.split('::')[-2][:12]+d.split('::')[-1][:4]][('reserva' in t)]+=1
print(len(cards),dict(C))
for f,b,t,d in cards:
    for i in re.findall('src="([^"]+)"',f+b): assert os.path.exists(RAIZ+'/media/'+i),i
