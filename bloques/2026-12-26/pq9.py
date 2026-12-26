# -*- coding: utf-8 -*-
import sys,re,os; RAIZ='/home/claude/mir-estudio'; sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"IMC":"índice de masa corporal (kg/m²)","TCC":"terapia cognitivo-conductual","ISRS":"inhibidores de la recaptación de serotonina","GH":"hormona del crecimiento","LH":"hormona luteinizante","FSH":"hormona foliculoestimulante","DSM-5":"manual que clasifica las enfermedades psiquiátricas","CIE-10":"clasificación internacional de enfermedades, versión 10","CIE-11":"clasificación internacional de enfermedades, versión 11","QT":"intervalo del electrocardiograma; si se alarga, riesgo de arritmia","VIH":"virus de la inmunodeficiencia humana"})
D="MIR::Psiquiatria::(Top 05) T9 Trastornos de la conducta alimentaria::B01 Anorexia y bulimia";T="PQ_T9 B1";RS=" reserva suspender_claude"
case(D,T+" caso fallo repe","Caso (MIR 2026 #63, reescrita) · Chica de 16 años que se ve gorda. Lleva 3 meses sin regla, ha perdido 16 kg en 8 meses y hace ejercicio todo el día. Está caquéctica, con IMC 12,3 (normal 18,5-25). Ya se han descartado complicaciones agudas. ¿Qué actitud es la más adecuada?",
 ["A) Plan ambulatorio con psiquiatra y psicólogo","B) Ingreso para recuperar peso y, después, psicoterapia","C) Derivarla cuanto antes a un nutricionista para una dieta adecuada","D) Hospital de día de trastornos de la conducta alimentaria"],"B) INGRESO: primero NUTRIR y después la psicoterapia.",
 ["Paso 1: se ve gorda + bajo peso + ejercicio excesivo = anorexia RESTRICTIVA","Paso 2: IMC < 15 = grave, con riesgo de arritmia","C) fue tu respuesta: nutrir es lo primero, pero NO en casa. No reconoce su enfermedad, y realimentar exige vigilancia","A) se descarta: es para casos leves; el cerebro desnutrido no aprovecha la psicoterapia","D) se descarta: duerme en casa; sirve en casos menos graves o tras el ingreso","Se ingresa si: peso < 80 % del adecuado con fracaso ambulatorio, alteración de iones o riesgo vital o de suicidio","Ingreso involuntario (juez): solo con riesgo de muerte o conducta suicida"],
 pista="IMC muy bajo → INGRESO antes que cualquier otra opción.")
case(D,T+" caso fallo","Caso (MIR 2018 #207, reescrita) · Mujer de 20 años que juzga todo por su silueta. Desde hace 5 meses come cantidades enormes en poco tiempo, sin control, 2-3 veces por semana, y después se provoca el VÓMITO por la culpa. ¿Qué hallazgo es IMPROBABLE?",
 ["A) Acidosis metabólica con hipercloremia","B) Conductas de ayuno","C) Consumo de alcohol o autolesiones leves","D) Amilasa en sangre elevada"],"A) ACIDOSIS HIPERCLORÉMICA: el vómito da justo lo CONTRARIO.",
 ["Es una BULIMIA: atracones + vómitos, ≥ 1 por semana durante 3 meses","Vomitar pierde ácido y cloro → ALCALOSIS con HIPOcloremia e HIPOpotasemia","C) fue tu respuesta, pero SÍ es probable: la bulimia va con IMPULSIVIDAD y personalidad límite","B) sí es probable: el ayuno es otra forma de compensar","D) sí es probable: es la amilasa SALIVAR, por los vómitos"],
 pista="IMPROBABLE / NO → pon V o F a cada opción y marca la que queda SOLA.")
c2(D,T+" duda repe","Conductas de purga: ¿qué alteración ácido-base dan los VÓMITOS y cuál los LAXANTES? ¿Qué es el signo de RUSSELL?","VÓMITOS → ALCALOSIS. LAXANTES → ACIDOSIS. RUSSELL: callo en el DORSO de la mano.",
 ["Vómitos: sale ácido clorhídrico → alcalosis + HIPOcloremia + HIPOpotasemia + amilasa salivar ALTA","Laxantes: con la diarrea se pierde BICARBONATO → acidosis","Valores normales: potasio 3,5-5, cloro 98-106 y bicarbonato 22-26 mEq/l","Bajan también sodio y magnesio","Además: parótidas grandes, esofagitis, esmalte gastado y caries (imagen)"],img=["PQ_T9_analitica_conductas.png","PQ_T9_fig1_alteraciones_dentales.png"],
 mnemo="De Claude: «VómITO → alcalosIS». Por arriba sale ÁCIDO; por abajo sale BICARBONATO.")
c2(D,T+" repe","ANOREXIA nerviosa: ¿cuáles son los 3 criterios diagnósticos y qué dato clásico YA NO es criterio? (MIR 2019 #187)","1) RESTRICCIÓN con bajo peso. 2) MIEDO a engordar. 3) Percepción ALTERADA del cuerpo. La AMENORREA ya no cuenta.",
 ["Bajo peso: IMC < 18,5 en adultos; percentil < 5 en niños; la CIE-11 acepta perder > 20 % en 6 meses","La amenorrea era criterio en la CIE-10; por eso se anuló aquella pregunta","NIEGA estar enferma: la trae la FAMILIA. Ropa ancha","Más del 90 % son mujeres; empieza a los 14-18 años; perfeccionista"],
 trampa="«Amenorrea de 3 meses» como criterio actual → falso.")
case(D,T+" caso repe","Caso (MIR 2025 #210, reescrita) · Chica de 17 años con anorexia nerviosa de un año de evolución. ¿Qué hallazgo NO es típico?",
 ["A) Lanugo","B) Taquicardia","C) Hipopotasemia, si vomita o usa laxantes","D) LH y FSH disminuidas"],"B) TAQUICARDIA: lo típico es la BRADICARDIA.",
 ["Es el cuerpo en «modo AHORRO»: lento, frío y sin regla","Corazón: bradicardia, hipotensión, QT LARGO (riesgo de arritmia)","Piel: lanugo (vello fino), seca y amarilla por carotenos, edemas","BAJAN: temperatura, tiroides, estrógenos, LH/FSH, leucocitos, plaquetas, magnesio, zinc y fósforo","SUBEN: cortisol, GH, colesterol, transaminasas y urea","Osteoporosis si la amenorrea es larga; vaciado del estómago lento"],
 pista="Anorexia + taquicardia → no cuadra: piensa en hipertiroidismo u otra causa orgánica.")
c2(D,T+" repe","BULIMIA: ¿qué neurotransmisor falla y cómo se trata? ¿Se ingresa más o menos que la anorexia? (MIR 2024 #85 y MIR 2017 #183)","Falta SEROTONINA. TCC + FLUOXETINA a dosis ALTAS, de forma AMBULATORIA. Se ingresa MENOS.",
 ["La fluoxetina es un ISRS: deja más serotonina entre las neuronas, y eso frena el impulso del atracón","Mismo fallo que en los trastornos del control de impulsos","Ingreso solo con purgas fuera de control, fracaso ambulatorio, riesgo de suicidio o drogas","Pronóstico MEJOR que la anorexia, sobre todo tras 1 año sin síntomas","En la anorexia los fármacos ayudan poco: ciproheptadina (abre el apetito) o antidepresivo si hay depresión"])
c2(D,T+" repe","Trastorno alimentario: ¿qué 4 datos separan la ANOREXIA de la BULIMIA?","PESO, REGLA, CONCIENCIA de enfermedad y PÉRDIDA DE CONTROL.",
 ["Anorexia: peso BAJO, amenorrea, NO reconoce el problema, RESTRINGE","Bulimia: peso NORMAL, regla normal, SÍ lo reconoce, ATRACONES sin control","Criterio de bulimia: ≥ 1 atracón por semana durante 3 meses + compensa (vómitos, laxantes, ayuno, ejercicio) + autoestima según el peso"],img=["PQ_T9_tabla1_anorexia_bulimia.png"],
 det="Peso NORMAL + callo en la mano + parótidas grandes → BULIMIA.")
# RESERVA
c2(D,T+RS+" repe","ANOREXIA: ¿qué 2 TIPOS hay? (MIR 2023 #81)","RESTRICTIVO: dieta y mucho EJERCICIO. PURGATIVO/COMPULSIVO: además, ATRACONES y PURGAS.",
 ["El purgativo se asocia a impulsividad, drogas y personalidad límite","Tras unos 5 años es frecuente pasar a atracones y purgas: a veces cambia el diagnóstico a bulimia"],
 trampa="Que haya atracones y vómitos NO descarta una anorexia: mira el PESO.")
c2(D,T+RS,"ANOREXIA: ¿cuál es su mortalidad, de qué mueren y qué enfermedades hay que descartar antes? (MIR 2011 #148)","Alrededor del 6 %: ARRITMIAS por inanición y SUICIDIO.",
 ["Descartar: hipertiroidismo, enfermedad digestiva, tumor cerebral, cáncer oculto, VIH y tóxicos","Curso crónico: la mitad recupera el peso, un 20 % mejora con peso bajo y un 20 % no cambia","Mejor pronóstico cuanto antes se trate"])
c2(D,T+RS,"¿Qué diferencia el trastorno POR ATRACÓN, el RESTRICTIVO/EVITATIVO, la RUMIACIÓN y la PICA?","ATRACÓN: sin compensar. EVITATIVO: no come, pero NO por el peso. RUMIACIÓN: regurgita. PICA: come lo que no es comida.",
 ["Atracón: ≥ 1 por semana durante 3 meses, muy rápido, sin hambre, a solas y con culpa; suele haber obesidad","Evitativo: asco, miedo a atragantarse o falta de interés; pierde peso o depende de suplementos","Rumiación: durante al menos 1 mes","Pica: tierra, tiza…"])
c2(D,T+RS,"¿Qué factores favorecen la ANOREXIA y cuáles la BULIMIA?","ANOREXIA: familia RÍGIDA y paciente PERFECCIONISTA. BULIMIA: familia DESESTRUCTURADA y paciente IMPULSIVA.",
 ["Las dos: presión cultural por la delgadez","Bulimia: sobrepeso previo (propio o familiar) y abuso sexual en la infancia","Frecuencia: anorexia 0,3-0,9 % (12-21 años); bulimia 1-3 %, de inicio más tardío"])
save(RAIZ+'/bloques/2026-12-26/cards_PQ_T9.json')
print(len(cards),'activas',len([c for c in cards if 'reserva' not in c[2]]))
for f,b,t,d in cards:
    for i in re.findall('src="([^"]+)"',f+b): assert os.path.exists(RAIZ+'/media/'+i),i
