# -*- coding: utf-8 -*-
# CD T6 Repaso 2: el mazo T6 ya tiene TPSV, adenosina, WPW, TV, QT, Brugada y DAI. Aquí solo los 2 fallos, lo que no sabía (iones), las dudas con su ECG y el comparativo.
import sys; RAIZ='/home/claude/mir-estudio'; sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"FA":"fibrilación auricular","ECG":"electrocardiograma","FEVI":"fracción de eyección del ventrículo izquierdo","lpm":"latidos por minuto","TV":"taquicardia ventricular","DAI":"desfibrilador automático implantable","WPW":"Wolff-Parkinson-White, una vía extra entre aurícula y ventrículo","TPSV":"taquicardia paroxística supraventricular","QTc":"QT corregido"})
D="MIR::Cardiologia::(Top 04) T6 Taquicardias";T="CD_T6 R2"
case(D,T+" caso fallo repe","Caso (MIR 2017 #6, reescrita) · Hombre de 76 años con un INFARTO ANTIGUO y FEVI 38 % (normal ≥ 50). Taquicardia REGULAR de QRS ANCHO a 170 lpm. 125/75 mmHg, consciente y sin dolor. Troponina normal. ¿Diagnóstico y tratamiento?",
 ["A) TPSV conducida con bloqueo de rama; verapamilo intravenoso","B) Taquicardia ventricular; procainamida","C) Flúter 2:1; betabloqueante","D) Taquicardia ventricular; vigilar sin tratar"],"B) TAQUICARDIA VENTRICULAR → PROCAINAMIDA.",
 ["Paso a paso: ¿inestable? No → ¿regular? Sí → ¿fino o ancho? ANCHO → es TV hasta que se demuestre lo contrario, y con infarto antiguo, casi seguro (la cicatriz crea el circuito)","A) fue tu respuesta: una TPSV con bloqueo de rama existe, pero es la EXCEPCIÓN. Y el error grave es el fármaco: verapamilo en una TV = hunde la tensión y puede parar el corazón","C) se descarta: el flúter tiene el QRS fino","D) se descarta: una TV sostenida siempre se trata; puede acabar en fibrilación ventricular"],
 pista="Ancho + regular + infarto antiguo = TV. En la duda, trátala como TV: nunca verapamilo.")
case(D,T+" caso fallo repe","Caso (MIR 2026 #116, reescrita) · ¿En cuál de estos pacientes NO está indicado AHORA un DAI?",
 ["A) Brugada con dos síncopes bruscos sin aviso","B) Miocardiopatía hipertrófica con riesgo de muerte súbita del 7 % a 5 años","C) Infarto hace 6 días, ya con stent, y FEVI de 33 % al alta","D) Infarto hace 5 meses, FEVI de 30 % y disnea a pesar del tratamiento"],"C) INFARTO HACE 6 DÍAS: es demasiado pronto.",
 ["¿Por qué esperar? Tras el infarto hay músculo ATURDIDO: vivo, pero sin fuerza. En semanas se recupera y la FEVI puede subir. Se mide otra vez pasados 40 DÍAS","B) fue tu respuesta: sí está indicado. El corte de la hipertrófica es ≥ 6 % a 5 años, y tiene 7","A) sí: Brugada con síncope = DAI","D) sí: ya pasaron los 40 días, FEVI ≤ 35 % y sigue con síntomas"],
 pista="DAI + infarto → busca la FECHA antes que la FEVI. Menos de 40 días = todavía no.",recuerda="FEVI normal ≥ 50 %.")
c2(D,T+" no_sabia","QT LARGO: ¿qué 3 IONES (sales de la sangre) lo alargan y cómo tienen que estar? ¿Y qué grupos de fármacos?","POTASIO, CALCIO y MAGNESIO, los tres BAJOS.",
 ["¿Por qué? El QT es lo que tarda el ventrículo en RECARGARSE, y esa recarga la hacen los iones: si faltan, tarda más","Valores: potasio 3,5-5 mEq/l · calcio 8,5-10,5 mg/dl · magnesio 1,7-2,2 mg/dl","Fármacos: antiarrítmicos (amiodarona, sotalol, procainamida), macrólidos y quinolonas, neurolépticos (haloperidol) y antidepresivos tricíclicos","Peligro: QTc > 500 ms → torsades de pointes"],
 mnemo="Kamehameha SIN energía: K (potasio), Mg (magnesio) y Ca (calcio), todos BAJOS.")
c2(D,T+" imagen fallo","ECG de una taquicardia: ¿qué 2 miradas te dan el diagnóstico? Di qué es cada combinación de QRS fino o ancho con ritmo regular o irregular.","1.ª ¿QRS FINO o ANCHO? 2.ª ¿Distancias IGUALES o DISTINTAS?",
 ["Fino + irregular: fibrilación auricular","Fino + dientes de sierra: flúter","Fino + regular, sin sierra ni P visible: paroxística (TPSV)","Ancho + regular: taquicardia ventricular","Ancho + irregular y > 200: FA en un WPW","Ancho + crece y se encoge: torsades de pointes"],
 img=["CD_T6_fino_ancho_tiras_reales.png"],pista="Truco del papel: marca dos QRS seguidos y muévelo. Si siempre coincide, es regular. Fino = menos de 3 cuadritos.")
case(D,T+" caso imagen duda","Caso (MIR 2022 #125, reescrita, con imagen) · Hombre de 24 años con Wolff-Parkinson-White y palpitaciones. 118/70 mmHg. Mira V4: anchura y distancias. ¿Qué fármaco le das?",
 ["A) Procainamida","B) Verapamilo","C) Adenosina","D) Digoxina"],"A) PROCAINAMIDA: es una FA en un WPW, estable.",
 ["Dónde mirar: ANCHO + IRREGULAR + rapidísimo","¿Por qué procainamida? Frena la VÍA EXTRA","B), C) y D) se descartan: cierran el NODO → todo baja por la vía extra → fibrilación ventricular. El betabloqueante, igual","Si estuviera inestable: cardioversión eléctrica"],
 fimg=["CD_T6_fig13_ECG_FA_preexcitada_sinpie.png"],img=["CD_T6_ECG_FA_preexcitada_ANOTADO.png"],pista="WPW + FA → jamás frenar el nodo.")
case(D,T+" caso imagen duda","Caso (sobre MIR 2020 #95 y 2019 #6, con imagen) · Mujer de 81 años con AMIODARONA; ingresada, le añaden LEVOFLOXACINO y HALOPERIDOL. QTc 520 ms (normal ≤ 460). Se marea y aparece este ritmo, con pulso. 115/70 mmHg, potasio 3 (normal 3,5-5). ¿Qué le das primero?",
 ["A) Más amiodarona, en bolo y luego en perfusión","B) Sulfato de magnesio, potasio y retirar los fármacos","C) Procainamida","D) Verapamilo"],"B) SULFATO DE MAGNESIO + POTASIO + RETIRAR LOS FÁRMACOS: son TORSADES.",
 ["Dónde mirar: QRS anchos cuya altura CRECE Y SE ENCOGE = se retuerce","La causa: 3 fármacos que alargan el QT a la vez + potasio bajo","A) y C) se descartan: alargan MÁS el QT","D) se descarta: prohibido con QRS ancho","Si pierde el pulso: desfibrilar"],
 fimg=["CD_T6_fig15_ECG_torsades_completo.png"],img=["CD_T6_fig15_ECG_torsades_completo_anotada.png"],pista="Amiodarona + quinolona + haloperidol + síncope → TORSADES → MAGNESIO.")
case(D,T+" caso imagen duda","Caso (propia, con imagen) · Hombre de 38 años que se desmaya DURMIENDO, con 39 °C de FIEBRE. Su hermano murió de repente a los 35. Coronarias normales. Mira V1 y V2. ¿Qué tratamiento está indicado?",
 ["A) DAI, y tratar la fiebre","B) Betabloqueante a dosis altas","C) Flecainida diaria","D) Angioplastia urgente"],"A) DAI y tratar la fiebre: es un síndrome de BRUGADA con síncope.",
 ["Dónde mirar: V1-V2, justo detrás del QRS la línea queda ALTA y baja en cuesta = «aleta de tiburón»","B) se descarta: el betabloqueante es para el QT LARGO congénito; aquí no sirve","C) se descarta: la flecainida lo DESENMASCARA y puede provocar la arritmia","D) se descarta: coronarias normales"],
 fimg=["CD_T6_fig18_Brugada.png"],img=["CD_T6_fig18_Brugada_anotada.png"],pista="Joven + de noche o con fiebre + V1-V2 → BRUGADA. Síncope nadando + QT largo → betabloqueante.")
save(RAIZ+'/bloques/2026-12-23/cards_CD_T6_R2.json')
print(len(cards))
