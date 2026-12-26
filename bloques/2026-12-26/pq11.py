# -*- coding: utf-8 -*-
import sys,re,os; RAIZ='/home/claude/mir-estudio'; sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"BZD":"benzodiacepinas","EEG":"electroencefalograma","TCE":"traumatismo craneoencefálico","SPCD":"síntomas psicológicos y conductuales de la demencia","ISRS":"inhibidores de la recaptación de serotonina"})
D="MIR::Psiquiatria::(Top 04) T11 Trastornos mentales orgánicos::B01 Delirium y pseudodemencia";T="PQ_T11 B1";RS=" reserva suspender_claude"
# --- ACTIVAS (7)
case(D,T+" caso fallo","Caso (MIR 2017 #186, reescrita) · Hombre de 73 años que en las últimas 6 SEMANAS se ha vuelto apático y aislado, ha perdido 5 kg, se despierta a las 4 de la madrugada, piensa y habla despacio y se bloquea con tareas sencillas. Le preocupan molestias digestivas. Todo entra en el diagnóstico diferencial EXCEPTO:",
 ["A) Depresión causada por fármacos que tome","B) Depresión secundaria a una enfermedad orgánica","C) Pseudodemencia depresiva","D) Delirium"],"D) DELIRIUM es el que NO entra.",
 ["Paso 1: apatía + despertar precoz + pérdida de peso + lentitud = DEPRESIÓN","Paso 2: dura 6 SEMANAS y la conciencia no fluctúa → no es delirium (horas o días)","Paso 3: piden la que NO encaja","C) fue tu respuesta: es el diagnóstico más probable, y por eso SÍ entra","A) sí entra: hay que revisar su medicación","B) sí entra: perdió peso y tiene molestias digestivas"],
 pista="EXCEPTO / NO → pon V o F a cada opción y marca la que queda SOLA.")
case(D,T+" caso fallo","Caso (MIR 2022 #58, reescrita) · ¿Cuál de estos NO se considera factor de riesgo de delirium tras una cirugía en el anciano?",
 ["A) Caídas previas","B) Deterioro cognitivo o demencia","C) Vivir en una residencia","D) Mala visión o audición"],"A) Las CAÍDAS PREVIAS.",
 ["El delirium aparece en un cerebro con poca RESERVA o mal conectado con el entorno. Una caída habla de músculo y equilibrio","C) fue tu respuesta, y SÍ es riesgo: vivir en residencia indica DEPENDENCIA","B) sí es riesgo: es el terreno más importante","D) sí es riesgo: se orienta peor"],
 pista="Caídas = fragilidad, no delirium.")
case(D,T+" caso fallo","Caso (MIR 2023 #153, reescrita) · ¿Qué mecanismo NO se ha propuesto en el origen del delirium del anciano?",
 ["A) La neuroinflamación","B) El estrés oxidativo de la neurona","C) Un exceso de actividad colinérgica","D) Un exceso de dopamina"],"C) El exceso colinérgico: en el delirium FALTA acetilcolina.",
 ["Bajan: ACETILCOLINA (la más importante) y serotonina","Suben: DOPAMINA y glutamato (tóxico)","A) fue tu respuesta, y sí se ha propuesto: por eso una infección de orina confunde a un anciano","B) sí: falla el metabolismo de la neurona","D) sí: por eso ayuda el haloperidol, que bloquea la dopamina"],
 pista="Delirium: acetilcolina ↓, dopamina ↑.")
c2(D,T+" no_sabia repe","Delirium AGITADO en un anciano: ¿qué fármaco das, cuál evitas y cuál es la única excepción? (MIR 2018 #183)","HALOPERIDOL a dosis BAJAS. Se evitan las BENZODIACEPINAS, salvo en la ABSTINENCIA ALCOHÓLICA.",
 ["Primero, buscar y tratar la CAUSA y retirar los fármacos sospechosos","El haloperidol es un antipsicótico: bloquea la dopamina, que está alta en el delirium","Las BZD empeoran la confusión y deprimen la respiración","Excepción: delirium tremens (falta de alcohol) → BZD, porque sustituyen el «freno» GABA que daba el alcohol"],
 pista="Opción «benzodiacepina para que duerma» en un anciano confuso → falsa.")
c2(D,T+" no_sabia","Delirium: ¿qué 5 grupos de fármacos ANTICOLINÉRGICOS lo provocan y por qué?","BIPERIDENO, OXIBUTININA, TRICÍCLICOS, ANTIHISTAMÍNICOS clásicos y ANTIPSICÓTICOS. Quitan ACETILCOLINA, que ya está baja.",
 ["Biperideno: para el párkinson","Oxibutinina: para la incontinencia urinaria","Tricíclicos: antidepresivos antiguos (amitriptilina)","Antihistamínicos clásicos: los de primera generación, los que dan sueño","Antipsicóticos: también la sulpirida, que se receta para el mareo","Ojo: casi cualquier fármaco puede causarlo (corticoides, opioides, BZD)"],
 mnemo="De Claude, «BOTAA»: Biperideno, Oxibutinina, Tricíclicos, Antihistamínicos, Antipsicóticos. Al abuelo le dan la BOTAA y sale de la realidad.")
c2(D,T+" duda repe","Delirium: ¿qué factores son PREDISPONENTES (el terreno) y cuáles PRECIPITANTES (la chispa)? (MIR 2018 #183)","PREDISPONENTES: lo que YA TENÍA (edad, demencia, depresión…). PRECIPITANTES: lo que ACABA DE PASAR (infección, deshidratación, fármacos…).",
 ["Predisponentes: edad, deterioro cognitivo, depresión, mala vista u oído, dependencia (residencia), drogas","Precipitantes: infección, DESHIDRATACIÓN y electrolitos, fármacos, cirugía, dolor, retención de orina o heces, cambio de entorno","En casi la mitad (44 %) hay 2-3 causas a la vez"],
 trampa="La demencia y la depresión previas son PREDISPONENTES. La deshidratación es PRECIPITANTE.")
c2(D,T+" repe","Anciano confuso: ¿qué dato separa el DELIRIUM de la DEMENCIA? (se repitió: MIR 2019 #189 y MIR 2020 #85)","La FLUCTUACIÓN del nivel de alerta: conciencia y atención caídas, que van y vienen.",
 ["Inicio: delirium BRUSCO (horas o días); demencia LENTO (meses o años)","Conciencia: delirium DESCENDIDA; demencia NORMAL","Atención: delirium MUY alterada; demencia poco alterada","Alucinaciones: frecuentes (visuales) en el delirium; raras en la demencia","Memoria y pensamiento: alterados en LOS DOS, no los separan"],img=["PQ_T11_tabla2_delirium_demencia.png"],
 det="Anciano + infección + de golpe + ve bichos + peor de noche → DELIRIUM.")
# --- RESERVA
c2(D,T+RS+" repe","¿Qué es el DELIRIUM, qué 3 funciones se afectan y qué muestra el electroencefalograma?","Fallo del cerebro de causa ORGÁNICA, de inicio AGUDO y curso FLUCTUANTE. Se afectan Conciencia, Atención y Orientación.",
 ["EEG: enlentecimiento GENERALIZADO. El diagnóstico es CLÍNICO; las pruebas buscan la causa","Hiperactivo (agitado): el más FRECUENTE. Hipoactivo (adormilado): el que se escapa","Sueño invertido, alucinaciones visuales, sobresalto con estímulos bruscos","Se cura al curar la causa, en menos de 1 semana; a veces deja síntomas residuales","10-30 % de los ingresados; mortalidad al año de hasta el 50 %","DELIRIUM no es DELIRIO: el delirio es una idea falsa irrebatible (psicosis)"],img=["PQ_T11_regla_CAO.png"],mnemo="Del manual: «El delirium es un CAOs».")
case(D,T+RS+" caso duda repe","Caso (MIR 2024 #193, reescrita) · Mujer de 82 años con incontinencia urinaria. Hoy está adormilada, desorientada, con la boca seca y le cuesta andar, sin focalidad neurológica. Hace 2 DÍAS le recetaron sulpirida por mareo. ¿Cuál es la causa MENOS probable?",
 ["A) Delirium por infección de orina","B) Deshidratación con alteración de los electrolitos","C) Demencia en fase inicial","D) Efecto secundario de un fármaco"],"C) DEMENCIA: nunca empieza en 2 días.",
 ["A) es posible: la incontinencia favorece la infección de orina","B) es posible: boca seca","D) es posible: la sulpirida es un ANTIPSICÓTICO y en el anciano adormece y confunde","Así lo preguntó también el MIR 2020 #144: 92 años, pielonefritis de 24 horas y alucinaciones visuales → delirium"],
 pista="Alucinaciones VISUALES → causa orgánica. VOCES → esquizofrenia.")
case(D,T+RS+" caso duda","Caso (MIR 2018 #183, reescrita) · Sobre el delirium del anciano hospitalizado, ¿qué afirmación es VERDADERA?",
 ["A) La demencia y la depresión previas son factores precipitantes","B) Empezar un tratamiento con corticoides puede causarlo","C) Las benzodiacepinas son de elección para corregir el sueño","D) Movilizar pronto al paciente no ayuda a prevenirlo"],"B) Los CORTICOIDES pueden causarlo, como casi cualquier fármaco.",
 ["A) falsa: son PREDISPONENTES","C) falsa: lo empeoran","D) falsa: movilizar pronto SÍ previene","Otras medidas que previenen: reloj y calendario, luz de día y oscuridad de noche, familia, gafas y audífonos, frases sencillas","Sujeción mecánica: se evita porque da miedo; solo en agitación grave con riesgo"])
c2(D,T+RS,"Delirium: ¿cuáles son las causas más frecuentes según la EDAD? (MIR 2018 #183)","ANCIANOS: enfermedad cerebrovascular y FÁRMACOS a dosis normales.",
 ["Infancia: infecciones, intoxicaciones, traumas, epilepsia","Adolescencia: drogas, TCE, posquirúrgico","Adultos: intoxicación y abstinencia, procesos médicos y quirúrgicos"],img=["PQ_T11_tabla1_causas_edad.png"])
c2(D,T+RS+" duda","Anciano con fallos de memoria: ¿cómo distingues la PSEUDODEMENCIA depresiva de la DEMENCIA y cómo se trata? (MIR 2015 #155)","PSEUDODEMENCIA: empieza en SEMANAS, SE QUEJA, exagera y dice «NO LO SÉ». Se trata con ANTIDEPRESIVO.",
 ["Demencia: empieza en meses o años, NO se queja, OCULTA y da respuestas EQUIVOCADAS","Esfuerzo: escaso en la pseudodemencia, intenso en la demencia","Atención: conservada en la pseudodemencia, alterada en la demencia","Memoria: pseudodemencia, falla la reciente y la remota; demencia, la reciente","De noche empeora la demencia","Privación de sueño: la depresión MEJORA; la demencia EMPEORA","Hay demencias que empiezan con depresión: mejoran algo, pero siguen avanzando"],img=["PQ_T11_tabla3_pseudodemencia.png"],
 mnemo="De Claude: Ígor, el burro de Winnie the Pooh, triste y siempre «no lo sé, no puedo».")
c2(D,T+RS,"Alzheimer con AGITACIÓN y psicosis que no mejora con medidas del entorno: ¿qué fármaco tiene indicación aprobada? (MIR 2020 #84)","RISPERIDONA, a dosis BAJAS.",
 ["Primero, siempre: medidas conductuales y del entorno","Otros antipsicóticos atípicos usados, sin esa indicación: quetiapina y aripiprazol","Fenómeno del OCASO: los síntomas de conducta empeoran por la tarde y la noche","Los SPCD aparecen en el 60-90 %, incluso con deterioro leve: apatía, ansiedad, delirios, falsos reconocimientos","No sirven aquí: escitalopram y trazodona (antidepresivos); lorazepam (BZD) confunde y favorece caídas"])
c2(D,T+RS+" repe","De un vistazo: ¿qué 5 preguntas separan DELIRIUM, DEMENCIA y PSEUDODEMENCIA?","¿Cómo empezó? ¿Está despierto y atento? ¿Alucina? ¿Qué dice de sus fallos? ¿Cómo se trata?",
 ["Delirium: de golpe, fluctúa, alucinaciones visuales → tratar la causa y haloperidol si agita","Demencia: lento, despierto, OCULTA los fallos → risperidona si hay agitación grave","Pseudodemencia: semanas, despierto, EXAGERA los fallos → antidepresivo"],img=["PQ_T11_esquema_tres_cuadros.png"])
save(RAIZ+'/bloques/2026-12-26/cards_PQ_T11.json')
print(len(cards),'activas',len([c for c in cards if 'reserva' not in c[2]]))
for f,b,t,d in cards:
    for i in re.findall('src="([^"]+)"',f+b): assert os.path.exists(RAIZ+'/media/'+i),i
