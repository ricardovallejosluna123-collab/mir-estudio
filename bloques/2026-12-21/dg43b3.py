# -*- coding: utf-8 -*-
# DG T43 B3 (21 dic, corregido 20:14): obstrucción funcional. Casos 8/8, teóricas 5/6 (4 sin «cuándo se salta»). 7 activas + reserva. Cierra el T43.
import sys,os; RAIZ=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"TC":"tomografía computarizada","SNG":"sonda nasogástrica","PCR":"proteína C reactiva (normal < 5 mg/l)","K":"potasio (normal 3,5-5 mEq/l)"})
D="MIR::Digestivo::(Top 13) T43 Obstruccion intestinal::B3 Obstruccion funcional y resumen"
T="DG_T43 B3"; R=T+" reserva"
c2(D,T,"ÍLEO PARALÍTICO: ¿cuál es la causa más frecuente? Si se ALARGA, ¿qué 2 causas buscas?",
 "CIRUGÍA ABDOMINAL (sobre todo abierta). Si se alarga: HIPOPOTASEMIA (la más frecuente) y FUGA DE LA ANASTOMOSIS (la más peligrosa).",
 ["Por qué el potasio: sin K, el músculo liso no se contrae","Otras causas: pancreatitis aguda, cólico renal","Radiografía: delgado (y a veces colon) dilatados CON GAS EN EL RECTO, sin alarma"])
case(D,T+" caso","Caso · Mujer de 70 años, en el 6.º día tras una hemicolectomía. Iba bien y toleraba líquidos; hoy distensión, vómitos, 38,4 °C, 112 lpm y PCR que SUBE de 60 a 245 mg/l. ¿Siguiente paso?",
 ["A) Esperar: es el íleo normal tras la cirugía","B) Gastrografin por la sonda, y dieta si pasa al colon en 24 horas","C) Procinéticos, deambulación y retirar los opioides","D) TC abdominal, por sospecha de fuga de la anastomosis"],
 "D) TC: sospecha de FUGA DE LA ANASTOMOSIS.",
 ["La pista: iba BIEN y EMPEORA + fiebre + taquicardia + PCR que vuelve a subir hacia el 5.º-7.º día","A) y C) son la trampa: el íleo simple NO da fiebre","B) se descarta: el Gastrografin es para bridas y retrasa el diagnóstico"],
 pista="Íleo + fiebre = fuga, hasta que la TC diga lo contrario.",siglas=[("lpm","latidos por minuto")])
c2(D,T+" repe","Síndrome de OGILVIE: ¿quién es el paciente típico y qué muestra la TC?",
 "ANCIANO con muchas enfermedades, INGRESADO, con fármacos ANTICOLINÉRGICOS y un EVENTO AGUDO reciente (cirugía NO abdominal como la de cadera, infarto, delirium). TC: COLON dilatado SIN STOP.",
 ["Es una pseudoobstrucción COLÓNICA AGUDA: se descontrola el sistema autónomo del colon","Clínica: mucha distensión, sin gases ni heces, ruidos ausentes","Primer paso: retirar los anticolinérgicos (antipsicóticos, tricíclicos…)"],img=["DG_T43_ogilvie_escalera.png"])
c2(D,T+" fallada repe","Síndrome de OGILVIE: di en orden los 4 escalones del tratamiento. ¿Cuándo te SALTAS la escalera?",
 "CONSERVADOR → NEOSTIGMINA → COLONOSCOPIA descompresiva → CIRUGÍA. Se salta si se pone GRAVE (SHOCK, PERITONITIS o PERFORACIÓN) → CIRUGÍA URGENTE.",
 ["Neostigmina: con MONITOR cardiaco, porque sube la acetilcolina y puede dar BRADICARDIA","Ciego > 10 cm: riesgo de perforación → no alargar lo conservador","Tu fallo: diste bien los 4 escalones, pero faltó cuándo se saltan"],
 mnemo="«Con Neo Colo la Cirugía».",img=["DG_T43_ogilvie_escalera.png"])
c2(D,T+" repe","PSEUDOOBSTRUCCIÓN INTESTINAL CRÓNICA: ¿qué es, qué enfermedades la causan y qué aparece ENTRE los ataques? (MIR 17, 83)",
 "PROPULSIÓN INEFICAZ sin obstáculo anatómico. Causas: ESCLERODERMIA, DIABETES avanzada, NEUROLÓGICAS, HIPOTIROIDISMO, AMILOIDOSIS, fármacos (opioides, anticolinérgicos), paraneoplásica. Entre ataques: MALABSORCIÓN y SOBRECRECIMIENTO BACTERIANO.",
 ["Lo que no se mueve, fermenta","Pista clásica: Raynaud + piel tirante + reflujo (esclerodermia) + ingresos repetidos por obstrucción sin tapón en la TC"])
case(D,T+" caso","Caso · Hombre de 84 años con síndrome de Ogilvie, en su primer día de tratamiento conservador. De repente: dolor intenso, abdomen en TABLA, 80/45 mmHg y AIRE LIBRE en la radiografía. ¿Actitud?",
 ["A) Pasar al siguiente escalón: neostigmina","B) Cirugía urgente","C) Colonoscopia descompresiva urgente","D) Ampliar los sueros y repetir la radiografía en 6 horas"],
 "B) CIRUGÍA URGENTE: perforación con shock.",
 ["Grave = se salta la escalera, esté en el escalón que esté","A) y C) contraindicadas con perforación","D) esperar con shock y aire libre es dejarlo morir"])
c2(D,T,"Detección rápida · Obstrucción FUNCIONAL: ¿qué pista del enunciado lleva a cada una de las 3?",
 "Recién operado del ABDOMEN + gas en el recto → ÍLEO PARALÍTICO. Anciano ingresado tras CADERA o INFARTO + colon enorme sin stop → OGILVIE. ESCLERODERMIA + ataques repetidos sin tapón → PSEUDOOBSTRUCCIÓN CRÓNICA.",
 ["En las 3 los ruidos están ausentes desde el inicio: no hay tapón contra el que luchar"],img=["DG_T43_cuadro_resumen.png"])
# ---- RESERVA
case(D,R+" caso","Caso · Hombre de 64 años, 4.º día tras una gastrectomía abierta. Náuseas, distensión, no expulsa gases. Afebril, abdomen blando y sin ruidos. K 2,9 mEq/l; leucocitos y PCR normales. Radiografía: delgado y colon dilatados, CON gas en el recto. ¿Qué haces?",
 ["A) Laparotomía urgente para buscar una brida o una hernia interna","B) Reponer potasio, con sonda, dieta absoluta y sueros","C) Neostigmina intravenosa","D) Colonoscopia descompresiva"],
 "B) REPONER POTASIO + sonda, dieta y sueros.",["A) se descarta: sin alarma ni stop","C) y D) son escalones del Ogilvie"])
case(D,R+" caso","Caso · Hombre de 82 años con demencia, con quetiapina y amitriptilina, operado de CADERA hace 4 días. Colon entero dilatado en la TC, ciego de 9 cm, SIN punto de obstrucción. Estable. ¿Primer tratamiento?",
 ["A) Colectomía subtotal urgente, por el riesgo de perforación del ciego","B) Stent en el sigma","C) Sonda, dieta absoluta, sueros y retirar los fármacos anticolinérgicos","D) Colonoscopia descompresiva"],
 "C) CONSERVADOR + RETIRAR ANTICOLINÉRGICOS.",["A) último escalón · B) no hay tumor · D) tercer escalón"])
case(D,R+" caso","Caso · Mujer de 79 años con Ogilvie que no respondió ni al tratamiento conservador ni a la neostigmina. Ciego de 11 cm, estable, sin peritonismo. ¿Qué haces?",
 ["A) Otra semana de tratamiento conservador","B) Colocar un stent","C) Laxantes osmóticos","D) Colonoscopia descompresiva"],
 "D) COLONOSCOPIA DESCOMPRESIVA (3.er escalón).",["A) con ciego > 10 cm hay riesgo de perforar","B) no hay estenosis","C) empeoran la distensión"])
c2(D,R,"¿Por qué la NEOSTIGMINA necesita monitorización cardiaca en el Ogilvie?",
 "Porque AUMENTA LA ACETILCOLINA: el colon empuja, pero el corazón puede FRENARSE (BRADICARDIA).",
 ["Es un inhibidor de la acetilcolinesterasa: la acetilcolina dura más","Antídoto si da bradicardia: atropina"])
save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cards_DG_T43_B3.json'))
a=[c for c in cards if 'reserva' not in c[2]];print(len(cards),'total',len(a),'activas')
