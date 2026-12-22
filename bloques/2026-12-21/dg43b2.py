# -*- coding: utf-8 -*-
# DG T43 B2 (21 dic, corregido 19:42): manejo de la obstrucción. Casos 6/7 (11 en duda B o C), teóricas 6/7 (3 a medias). 7 activas + reserva.
import sys,os; RAIZ=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"TC":"tomografía computarizada","SNG":"sonda nasogástrica","AMS":"arteria mesentérica superior","PCR":"proteína C reactiva (normal < 5 mg/l)"})
D="MIR::Digestivo::(Top 13) T43 Obstruccion intestinal::B2 Manejo en delgado y colon"
T="DG_T43 B2"; R=T+" reserva"
case(D,T+" caso duda","Caso · Mujer de 55 años con dos laparotomías previas. Obstrucción de intestino DELGADO de 30 horas, con dolor CONTINUO, 38,8 °C, DEFENSA abdominal, leucocitos 22.000/mm³ (normal 4.000-11.000) y PCR 260 mg/l (normal < 5). ¿Qué haces?",
 ["A) Sonda y sueros, y Gastrografin a las 24 horas","B) Antibiótico y reevaluar a las 48 horas","C) TC abdominal de entrada y cirugía urgente","D) Tránsito intestinal con bario"],
 "C) TC DE ENTRADA Y CIRUGÍA URGENTE: hay signos de alarma.",
 ["Paso a paso: delgado → ¿alarma? SÍ (fiebre, dolor continuo, defensa, leucocitos y PCR muy altos) → probable isquemia","A) se descarta: el reloj de 24-48 h es SOLO para el que NO tiene alarma","B) se descarta (tu duda): esperar 48 h con isquemia = necrosis y perforación","D) se descarta: el bario está prohibido si puede haber perforación"],
 pista="Delgado CON alarma → no hay reloj: TC y quirófano.")
c2(D,T+" fallada","Obstrucción de intestino DELGADO: ¿cuándo pides una TC DE ENTRADA, sin esperar?",
 "Cuando hay SIGNOS DE ALARMA (sospecha de isquemia o estrangulación).",
 ["Alarma: fiebre, dolor continuo e intenso, defensa o Blumberg, abdomen en tabla, leucocitos y PCR muy altos, aire libre","Sin alarma: conservador y TC solo si a las 48 h no mejora","Colon: TC urgente SIEMPRE, haya alarma o no","Tu duda: no se pide por sospechar un cáncer (eso es el colon), sino por sospechar que el intestino se está muriendo"])
c2(D,T,"Obstrucción de intestino DELGADO SIN alarma: ¿qué haces de entrada, a las 24 horas y a las 48 horas si no mejora?",
 "ENTRADA: DIETA ABSOLUTA + SNG + SUEROS. 24 h: GASTROGRAFIN por la SNG. 48 h: TC y probable CIRUGÍA.",
 ["SNG: descomprime, evita el vómito y la broncoaspiración","Gastrografin: contraste que arrastra agua y empuja; si llega al colon, suele resolverse","Trampa del MIR: TC urgente o laparotomía en un paciente estable, operado y sin alarma → NO"],
 mnemo="«24 Gastro, 48 Quiro».",img=["DG_T43_flujo_manejo_propio.png"])
case(D,T+" caso repe","Caso (MIR 13, 47 y 11, 2) · Mujer de 63 años, operada de apendicitis perforada a los 30. 18 horas con vómitos, dolor cólico y distensión, sin expulsar gases. Afebril, 128/76 mmHg, abdomen blando y ruidos metálicos. Sin hernias. Leucocitos 11.800/mm³ (normal 4.000-11.000) y PCR 6 mg/l (normal < 5). Radiografía: asas centrales dilatadas, sin gas en el recto. ¿Siguiente paso?",
 ["A) TC abdominal urgente","B) Laparotomía para cortar las bridas","C) Colonoscopia descompresiva","D) Sonda nasogástrica, dieta absoluta y sueroterapia"],
 "D) SONDA, DIETA ABSOLUTA Y SUEROS.",
 ["Delgado + operada (bridas) + sin alarma → conservador","Ojo: 11.800 leucocitos y PCR 6 son de la deshidratación, NO son alarma","A) se descarta: la TC no es urgente en delgado sin alarma","B) se descarta: cirugía solo con alarma o si falla a las 48 h","C) se descarta: es de Ogilvie, en el colon"])
c2(D,T+" repe","Obstrucción de COLON: ¿por qué la TC es urgente SIEMPRE? Si es un cáncer, ¿qué 2 opciones hay y dónde se usa más el stent?",
 "Porque la causa n.º 1 es el CÁNCER. Opciones: STENT y cirugía programada después, o CIRUGÍA directa con márgenes. Stent: COLON DESCENDENTE y SIGMA.",
 ["Esperar = perforación, peritonitis y diseminación","El stent convierte una cirugía urgente en programada","Trampa: «esperar 48 h» en un colon dilatado → eso solo vale para el delgado","Si ves dilatados colon y delgado, «el colon manda»"])
c2(D,T,"Obstrucción por HERNIA: ¿qué 2 opciones tienes?",
 "SE REDUCE → reducirla y operarla de forma PROGRAMADA. NO se reduce o hay sufrimiento → CIRUGÍA URGENTE.",
 ["Por eso, en una obstrucción de delgado sin cirugías previas, lo primero es mirar las INGLES"])
case(D,T+" caso repe","Caso (MIR 2021 #159, reescrita) · Mujer de 21 años que ha perdido 14 kg en 3 meses. Vómitos con BILIS después de las comidas, que mejoran tumbada BOCA ABAJO. La TC muestra la 3.ª porción del duodeno comprimida entre la aorta y la AMS. Tras 2 meses de soporte nutricional sigue igual. ¿Cirugía de elección?",
 ["A) Bypass de la arteria mesentérica superior","B) Duodenoyeyunostomía","C) Sección del ligamento de Treitz","D) Cambio de posición del duodeno"],
 "B) DUODENOYEYUNOSTOMÍA: síndrome de WILKIE.",
 ["Wilkie: al perder la grasa, la AMS pisa la 3.ª porción del duodeno contra la aorta","1.º recuperar peso; si falla, se salta la zona pisada uniendo duodeno y yeyuno","A) se descarta: la arteria está sana","C) y D) existen, pero no son de elección"],img=["DG_T43_wilkie.png"])
# ---- RESERVA
case(D,R+" caso","Caso · Hombre de 70 años con obstrucción de delgado, sonda y sueros desde hace 50 horas. Recibió Gastrografin ayer y el contraste NO ha llegado al colon. Sigue distendido, sin fiebre. ¿Actitud?",
 ["A) Repetir el Gastrografin y esperar otras 48 horas","B) TC abdominal, y probablemente cirugía","C) Colonoscopia para colocar un stent","D) Alta con dieta blanda y control en consulta"],
 "B) TC Y PROBABLE CIRUGÍA: pasaron las 48 h y falló el Gastrografin.",
 ["A) se descarta: alargar = riesgo de isquemia","C) se descarta: el stent es para el tumor de colon izquierdo","D) se descarta: sigue obstruido"])
case(D,R+" caso","Caso · Hombre de 71 años sin cirugías, con estreñimiento progresivo de 2 meses. 3 días sin expulsar gases, mucha distensión, afebril, sin peritonismo. Radiografía: marco cólico dilatado hasta el sigma y algunas asas de delgado dilatadas. Además de sonda, dieta y sueros, ¿siguiente paso?",
 ["A) TC abdominal urgente","B) Esperar 48 horas, porque no hay signos de alarma","C) Gastrografin a las 24 horas","D) Laparotomía exploradora sin más pruebas"],
 "A) TC URGENTE: colon dilatado.",
 ["El delgado dilatado indica válvula ileocecal incompetente: «el colon manda»","B) y C) son reglas del delgado","D) se descarta: primero saber dónde y qué es"])
case(D,R+" caso","Caso · Tumor estenosante de sigma, sin perforación, ciego de 8 cm (normal ≤ 9), sin metástasis, paciente estable. ¿Qué estrategia evita una cirugía urgente?",
 ["A) Radioterapia sobre el sigma","B) Neostigmina intravenosa","C) Colostomía definitiva sin resecar el tumor","D) Stent en el sigma y cirugía programada después"],
 "D) STENT PUENTE y cirugía programada.",
 ["A) se descarta: no desobstruye en urgencias","B) se descarta: la neostigmina es para obstrucciones funcionales; con un tapón mecánico puede perforar","C) se descarta: deja un tumor que se puede resecar"])
c2(D,R,"Síndrome de WILKIE: ¿qué se comprime, entre qué 2 arterias, a quién le pasa y cuál es la clínica?",
 "3.ª PORCIÓN DEL DUODENO entre la AORTA (detrás) y la AMS (delante), en quien ha ADELGAZADO mucho y rápido.",
 ["Clínica: obstrucción alta, vómitos con bilis tras comer, mejora tumbado BOCA ABAJO","Tratamiento: recuperar peso; si falla, duodenoyeyunostomía"],img=["DG_T43_wilkie.png"])
save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cards_DG_T43_B2.json'))
a=[c for c in cards if 'reserva' not in c[2]];print(len(cards),'total',len(a),'activas')
