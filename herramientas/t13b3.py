# -*- coding: utf-8 -*-
from lib import *
D="MIR::Cardiologia::(Top 09) T13 Cardiopatias congenitas::B3 Coartacion y TGV"
S=[("PGE1","prostaglandina E1: mantiene ABIERTO el ductus"),("VI / VD","ventrículo izquierdo / derecho")]
card(D,"B3","Coartación de aorta: ¿dónde está el estrechamiento, qué partes del cuerpo reciben bien la sangre y cuáles no?",
"En el ISTMO AÓRTICO, DISTAL a la SUBCLAVIA IZQUIERDA. Brazos y cabeza reciben bien la sangre (salen antes); las PIERNAS reciben poca.",
"",None,None,None,[],[],[])
card(D,"B3","Coartación preductal vs posductal: edad, gravedad y clínica de cada una.",
"PREDUCTAL (infantil): GRAVE, neonatal: ICC y bajo gasto → SHOCK al cerrarse el ductus. POSDUCTAL (adulta): la MÁS FRECUENTE y leve; debuta en la adolescencia o en la edad adulta como HTA EN LOS BRAZOS (cefalea, epistaxis) ± claudicación o frialdad en las piernas.",
"",None,None,None,[],[],[("ICC","insuficiencia cardiaca congestiva"),("HTA","hipertensión arterial")])
card(D,"B3","Coartación: ¿con qué anomalías se asocia (la más frecuente) y con qué síndrome?",
"VÁLVULA AÓRTICA BICÚSPIDE (la más frecuente), CIV, estenosis aórtica y SÍNDROME DE TURNER.",
"","Niña con Turner + HTA en los brazos → buscar coartación con ecocardiograma.",None,None,[],[],[("CIV","comunicación interventricular")])
card(D,"B3","Coartación preductal crítica: ¿por qué entra en shock al cerrarse el ductus y cuál es el primer tratamiento?",
"Porque la sangre que llega a la mitad inferior del cuerpo DEPENDE DEL DUCTUS. Primer tratamiento: perfusión de PGE1 para mantener el ductus abierto hasta la cirugía (MIR 25, 105).",
"",
"Neonato en shock por coartación → PGE1 (no ibuprofeno, que cerraría el ductus).",None,"«PGE1 = Para Guardar Abierto».",[],[],S)
card(D,"B3","Coartación: hallazgo CLAVE de la exploración (con la cifra) y qué es la circulación colateral.",
"PULSOS FEMORALES AUSENTES o muy DÉBILES frente a los radiales, con una DIFERENCIA de presión brazos-piernas > 20 mmHg (MIR). Colaterales: anastomosis MAMARIAS-INTERCOSTALES que «saltan» el estrechamiento; se palpan en el tórax, la axila y la zona interescapular.",
"Auscultación: soplo mesosistólico aórtico (continuo si es severa). Suele descubrirse al estudiar una HTA en un adulto joven (MIR).",
"Trampa: en el DAP con Eisenmenger la diferencia brazos-piernas es de COLOR; en la coartación, de PRESIÓN y pulsos.",
"Adulto joven con HTA + pulsos femorales débiles = coartación.",None,["CD_T13_fig6_RM_coartacion.jpg"],[],[("DAP","ductus arterioso persistente")])
card(D,"B3","Coartación: 2 signos de la radiografía y el ECG en el adulto y en el neonato.",
"Rx: SIGNO DE ROESLER (muescas en el borde INFERIOR de las costillas por las intercostales dilatadas) y SIGNO DEL «3» (casi patognomónico) + aorta ascendente dilatada. ECG: adulto → sobrecarga del VI con eje izquierdo; neonato (preductal) → sobrecarga del VD.",
"Diagnóstico de elección: ecocardiograma; TC, RM o cateterismo para planificar.",
None,"Muescas costales = Roesler = coartación.",None,["CD_T13_fig5_muescas_costales.jpg"],[],S)
card(D,"B3","Tratamiento de la coartación: neonato, neonato en shock, recoartación y resto de pacientes (indicaciones).",
"Neonatos: CIRUGÍA (MIR); si hay shock (preductal crítica), primero PGE1. Recoartación: ANGIOPLASTIA con balón ± STENT. Resto: STENT por cateterismo o cirugía si hay SÍNTOMAS o un GRADIENTE > 20 mmHg.",
"",None,None,None,[],[],S)
card(D,"B3","Transposición de grandes vasos (TGV): frecuencia, anatomía y por qué solo es viable con comunicaciones.",
"Cardiopatía CIANÓTICA más frecuente del RECIÉN NACIDO (MIR 24, 119). AORTA del VD y PULMONAR del VI → dos circuitos paralelos cerrados. Solo es viable si hay MEZCLA de sangre: CIA, DAP o CIV.",
"Sinónimo: transposición de grandes ARTERIAS (TGA). Sin tratamiento, la mortalidad es muy alta.",
None,None,None,[],[],S+[("CIA / CIV / DAP","comunicación interauricular / interventricular / ductus arterioso persistente")])
card(D,"B3","TGV: exploración, ECG y radiografía típica.",
"CIANOSIS DESDE EL NACIMIENTO que empeora mucho al cerrarse el ductus; ECG con sobrecarga del VD; Rx con PLÉTORA pulmonar + «HUEVO COLGANDO DE UN HILO» (corazón ovalado, pedículo estrecho por la superposición de los grandes vasos). Diagnóstico: ecocardiograma.",
"El test de hiperoxia no sube la PaO₂ por encima de 100 mmHg.",
"RN azul desde el nacimiento + «huevo» = TGV. Fallot = «zueco» y cianosis en la lactancia.",
"RN cianótico + huevo en la Rx = TGV.",None,[],[],S)
card(D,"B3","TGV: tratamiento en 2 tiempos (técnicas y plazo de la cirugía).",
"1) Asegurar la MEZCLA: PGE1 (MIR) para mantener el ductus + ATRIOSEPTOSTOMÍA DE RASHKIND (un catéter-balón rasga el tabique interauricular y agranda la CIA). 2) Cirugía de JATENE (switch ARTERIAL) ANTES DE LAS 3 SEMANAS, con reimplante de las coronarias.",
"Mustard y Senning (switch AURICULAR) están en desuso: dejan el VD como ventrículo sistémico → fracaso ventricular y arritmias.",
"TGV → PGE1 + Rashkind → Jatene (< 3 semanas).",None,"«Jatene antes de las 3 semanas».",[],[],S)
card(D,"B3","PGE1 vs ibuprofeno en cardiopatías congénitas: ¿qué hace cada uno con el ductus y cuándo se usa?",
"PGE1 MANTIENE ABIERTO el ductus: coartación preductal crítica y TGV (y cardiopatías dependientes del ductus). IBUPROFENO lo CIERRA: DAP del prematuro.",
"El ductus se mantiene abierto por las prostaglandinas; los AINE bloquean su síntesis.",None,None,"«PGE1 = Para Guardar Abierto».",[],[],S+[("AINE","antiinflamatorios no esteroideos")])
# casos
card(D,"B3 caso MIR","Neonato de 10 días con rechazo de las tomas e hipotonía; coartación de aorta preductal crítica que evoluciona a shock cardiogénico. ¿Primer tratamiento?<br>A) Prostaglandinas en perfusión<br>B) Ibuprofeno<br>C) Cirugía emergente<br>D) Rashkind",
"A) Perfusión continua de prostaglandinas (PGE1).",
"Reabrir el ductus devuelve el flujo a la mitad inferior del cuerpo hasta la cirugía. B cerraría el ductus. D es para la TGV.",None,None,None,[],[],S)
card(D,"B3 caso MIR","RN a término cianótico, pO₂ 30 mmHg, hipertrofia del VD e imagen «de huevo» en la Rx. ¿Diagnóstico?<br>A) Transposición de grandes arterias<br>B) DAP<br>C) Tetralogía de Fallot<br>D) Ebstein",
"A) Transposición de grandes arterias (= TGV).",
"«Transposición de grandes arterias» y «transposición de grandes vasos» son lo mismo. El DAP es acianótico (shunt I→D). El Fallot da cianosis en la lactancia y un corazón «en zueco», no al nacer con «huevo».",
"Cuidado con los sinónimos: TGA = TGV.",None,None,[],[],S)
card(D,"B3 caso","Varón de 24 años con HTA en el brazo, pulsos femorales débiles y retrasados respecto a los radiales y muescas en el borde inferior de las costillas. ¿Diagnóstico?<br>A) HTA esencial<br>B) Coartación de aorta<br>C) Feocromocitoma<br>D) Estenosis de la arteria renal",
"B) Coartación de aorta (posductal).","Retraso radio-femoral + signo de Roesler.",None,None,None,["CD_T13_fig5_muescas_costales.jpg"],[],[])
save('cards_t13b3.json'); print(len(cards))
