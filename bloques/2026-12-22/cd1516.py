# -*- coding: utf-8 -*-
# CD T15+T16 express (corregido 23 dic 02:56): casos 5/7 (fallos 7 y 13). 7 activas + 6 reserva.
import sys; RAIZ='/home/claude/mir-estudio'; sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"RCP":"reanimación cardiopulmonar","FV":"fibrilación ventricular","TV":"taquicardia ventricular","AESP":"actividad eléctrica sin pulso","ECG":"electrocardiograma","FEVI":"fracción de eyección del ventrículo izquierdo"})
A="MIR::Cardiologia::(Top 13) T15 Reanimacion cardiopulmonar";B="MIR::Cardiologia::(Top 15) T16 Sincope";TA="CD_T15";TB="CD_T16";RS=" reserva suspender_claude"
I="CD_T15_MIR2026_25.png"
case(A,TA+" caso fallo imagen","Caso (propia, con imagen) · Hombre de 63 años con un infarto antiguo, con palpitaciones y mareo desde hace 20 minutos. Pálido y confuso, pero responde y TIENE PULSO. 74/40 mmHg. El monitor muestra este ritmo. ¿Qué haces?",
 ["A) Desfibrilación inmediata, sin sincronizar","B) Adrenalina 1 mg intravenosa","C) Cardioversión eléctrica sincronizada","D) Compresiones torácicas 30:2"],"C) CARDIOVERSIÓN SINCRONIZADA: taquicardia ventricular CON pulso e INESTABLE.",
 ["Paso a paso: 1) ¿ritmo? QRS ancho, regular y rápido = TV 2) ¿PULSO? SÍ → no es una parada 3) ¿estable? NO (74/40, confuso) → descarga SINCRONIZADA","A) fue tu respuesta; se descarta: desfibrilar es para quien NO tiene pulso. Sin sincronizar, la descarga puede caer sobre la onda T y provocar una fibrilación ventricular","B) y D) se descartan: son de la parada, y él tiene pulso","Si tuviera pulso y estuviera ESTABLE: fármacos (procainamida o amiodarona)"],
 fimg=[I],img=["CD_T15_TV_con_pulso_anotada.png"],pista="Mismo dibujo, distinta respuesta: lo decide el PULSO. Con pulso = Cardioversión. Sin pulso = Desfibrilación.")
case(A,TA+" caso repe imagen","Caso (MIR 2026 #25, reescrita, con imagen) · Hombre de 58 años con dolor torácico, monitorizado. De repente queda inconsciente, SIN respiración NI PULSO. El monitor muestra este ritmo. Ya hay compresiones 30:2. ¿Qué haces ahora?",
 ["A) Cardioversión sincronizada","B) Desfibrilación","C) Adrenalina intravenosa","D) Amiodarona intravenosa"],"B) DESFIBRILACIÓN: taquicardia ventricular SIN pulso.",
 ["A) se descarta: la cardioversión exige pulso","C) y D) se descartan: en un ritmo desfibrilable, los fármacos van tras la 3.ª descarga","Así también en el MIR 2018 #30: descarga y seguir con el masaje, antes que buscar una vía"],
 fimg=[I],img=["CD_T15_MIR2026_25_anotada.png"],pista="Sin pulso + TV o FV → DESCARGA.")
c2(A,TA+" repe","Parada cardiaca: ¿qué 2 ritmos se desfibrilan y cuáles no? ¿Cuándo das adrenalina y amiodarona en cada grupo?",
 "SÍ: FIBRILACIÓN VENTRICULAR y TAQUICARDIA VENTRICULAR SIN PULSO. NO: ASISTOLIA y ACTIVIDAD ELÉCTRICA SIN PULSO.",
 ["Desfibrilable: descarga → RCP 2 min → tras la 3.ª DESCARGA, adrenalina 1 mg + amiodarona 300 mg","No desfibrilable: ADRENALINA 1 mg YA y cada 3-5 min","Atropina: ya no se usa en la parada. Magnesio: torsión de puntas","MIR 2020 #174 y 2019 #224"],
 img=["CD_T15_desfibrilar_o_no.png"],mnemo="«3 descargas, AA»: Adrenalina y Amiodarona.",pista="Di siempre el apellido: TV «SIN PULSO».")
c2(A,TA+" fallo","RCP en NIÑOS y en adultos: ¿qué cambia al EMPEZAR, en el ritmo y en la causa?",
 "NIÑOS: 5 VENTILACIONES primero y luego 15:2 (causa RESPIRATORIA). ADULTOS: compresiones directas, 30:2 (causa CARDIACA).",
 ["Lo que te faltó: las 5 VENTILACIONES iniciales. Si la causa es la falta de oxígeno, lo primero es dárselo","Un solo reanimador con un niño: 1 minuto de RCP ANTES de llamar al 112. Con un adulto: llamar primero"],
 img=["CD_T15_tabla1_adultos_ninos.png"])
case(B,TB+" caso fallo","Caso (propia) · Mujer de 22 años con síncopes al estar mucho tiempo DE PIE, precedidos de visión borrosa y sudor. Exploración y ECG NORMALES. ¿Qué le recomiendas?",
 ["A) Tomar propranolol a diario y revisarla en seis meses","B) Implantar un marcapasos, porque los síncopes se repiten","C) Ingresarla para un estudio electrofisiológico","D) Beber agua, evitar lo que lo provoca y cruzar las piernas al notar el aviso"],"D) AGUA + EVITAR DESENCADENANTES + CONTRAPRESIÓN ISOMÉTRICA: es un síncope VASOVAGAL.",
 ["Paso a paso: joven + de pie + AVISA (visión borrosa, sudor) + ECG normal = vasovagal = benigno → educar","B) fue tu respuesta; se descarta: que se REPITA no lo hace grave. El marcapasos es para el síncope por bloqueo o pausas","A) se descarta: los betabloqueantes no sirven","C) se descarta: solo si se sospecha una causa cardiaca"],
 img=["CD_T16_sincope_comparativo.png"],pista="Joven + de pie + aviso + ECG normal → a casa y educar.")
c2(B,TB+" detecc repe","⚡ Detección rápida · Síncope: ¿qué datos lo hacen de ALTO RIESGO (ingresar) y cuáles sugieren uno VASOVAGAL (a casa)?",
 "ALTO RIESGO: ESFUERZO o TUMBADO, SIN aviso (o con PALPITACIONES o dolor torácico), CARDIOPATÍA o FEVI baja, ECG alterado, MUERTE SÚBITA familiar.",
 ["Vasovagal: joven, de pie, calor, dolor o ver sangre, con sudor y náuseas antes, y ECG normal","ECG que ingresa: bloqueo de rama, Mobitz II, bloqueo completo, QT largo, Brugada. El Mobitz I, no","MIR 2026 #119 y 2023 #119"],
 img=["CD_T16_tabla1_riesgo_sincope.png"],mnemo="«ETC» = peligro: Esfuerzo, Tumbado, Corazón enfermo.")
case(A,TA+" caso duda","Caso (propia) · Mujer de 70 años en parada. LÍNEA PLANA confirmada en varias derivaciones. Se hacen compresiones y tiene una vía. ¿Qué haces?",
 ["A) Una descarga de 200 julios","B) Atropina 3 mg","C) Adrenalina 1 mg y seguir con las compresiones","D) Esperar 3 ciclos de reanimación antes de dar ningún fármaco"],"C) ADRENALINA 1 mg YA y seguir comprimiendo: es una ASISTOLIA.",
 ["A) se descarta: no hay nada que «reiniciar»","B) se descarta: la atropina ya no se usa en la parada","D) se descarta: esperar a la 3.ª es solo para los desfibrilables"],pista="Línea plana → adrenalina, no descarga.")
c2(A,TA+RS,"Parada cardiaca: ¿cuáles son las causas reversibles, las 4 H y las 4 T?","4 H: HIPOXIA, HIPOVOLEMIA, HIPO o HIPERPOTASEMIA, HIPOTERMIA. 4 T: TROMBOSIS, NEUMOTÓRAX a tensión, TAPONAMIENTO, TÓXICOS.",["Trombosis: coronaria o pulmonar"])
c2(A,TA+RS+" repe","RCP básica en el adulto: ¿ritmo, frecuencia y profundidad de las compresiones? ¿Busca el pulso quien no es sanitario? (MIR 2020 #172 y 2016 #63)","30:2, a 100-120 por minuto y 5-6 cm. Quien no es sanitario NO busca el pulso.",["No responde + no respira → pedir ayuda y comprimir YA","Si no quiere ventilar: solo compresiones"],mnemo="El ritmo de «Stayin' Alive».",img=["CD_T15_fig5_RCP_avanzada.png"])
case(A,TA+RS+" caso repe","Caso (MIR 2019 #224, reescrita) · Niño de 4 años en parada tras un ahogamiento, ya ventilado y con compresiones. Vía intraósea. ASISTOLIA. ¿Primer fármaco?",
 ["A) Adrenalina","B) Atropina","C) Amiodarona","D) Bicarbonato"],"A) ADRENALINA: es el fármaco de TODAS las paradas.",["C) se descarta: solo en ritmos desfibrilables","B) y D) se descartan: no son de rutina"])
c2(B,TB+RS,"Síncope reflejo: ¿qué maniobra ayuda al notar el aviso y qué fármaco NO sirve? (MIR 2024 #113, anulada)","CONTRAPRESIÓN ISOMÉTRICA: cruzar las piernas y apretar los puños. NO sirven los BETABLOQUEANTES.",["La anulada decía «isotónicas»: son ISOMÉTRICAS","También ayuda tumbarse en cuanto avisa"])
c2(B,TB+RS,"¿Qué 2 datos orientan a EPILEPSIA y no a síncope? ¿Cuáles no los distinguen?","CONFUSIÓN larga después y MORDERSE EL LADO de la lengua.",["No distinguen: convulsionar ni orinarse","Síncope: pérdida de conciencia corta, con recuperación completa y espontánea, porque llega poca sangre al cerebro"])
c2(B,TB+RS,"¿Qué 3 cosas se hacen a TODO paciente con síncope? ¿Cuándo es ortostático?","HISTORIA, EXPLORACIÓN con tensión tumbado y de pie, y ECG. Ortostático: la sistólica cae ≥ 20 mmHg al levantarse.",["Ortostático típico: anciano, diabético, muchos fármacos"])
save('/home/claude/mir-estudio/bloques/2026-12-22/cards_CD_T15T16.json');print(len(cards),'activas',len([c for c in cards if 'reserva' not in c[2]]))
