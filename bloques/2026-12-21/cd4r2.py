# -*- coding: utf-8 -*-
# CD T4 Repaso 2 (21 dic, corregido 19:18): casos 5/9 (fallos 6, 11, 13, 14), teóricas 2/5 completas (1 y 2 a medias, 3 mal).
import sys,os; RAIZ=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"SCA":"síndrome coronario agudo","SCASEST":"síndrome coronario agudo sin elevación del ST","SCACEST":"síndrome coronario agudo con elevación del ST","ECG":"electrocardiograma","ACTP":"angioplastia","DA":"arteria descendente anterior","CD":"arteria coronaria derecha","CX":"arteria circunfleja","RIVA":"ritmo idioventricular acelerado","AAS":"ácido acetilsalicílico","GRACE":"escala de riesgo del síndrome coronario","lpm":"latidos por minuto"})
D="MIR::Cardiologia::(Top 01) T4 Cardiopatia isquemica::Repaso 2 SCA ECG reperfusion y complicaciones"
T="CD_T4 R2"
case(D,T+" caso fallada","Caso (MIR 2026 #115, reescrita) · Hombre de 58 años con opresión torácica desde hace 15 minutos. El ECG muestra elevación del ST de 2 mm de V1 a V4. El hospital tiene hemodinámica. ¿Qué afirmación es correcta?",
 ["A) Hay que confirmar con troponina antes de activar el cateterismo","B) La vía femoral es la primera opción, por ser la más rápida","C) La arteria culpable es, con más probabilidad, la circunfleja","D) Hay que darle una dosis de carga de aspirina lo antes posible"],
 "D) AAS (aspirina) a dosis de carga cuanto antes.",
 ["A) se descarta: con ST elevado NO se espera a la troponina","B) se descarta (tu respuesta, con duda): la vía de elección es la RADIAL; sangra menos","C) se descarta: V1-V4 = cara anterior = DA"],
 pista="ST elevado → AAS + reperfusión, sin esperar a nada.")
case(D,T+" caso fallada repaso_imagen","Caso (MIR 2020 #18, reescrita) · Hombre de 58 años, fumador. Hace 8 DÍAS tuvo dolor torácico y malestar, y desde entonces se fatiga al andar. Hoy no tiene dolor. ¿Cuál es el diagnóstico más probable según el ECG?",
 ["A) Miopericarditis aguda","B) Tromboembolismo pulmonar","C) Miocardiopatía hipertrófica apical","D) Infarto anterior evolucionado"],
 "D) INFARTO ANTERIOR EVOLUCIONADO.",
 ["Cómo leer el ECG: ondas Q en V1-V4 + ST todavía algo elevado + T negativas → necrosis ya establecida","El dato del enunciado: el dolor fue hace 8 días → ya no es agudo","A) se descarta: ST cóncavo en casi todas las derivaciones y PR descendido, sin Q","B) se descarta (tu respuesta, con duda): daría taquicardia y S1Q3T3; aquí hay Q en cara anterior","C) se descarta: T negativas gigantes con voltajes altos, sin Q ni historia de dolor"],
 fimg=["CD_T4_MIR2020_18_ECG.png"],img=["CD_T4_MIR2020_18_ECG_anotada.png"],pista="Evolución: T picuda → ST elevado → onda Q → T negativa. Q + T negativa días después = evolucionado.")
case(D,T+" caso fallada","Caso (MIR 2017 #61, reescrita) · ¿Cuál de estos NO es un factor de riesgo de shock cardiogénico en el infarto?",
 ["A) Edad avanzada","B) Infarto previo","C) Extrasístoles ventriculares aisladas","D) Bloqueo auriculoventricular completo"],
 "C) EXTRASÍSTOLES aisladas.",
 ["Shock cardiogénico = la complicación que más mata DENTRO del hospital","Factores de riesgo: anciano, diabético, infarto extenso o previo, FEVI baja, bloqueo AV completo","Lógica: el shock aparece cuando se pierde mucho músculo; unas extrasístoles sueltas no quitan músculo","Fuera del hospital, lo que más mata es la fibrilación ventricular"],siglas=[("FEVI","fracción de eyección del ventrículo izquierdo"),("AV","auriculoventricular")])
case(D,T+" caso fallada","Caso (propia) · Hombre de 61 años con un infarto inferior, tratado con angioplastia con ÉXITO hace 1 hora. Asintomático, 124/78 mmHg. En el monitor: ritmo REGULAR de QRS ANCHO a 78 lpm durante 2 minutos. ¿Qué haces?",
 ["A) Cardioversión eléctrica","B) Amiodarona intravenosa","C) Observar: es un signo de reperfusión","D) Implantar un desfibrilador"],
 "C) OBSERVAR: es un RIVA, signo de que la arteria se abrió.",
 ["Pista: QRS ancho pero LENTO (60-120 lpm), paciente estable y justo después de abrir la arteria","Es benigno y se va solo","A) se descarta: la cardioversión es para taquicardias rápidas con inestabilidad","B) se descarta (tu respuesta): no hay nada que tratar","D) se descarta: no es una arritmia maligna"],
 pista="QRS ancho a 80 lpm tras abrir la arteria → RIVA → mirar y no tocar.")
c2(D,T+" fallada","SCASEST (síndrome coronario agudo SIN elevación del ST): ¿a quién haces coronariografía en MENOS DE 2 HORAS?",
 "MUY ALTO RIESGO: inestable, insuficiencia cardiaca aguda, arritmia maligna o dolor que NO cede.",
 ["En menos de 24 h: ALTO riesgo (troponina alta, cambios del ST o la T, GRACE > 140)","Bajo riesgo: TAC de coronarias o prueba de isquemia","Tu fallo: respondiste con la angioplastia y la fibrinólisis, que son del SCACEST. En el SCASEST NUNCA hay fibrinólisis"],
 mnemo="Muy alto = «se está muriendo ahora»: tensión, pulmón, ritmo o dolor.",siglas=[("TAC","tomografía computarizada")])
c2(D,T,"ECG del infarto: ¿qué ARTERIA está cerrada si el ST sube en V1-V4, en II-III-aVF y en I-aVL-V5-V6?",
 "V1-V4 → DA. II, III, aVF → CD (80 %). I, aVL, V5-V6 → CX.",
 ["Tu respuesta dio la CARA (anterior, inferior, lateral): bien, pero el MIR pregunta la ARTERIA","Descenso en V1-V3 → posterior (espejo): pide V7-V9","Infarto inferior → pide siempre V3R-V4R (ventrículo derecho)","Descenso difuso + ascenso en aVR → tronco o 3 vasos","Si la fibrinólisis falla a los 60-90 min → ACTP DE RESCATE"],img=["CD_T4_localizacion_ECG.png"])
save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cards_CD_T4_R2.json'))
print(len(cards),'tarjetas')
