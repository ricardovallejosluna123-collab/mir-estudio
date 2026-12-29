# -*- coding: utf-8 -*-
import sys,re,os; RAIZ='/home/claude/mir-estudio'; sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"DSM-5":"manual que clasifica las enfermedades psiquiátricas, 5.ª edición","NADH":"transportador de electrones «cargado»","NAD+":"transportador de electrones «vacío»","ADH":"alcohol deshidrogenasa","ALDH":"acetaldehído deshidrogenasa","GGT":"gamma-glutamil transferasa, enzima del hígado","VCM":"volumen corpuscular medio (tamaño del glóbulo rojo)","UBE":"unidad de bebida estándar","LSD":"dietilamida del ácido lisérgico, un alucinógeno"})
D="MIR::Psiquiatria::(Top 06) T10 Sustancias y adicciones::B01 Conceptos y alcohol I";T="PQ_T10 B1";RS=" reserva suspender_claude"
case(D,T+" caso fallo repe","Caso (MIR 2026 #60, reescrita) · Sobre las adicciones, señala la afirmación INCORRECTA:",
 ["A) El cannabis de alta potencia se asocia, según la dosis, con desarrollar después una esquizofrenia","B) El tratamiento farmacológico principal de la abstinencia alcohólica son las benzodiacepinas","C) La entrevista motivacional ayuda a pasar de una etapa del cambio a la siguiente","D) Los pacientes con trastorno por consumo de alcohol tienen pocos trastornos psiquiátricos asociados"],"D) Es FALSA: tienen MUCHOS trastornos psiquiátricos asociados.",
 ["Piden la INCORRECTA: hay que buscar la FALSA","A) Verdadera: a más dosis, más riesgo","B) fue tu respuesta, pero es VERDADERA: la benzodiacepina sustituye al alcohol, porque los dos aumentan el GABA (el freno del cerebro)","C) Verdadera: es la técnica más eficaz para avanzar de etapa","Comorbilidad del alcohol: trastornos afectivos, de ansiedad y de personalidad"],
 pista="INCORRECTA / NO → escribe V o F al lado de cada opción y marca la que queda SOLA.")
case(D,T+" caso fallo","Caso · Mujer de 24 años que casi nunca bebe. En una boda toma UNA copa de vino y poco después rompe objetos y agrede a un camarero. Al día siguiente no recuerda nada. Alcoholemia: 0,2 g/l (límite legal para conducir 0,5). ¿Diagnóstico más probable?",
 ["A) Intoxicación alcohólica grave","B) Amnesia lacunar o black out en una intoxicación habitual","C) Abstinencia alcohólica","D) Intoxicación idiosincrásica"],"D) Intoxicación IDIOSINCRÁSICA: poquísimo alcohol + conducta muy alterada + amnesia.",
 ["Paso 1: mira la DOSIS. 0,2 g/l es casi nada","Paso 2: mira la CONDUCTA. Hay violencia desproporcionada","Paso 3: mira QUIÉN es. Casi abstemia","B) fue tu respuesta: el black out (o palimpsesto) también da amnesia, pero tras una BORRACHERA de verdad y sin esa conducta; típico de adolescentes y alcohólicos crónicos (MIR)","A) se descarta: la grave es > 3-4 g/l","C) se descarta: no bebe a diario","Es rara si no hay una lesión cerebral previa"],
 pista="La amnesia la tienen las DOS. Decide la CANTIDAD de alcohol.")
c2(D,T+" duda repe","¿Por qué el alcohol provoca HIPOGLUCEMIA en quien bebe sin comer? Explica el proceso. (MIR 2022 #27)","Al metabolizarlo sube NADH/NAD+, y eso FRENA la gluconeogénesis (fabricar glucosa nueva).",
 ["1.º: etanol → acetaldehído → acetato. Cada paso carga un NAD+, que pasa a NADH","2.º: sobra NADH. El hígado lo descarga convirtiendo piruvato en LACTATO y oxalacetato en MALATO","3.º: piruvato y oxalacetato eran la materia prima de la glucosa: ya no se puede fabricar","4.º: si no ha comido, tampoco queda glucógeno → HIPOGLUCEMIA (glucosa normal 70-100 mg/dl)","De paso: el lactato compite con el ÚRICO en el riñón → sube el úrico; y se fabrica grasa → hígado graso"],img=["PQ_T10_flujo_alcohol_hipoglucemia.png"],
 trampa="El MIR lo da al revés: «el úrico compite con el lactato y sube el lactato» → falso. Y el acetato se usa FUERA del hígado.")
c2(D,T+" repe","ETAPAS DEL CAMBIO de Prochaska y DiClemente: ¿cuáles son las 6, en orden, y cuál se inventa el MIR? (MIR 2020 #148)","1) PRECONTEMPLACIÓN 2) CONTEMPLACIÓN 3) PREPARACIÓN 4) ACCIÓN 5) MANTENIMIENTO 6) RECAÍDA. La «POSTcontemplación» NO existe.",
 ["Precontemplación: ni quiere cambiar ni ve problema","Contemplación: «lo dejaré algún día»","Preparación: ya puso fecha","Acción: lo ha dejado","Mantenimiento: de 6 meses a 2 años","Se avanza con la ENTREVISTA MOTIVACIONAL"],img=["PQ_T10_fig2_etapas_cambio.png"],
 mnemo="De Claude: «Para Cambiar Primero Actúa y Mantén… o Recae».")
c2(D,T,"Intoxicación por drogas: ¿qué PUPILAS da cada grupo? ¿Qué sospechas con somnolencia, respiración de 7 por minuto (normal 12-20) y pupilas puntiformes?","MIOSIS: solo OPIÁCEOS (es el caso). MIDRIASIS: estimulantes, fenciclidina y alucinógenos. MEDIAS: alcohol, cannabis e inhalantes.",
 ["Estimulantes: cocaína, anfetaminas y éxtasis","Fenciclidina («polvo de ángel»): anestésico que desconecta de la realidad y excita"],img=["PQ_T10_tabla1_sustancias.png"],
 det="Somnoliento + respira poco + pupila de alfiler → OPIÁCEOS.")
c2(D,T+" duda","Adicciones: define TOLERANCIA, ABSTINENCIA y DEPENDENCIA. ¿Qué 2 sustancias NO dan abstinencia?","TOLERANCIA: más dosis para el mismo efecto. ABSTINENCIA: cuadro al retirarla. DEPENDENCIA: consumo SIN CONTROL y con CRAVING pese al daño. No la dan: FENCICLIDINA y ALUCINÓGENOS.",
 ["Craving: deseo intenso y persistente de consumir","En la dependencia, la droga pasa por delante de todo lo demás. Te faltaron el CRAVING y la PÉRDIDA DE CONTROL","Abstinencias más fuertes: alcohol, ansiolíticos y opiáceos","Abuso o consumo perjudicial: ya hace daño físico o social"])
c2(D,T,"INTOXICACIÓN alcohólica: ¿qué aparece con 0,3-0,5 g/l, con más de 0,5 y con más de 3-4 g/l?","0,3-0,5: desinhibición. > 0,5: marcha inestable y disartria. > 3-4: COMA y MUERTE (MIR).",
 ["0,3-0,5 g/l: menos atención y reflejos","> 0,5 g/l (límite legal para conducir): vómitos, sudor, hipotensión, nistagmo","> 3-4 g/l: depresión respiratoria","Dos fases: primero euforia; después sedación, HIPOTERMIA e HIPOGLUCEMIA (MIR)","Orina mucho: el alcohol frena la hormona antidiurética"],img=["PQ_T10_tabla2_alcoholemia.png"])
# RESERVA
c2(D,T+RS,"Adicciones: ¿en qué se diferencian DESINTOXICACIÓN y DESHABITUACIÓN? ¿Qué es la REMISIÓN temprana y la PATOLOGÍA DUAL?","DESINTOXICACIÓN: 1-2 semanas, superar la abstinencia. DESHABITUACIÓN: larga, prevenir recaídas con medidas PSICOSOCIALES.",
 ["Tras desintoxicar, el deseo SIGUE","Remisión temprana: < 12 meses. Sostenida: > 12 meses","Remisión total: ningún criterio. Parcial: alguno","Patología dual: trastorno psiquiátrico + trastorno por sustancias a la vez"])
c2(D,T+RS,"Trastorno por uso de ALCOHOL en el DSM-5: ¿cómo se gradúa y qué 3 cambios trajo?","LEVE 2-3 criterios, MODERADO 4-5, GRAVE ≥ 6.",
 ["Une abuso y dependencia en UN solo trastorno","QUITA los problemas legales","AÑADE el craving (deseo de consumir)","Clasificación antigua: primario (sin enfermedad psiquiátrica previa) o secundario (bebe para «automedicarse», p. ej. la ansiedad)"])
c2(D,T+RS,"ALCOHOL: ¿cuál es el consumo de RIESGO en hombres y mujeres, por qué es distinto y qué causas predisponen? (MIR)","20 g/día en HOMBRES y 10 g/día en MUJERES: ellas tienen menos alcohol deshidrogenasa.",
 ["1 UBE = 10 g de alcohol","Genética (MIR): 4 veces más en familiares de primer grado; los hijos de alcohólicos AGUANTAN más y por eso beben más","Personalidad: dependiente, evitativa y ANTISOCIAL","Social: droga aceptada"])
c2(D,T+RS,"Metabolismo del ALCOHOL: ¿qué 2 enzimas actúan, cuál bloquea el DISULFIRAM y qué marcadores delatan al bebedor crónico?","ADH: etanol → acetaldehído. ALDH: acetaldehído → acetato. El DISULFIRAM bloquea la ALDH. Marcadores: GGT y VCM altos.",
 ["Con disulfiram, si bebe se acumula ACETALDEHÍDO y se encuentra fatal: así aprende a no beber","VCM normal: 80-100 fl","La bilirrubina alta sola NO es marcador","El alcohol es depresor: potencia benzodiacepinas, barbitúricos y antipsicóticos"],
 trampa="«ADH» también se usa para la hormona antidiurética: mira el contexto.")
c2(D,T+RS,"Sustancias de abuso: ¿cuáles son los 3 GRUPOS según su efecto y dónde quedan el cannabis y el éxtasis?","DEPRESORAS: alcohol, benzodiacepinas, opiáceos. ESTIMULANTES: cocaína, anfetaminas. ALUCINÓGENAS: LSD.",
 ["Éxtasis: entre estimulante y alucinógeno","Cannabis: relajante que altera la percepción; a más dosis de alta potencia, más riesgo de esquizofrenia (MIR 2026 #60)","Inhalantes (pegamentos, disolventes): depresores"],img=["PQ_T10_fig1_clasificacion.png"])
save(RAIZ+'/bloques/2026-12-28/cards_PQ_T10_B1.json')
print(len(cards),'activas',len([c for c in cards if 'reserva' not in c[2]]))
for f,b,t,d in cards:
    for i in re.findall('src="([^"]+)"',f+b): assert os.path.exists(RAIZ+'/media/'+i),i
