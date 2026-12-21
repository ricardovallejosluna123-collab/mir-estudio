# -*- coding: utf-8 -*-
# DG T12 B3 (20 dic noche): hepatocarcinoma, estadios y tratamiento. 7 activas + «reserva»
import sys,os; RAIZ=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"TC":"tomografía computarizada","RM":"resonancia magnética","CHC":"carcinoma hepatocelular o hepatocarcinoma","VHB":"virus de la hepatitis B","AFP":"alfafetoproteína (normal < 10 ng/ml)","BCLC":"Barcelona Clinic Liver Cancer, estadios 0, A, B, C y D","ECOG":"estado general, de 0 (normal) a 4 (encamado)","TACE":"quimioembolización transarterial","VEGF":"factor que hace crecer vasos nuevos","Child":"nota de la función del hígado: A buena, C mala"})
D="MIR::Digestivo::(Top 10) T12 Abscesos y tumores hepaticos::B3 Hepatocarcinoma, estadios y tratamiento"
T="DG_T12 B3"; R=T+" reserva"
case(D,T+" caso fallada repe","Caso (MIR 2023 #131, reescrita) · Varón de 58 años con cirrosis compensada (Child-Pugh A) por hígado graso. Tiene 4 lesiones hepáticas, una de 6 cm, que captan en fase arterial y se lavan en la venosa, con INVASIÓN DE LA VENA PORTA. Sin ascitis ni metástasis. ¿Cuál es el mejor tratamiento de los siguientes?",
 ["A) Quimioembolización transarterial","B) Trasplante hepático","C) Sorafenib","D) Ablación con radiofrecuencia"],
 "C) SORAFENIB: la PORTA INVADIDA lo hace estadio C → tratamiento SISTÉMICO.",
 ["Paso a paso: Child A → se puede tratar; 4 lesiones y una de 6 cm → fuera de Milán (parecía un B); pero la porta está invadida → es un C","De 1.ª línea sería atezolizumab + bevacizumab; como no está, SORAFENIB","A) se descarta (tu respuesta): la TACE está PROHIBIDA con la porta invadida; el hígado se quedaría sin sangre","B) se descarta: no cumple Milán y hay invasión vascular","D) se descarta: es para tumores pequeños de estadio 0 o A"],
 img=["DG_T12_escalera_BCLC.png"],pista="Porta invadida = nunca TACE → sistémico.")
case(D,T+" caso fallada","Caso · Varón de 72 años con cirrosis Child-Pugh C, no candidato a trasplante por insuficiencia respiratoria grave. ECOG 3. Se le descubre un hepatocarcinoma ÚNICO de 2,5 cm. ¿Cuál es la actitud más adecuada?",
 ["A) Tratamiento sintomático","B) Ablación, porque es un tumor único y pequeño","C) Quimioembolización transarterial","D) Sorafenib a mitad de dosis"],
 "A) TRATAMIENTO SINTOMÁTICO: es un estadio D.",
 ["Paso a paso: primero el PACIENTE (ECOG 3 → ya es D), luego el HÍGADO (Child C no trasplantable → también D); el tumor ya da igual","Estadio D = Child C NO trasplantable o ECOG 3-4; supervivencia < 3 meses","B) se descarta (tu respuesta): el tumor es pequeño, pero lo que manda es el hígado y el estado general","C) se descarta: la TACE necesita Child A o B","D) se descarta: el sorafenib necesita Child A y buen estado general"],
 pista="Lee en este orden: ECOG y Child → porta y metástasis → número y tamaño.")
c2(D,T+" repe","FLUJOGRAMA y detección rápida · HEPATOCARCINOMA: ¿en qué ORDEN miras los datos del caso? Di cómo es y qué tratamiento lleva cada estadio BCLC (0, A, B, C y D). (MIR 12, 2)",
 "1) ECOG y Child: ¿es un D? 2) PORTA, ganglios o METÁSTASIS: ¿es un C? 3) NÚMERO y TAMAÑO: 0, A o B.",
 ["0: ÚNICO < 2 CM. Si no es candidato a trasplante → ABLACIÓN","A: ÚNICO, o hasta 3 de < 3 CM → RESECCIÓN, TRASPLANTE o ABLACIÓN","B: se pasa de MILÁN con la PORTA LIBRE → TACE. Si es difuso, infiltrativo o muy extenso → SISTÉMICO","C: PORTA invadida, GANGLIOS o METÁSTASIS (basta UNA) → SISTÉMICO","D: Child C NO trasplantable o ECOG 3-4 → SOLO SÍNTOMAS","Solo 0 y A se curan (70 % a los 5 años); el B es el que más se diagnostica"],
 img=["DG_T12_escalera_BCLC.png","DG_T12_fig4_BCLC_tratamiento.png"])
c2(D,T+" duda repe","HEPATOCARCINOMA · ¿Cuáles son los criterios de MILÁN y para QUÉ tratamiento sirven? ¿Qué 3 condiciones hacen falta para la RESECCIÓN? Un paciente con 2 nódulos de 2 y 2,5 cm, varices y ascitis, ¿se reseca o se trasplanta? (MIR 12, 2; 18, 84)",
 "MILÁN: decide el TRASPLANTE. RESECCIÓN: ÚNICO + BILIRRUBINA NORMAL + SIN HIPERTENSIÓN PORTAL. EL PACIENTE: se TRASPLANTA.",
 ["Milán: 1 SOLO tumor de < 5 CM, o HASTA 3 (es decir, 2 o 3) TODOS de < 3 CM, sin invasión vascular ni metástasis","Tu duda: sí, pueden ser menos de 3; con 2 nódulos, cada uno debe medir < 3 cm","Por qué no se reseca: tiene 2 tumores e hipertensión portal (varices, ascitis); el hígado que queda no aguantaría","Resección: no hay tamaño máximo si queda hígado suficiente; contraindicada con gradiente portal > 10 mmHg (normal ≤ 5)"],
 mnemo="«1-5, 3-3»: 1 de 5 o 3 de 3.")
c2(D,T+" fallada","TACE (quimioembolización transarterial) en el hepatocarcinoma: ¿CÓMO se hace, para QUÉ ESTADIO es, cura o frena, y por qué está PROHIBIDA si hay TROMBOSIS PORTAL?",
 "CÓMO: catéter por la ARTERIA del tumor, se suelta QUIMIOTERAPIA y después se TAPA esa arteria. ESTADIO: B, con Child A o B. OBJETIVO: FRENAR, no cura. TROMBOSIS PORTAL: el hígado se quedaría SIN NINGUNA SANGRE.",
 ["Por qué funciona: el tumor vive de la ARTERIA; el hígado sano sobrevive gracias a la PORTA","Otras contraindicaciones: cirrosis descompensada, ascitis refractaria y filtrado < 30 ml/min (lleva contraste)","También sirve de puente si la espera del trasplante pasa de 6 meses","Alternativa con invasión vascular y sin metástasis: RADIOEMBOLIZACIÓN con itrio-90"])
c2(D,T+" fallada repe","HEPATOCARCINOMA avanzado (estadio C, Child A): ¿cuál es la 1.ª LÍNEA sistémica, cómo actúa cada fármaco y cuál eliges si NO ESTÁ entre las opciones? (MIR 23, 131; 17, 79; 12, 38)",
 "1.ª LÍNEA: ATEZOLIZUMAB + BEVACIZUMAB. SI NO ESTÁ: SORAFENIB.",
 ["Atezolizumab: INMUNOTERAPIA (anti-PDL1); quita el freno a los LINFOCITOS para que ataquen al tumor","Bevacizumab: ANTI-VEGF; el tumor no puede hacer vasos nuevos","Sorafenib: inhibidor de TIROSINA QUINASA, en pastillas","Otra 1.ª línea: durvalumab + tremelimumab","Tras fallar sorafenib: regorafenib, cabozantinib o RAMUCIRUMAB si AFP > 400"],
 pista="En 2017 y 2023 la respuesta fue SORAFENIB porque la inmunoterapia no estaba.")
c2(D,T+" duda repe","Nódulo hepático de > 1 CM que BRILLA en arterial y se LAVA en venosa: ¿qué haces si el paciente tiene CIRROSIS y qué haces si NO la tiene? ¿Cuándo pides el ESTUDIO DE EXTENSIÓN?",
 "CON CIRROSIS: ya es CHC, SIN BIOPSIA. SIN CIRROSIS: BIOPSIA siempre. EXTENSIÓN: solo con el diagnóstico YA HECHO.",
 ["Por qué: en un cirrótico casi todo lo que brilla y se lava es CHC; sin cirrosis, otros tumores pueden imitarlo","Tu duda 1: cirrótica con nódulo que crece de 8 a 14 mm → TC o RM (pasa de 1 cm), no biopsia directa","Tu duda 2: hepatitis B sin cirrosis, imagen típica y AFP 380 → BIOPSIA; la AFP no confirma y la extensión va después","En el cirrótico solo se biopsia si TC y RM quedan dudosas"],
 img=["DG_T12_fig3_algoritmo_diagnostico_CHC.png"],pista="Pregúntate: ¿ya tengo el diagnóstico?")
# ---- RESERVA
c2(D,R,"ABLACIÓN por radiofrecuencia del hepatocarcinoma: qué es, para quién y en qué 4 situaciones NO se hace.",
 "QUÉ ES: quemar el tumor con una AGUJA guiada por ecografía. PARA QUIÉN: estadio 0 o A que NO se puede operar ni trasplantar. NO: pegado a la VESÍCULA, SUBCAPSULAR, COAGULOPATÍA grave o ASCITIS refractaria.",
 ["Subcapsular: riesgo de hemoperitoneo","En tumores de < 2 cm va igual de bien que la cirugía"])
c2(D,R,"TRASPLANTE en el hepatocarcinoma: cuándo se elige, qué haces si la ESPERA pasa de 6 meses, qué es el DOWNSTAGING y qué son los criterios «UP TO SEVEN».",
 "CUÁNDO: cumple MILÁN + NO se puede resecar + sin contraindicaciones. ESPERA > 6 MESES: TACE o RADIOFRECUENCIA. DOWNSTAGING: achicar el tumor hasta que entre en Milán y entonces trasplantar. UP TO SEVEN: tamaño del mayor en cm + número de nódulos ≤ 7.",
 ["Ventaja: quita el tumor Y la cirrosis; tras la resección, hasta el 70 % tiene tumores nuevos a los 5 años","AFP > 1.000: contraindicación en algunos centros"])
c2(D,R,"Efectos adversos del tratamiento sistémico del hepatocarcinoma: ANTI-VEGF, INMUNOTERAPIA e INHIBIDORES DE TIROSINA QUINASA. ¿Qué significa que aparezca un síndrome MANO-PIE con sorafenib?",
 "ANTI-VEGF: hipertensión, SANGRADO y trombosis. INMUNOTERAPIA: inflamación AUTOINMUNE (neumonitis, nefritis). TIROSINA QUINASA: DIARREA, MANO-PIE e hipertensión. MANO-PIE: se asocia a BUENA RESPUESTA.",
 ["Anti-VEGF: bevacizumab, ramucirumab","Inmunoterapia: atezolizumab, durvalumab, tremelimumab","Tirosina quinasa: sorafenib, lenvatinib, regorafenib, cabozantinib","Mano-pie: enrojecimiento, dolor y descamación en palmas y plantas, sin fiebre; no es alergia ni progresión"])
c2(D,R,"CUADRO RESUMEN del T12 · Di el DATO LLAVE y QUÉ HACES en: absceso hepático, hemangioma, adenoma, hiperplasia nodular focal, metástasis y hepatocarcinoma.",
 "ABSCESO: fiebre → DRENAJE + ANTIBIÓTICO. HEMANGIOMA: se rellena → NADA. ADENOMA: anticonceptivos → SUSPENDER; varón, OPERAR. HIPERPLASIA: cicatriz central → NADA. METÁSTASIS: el maligno más frecuente → PALIATIVO, salvo colorrectal, germinal y melanoma coroideo. HEPATOCARCINOMA: cirrosis, brilla y se lava → según BCLC.",
 [],img=["DG_T12_cuadro_resumen.png"])
case(D,R+" caso sorpresa","Caso (MIR 2018 #84, reescrita) · Varón de 67 años con cirrosis alcohólica, Child-Pugh A y SIN hipertensión portal. Hepatocarcinoma ÚNICO de 3 cm en el segmento 3. Función hepática normal, sin metástasis. ¿Tratamiento más indicado?",
 ["A) Resección hepática","B) Trasplante hepático","C) Inyección percutánea de etanol","D) Quimioembolización transarterial"],
 "A) RESECCIÓN HEPÁTICA.",
 ["Cumple las 3: único + bilirrubina normal + sin hipertensión portal","B) se descarta: cumple Milán, pero si se puede resecar, se reseca (no hay lista de espera)","C) se descarta: la ablación es para quien no se puede operar ni trasplantar","D) se descarta: es para el estadio B"])
case(D,R+" caso sorpresa repe","Caso (MIR 2017 #79, reescrita) · Varón de 57 años con cirrosis alcohólica, abstinente, Child-Pugh A, ECOG 1 y varices esofágicas grado II. Hepatocarcinoma de 8 cm en el lóbulo derecho con TROMBOSIS de la rama portal vecina. ¿Tratamiento más indicado?",
 ["A) Trasplante hepático","B) Resección quirúrgica","C) Quimioembolización con microesferas","D) Sorafenib"],
 "D) SORAFENIB: porta afectada = estadio C.",
 ["A) se descarta: 8 cm e invasión vascular, fuera de Milán","B) se descarta: tiene varices, es decir, hipertensión portal","C) se descarta: prohibida con trombosis portal"])
save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cards_DG_T12_B3.json'))
a=[c for c in cards if 'reserva' not in c[2]];print(len(cards),'total',len(a),'activas')
im=set(re.findall(r'src="([^"]+)"',' '.join(c[0]+c[1] for c in cards)));print('faltan',[i for i in im if not os.path.exists(RAIZ+'/media/'+i)])
