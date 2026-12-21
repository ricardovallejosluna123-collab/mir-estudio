# -*- coding: utf-8 -*-
# DG T43 B1 (20 dic noche): obstrucción intestinal. 7 activas + «reserva»
import sys,os; RAIZ=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"TC":"tomografía computarizada","RHA":"ruidos hidroaéreos","PCR":"proteína C reactiva (normal < 5 mg/l)","CPRE":"colangiopancreatografía retrógrada endoscópica"})
D="MIR::Digestivo::(Top 13) T43 Obstruccion intestinal::B1 Concepto, causas, gravedad y localizacion"
T="DG_T43 B1"; R=T+" reserva"
case(D,T+" caso fallada repaso_imagen","Caso (MIR 2025 #18, reescrita) · Mujer de 90 años con hipotensión, vómitos oscuros y dolor abdominal, sin cirugías ni endoscopias previas. Se le hace la TC de la imagen. ¿Cuál es la interpretación más probable?",
 ["A) Aerobilia: lo más probable es una colangitis","B) Aerobilia y gas en la pared del estómago: hay una fístula biliar","C) Gas en el sistema portal: indica mal pronóstico","D) Hallazgo sin importancia clínica a esta edad"],
 "C) GAS PORTAL: mal pronóstico.",
 ["Cómo leer la imagen: el gas es NEGRO; en el hígado llega casi al BORDE → porta; la línea negra del estómago está DENTRO DE LA PARED → neumatosis; estómago enorme con nivel → obstruido","Cascada: presión → isquemia → traslocación → neumatosis → gas portal","A) se descarta: la aerobilia es CENTRAL, junto al hilio; no hay fiebre ni ictericia","B) se descarta (tu respuesta): acertaste el gas en la pared, pero el del hígado llega al borde, no es biliar","D) se descarta: con hipotensión y dolor, es grave"],
 fimg=["DG_T43_MIR2025_18_TC.png"],img=["DG_T43_MIR2025_18_anotada.png"],pista="Gas al BORDE del hígado = porta. Gas en el CENTRO = vía biliar.")
case(D,T+" caso fallada repaso_imagen repe","Caso (MIR 2024 #9, reescrita) · Hombre de 72 años operado hace 3 meses de un carcinoma de la cavidad oral, en quimioterapia y con sonda de gastrostomía. 3 días con dolor, distensión, intolerancia oral y sin deposiciones. TC en la imagen. ¿Diagnóstico más probable?",
 ["A) Obstrucción por carcinomatosis peritoneal","B) Obstrucción por una neoplasia estenosante del colon descendente","C) Obstrucción por migración de la sonda de gastrostomía","D) Obstrucción funcional por fármacos"],
 "B) NEOPLASIA ESTENOSANTE DEL COLON DESCENDENTE.",
 ["Cómo leer la imagen: 1) paciente de frente, R = su derecha; 2) mira los bordes: colon derecho e izquierdo muy anchos; 3) sigue el colon hasta donde se corta de golpe, en el lado izquierdo = STOP","El delgado también está dilatado: la válvula ileocecal es INCOMPETENTE","A) se descarta: un carcinoma de boca casi nunca da carcinomatosis peritoneal","C) se descarta: tendría que pasar el píloro y la válvula ileocecal","D) se descarta: en la funcional no hay stop"],
 fimg=["DG_T43_MIR2024_9_TC.png"],img=["DG_T43_MIR2024_9_anotada.png"],pista="«El colon manda»: si el colon está dilatado, la causa n.º 1 es el cáncer.")
case(D,T+" caso fallada","Caso · Mujer de 86 años con demencia, en una residencia y con PAÑAL. NUNCA operada. 2 días con vómitos y distensión. Radiografía: asas de INTESTINO DELGADO dilatadas, sin gas en el recto. Afebril, solo hemoconcentración. ¿Qué parte de la exploración tiene más probabilidades de mostrar la causa?",
 ["A) La palpación del hipocondrio derecho, buscando el signo de Murphy","B) La exploración de las regiones inguinales","C) La auscultación de soplos abdominales","D) La percusión del hígado, buscando pérdida de matidez"],
 "B) MIRAR LAS INGLES: buscas una HERNIA.",
 ["Paso a paso: delgado → bridas > hernias > tumores; nunca operada → no bridas → HERNIA","A) se descarta (tu duda): Murphy busca colecistitis, con fiebre y dolor localizado","C) se descarta: busca un problema arterial","D) se descarta (tu duda): busca aire libre por perforación; no tiene signos de alarma","Además, siempre TACTO RECTAL: tumor de recto o fecaloma"],
 pista="Obstrucción de delgado sin cirugías previas → ingles.")
case(D,T+" caso duda","Caso · Hombre de 58 años con laparotomía previa. Obstrucción de intestino delgado con ruidos METÁLICOS. A las 36 horas, abdomen en SILENCIO, 38,6 °C, dolor continuo e intenso, defensa, leucocitos 21.000/mm³ (normal 4.000-11.000) y PCR 240 mg/l (normal < 5). ¿Cómo lo interpretas?",
 ["A) Está mejorando: el intestino ya no lucha","B) Es un íleo paralítico desde el principio","C) La fiebre y la leucocitosis se explican por la deshidratación","D) Es una obstrucción mecánica evolucionada, con probable isquemia intestinal"],
 "D) MECÁNICA EVOLUCIONADA CON PROBABLE ISQUEMIA.",
 ["Signos de ALARMA: leucocitos MUY altos, PCR alta, FIEBRE, dolor INTENSO, BLUMBERG, abdomen en TABLA y NEUMOPERITONEO","A) se descarta: si mejorara expulsaría gases y no tendría fiebre","B) se descarta: empezó con ruidos metálicos","C) se descarta (tu duda): la deshidratación sube los leucocitos solo un poco"],
 pista="Silencio + fiebre no es mejoría: es isquemia.")
c2(D,T+" repe","OBSTRUCCIÓN INTESTINAL MECÁNICA: 3 causas en orden en el INTESTINO DELGADO y 1.ª causa en el COLON. ¿Cuál es la TRAMPA del MIR 2017 #11?",
 "DELGADO: BRIDAS > HERNIAS > TUMORES. COLON: CÁNCER DE COLON.",
 ["Bridas: cicatrices de una cirugía abdominal previa","En el colon, después van otras como los VÓLVULOS","Trampa: operado de sigma hace 12 años, colon dilatado hasta el ángulo esplénico y delgado normal → CÁNCER, no bridas","Las deposiciones líquidas escasas no descartan la obstrucción: es rebosamiento"],
 mnemo="BHT en el delgado; en el Grueso, Gana el cáncer.")
c2(D,T+" repe","RADIOGRAFÍA en la obstrucción intestinal: ¿cómo distingues DELGADO de COLON? ¿Qué se dilata si la VÁLVULA ILEOCECAL es COMPETENTE y si es INCOMPETENTE, y cuál es más urgente? (MIR 24, 9; 11, 1; 10, 3)",
 "DELGADO: CENTRO, líneas DE LADO A LADO («pila de monedas»), sin gas en el recto. COLON: MARCO, líneas que NO cruzan enteras. COMPETENTE: SOLO el colon, MÁS URGENTE. INCOMPETENTE: COLON Y DELGADO.",
 ["Competente: el ciego se hincha y puede PERFORARSE, sobre todo > 10 CM","Si ves los dos dilatados, la obstrucción está en el COLON","Diámetros normales: delgado ≤ 3 cm, colon ≤ 6, ciego ≤ 9 (regla 3-6-9)"],
 img=["DG_T43_esquema_localizacion.png"])
c2(D,T,"Detección rápida · Obstrucción MECÁNICA frente a FUNCIONAL: ¿cómo están los RHA al INICIO y al FINAL en cada una, y por qué? Di los 3 cuadros FUNCIONALES.",
 "MECÁNICA: AUMENTADOS y METÁLICOS (lucha); luego BAJAN (se fatiga). FUNCIONAL: DISMINUIDOS o AUSENTES desde el inicio (no lucha). FUNCIONALES: ÍLEO PARALÍTICO, OGILVIE y PSEUDOOBSTRUCCIÓN CRÓNICA.",
 ["La mecánica es la más frecuente"],img=["DG_T43_mecanica_vs_funcional_gas_portal.png"])
# ---- RESERVA
c2(D,R,"OBSTRUCCIÓN INTESTINAL: ¿cuáles son los 3 síntomas, cómo se diagnostica y qué predomina si está cerca de la ENTRADA o de la SALIDA?",
 "SÍNTOMAS: VÓMITOS + DISTENSIÓN + NO expulsa GASES ni HECES. DIAGNÓSTICO: CLÍNICO. ENTRADA: mandan los VÓMITOS. SALIDA: mandan la DISTENSIÓN y la falta de GASES.",
 ["La imagen sirve para saber DÓNDE está y si es GRAVE","Cerca de la entrada puede seguir expulsando gases; cerca de la salida puede no vomitar"])
c2(D,R,"CASCADA de gravedad de la obstrucción intestinal: ordena los pasos desde el STOP hasta el GAS PORTAL. ¿Qué alteraciones analíticas da el TERCER ESPACIO?",
 "1) TERCER ESPACIO 2) ISQUEMIA 3) TRASLOCACIÓN 4) NEUMATOSIS 5) GAS PORTAL",
 ["Tercer espacio: deshidratación, HIPOPOTASEMIA (normal 3,5-5 mEq/l), HIPOCLOREMIA (normal 98-106), hemoconcentración con leucocitosis LEVE y fallo renal PRERRENAL","Isquemia: sube la presión y la pared se aplasta"],img=["DG_T43_esquema_gravedad.png"])
c2(D,R,"NEUMATOSIS intestinal (gas en la pared): ¿qué significa SIN síntomas, con un paciente GRAVE y con GAS PORTAL? ¿Cómo distingues el gas PORTAL de la AEROBILIA? (MIR 25, 18)",
 "SIN SÍNTOMAS: nada. PACIENTE GRAVE: MAL pronóstico. CON GAS PORTAL: PEOR todavía. PORTAL: PERIFÉRICO, llega al borde. AEROBILIA: CENTRAL, junto al hilio.",
 ["Por qué: la porta lleva la sangre hacia la periferia; la bilis sale hacia el centro"],recuerda="aerobilia tras una CPRE o en el íleo biliar (aerobilia + obstrucción + cálculo = tríada de Rigler).",img=["DG_T43_mecanica_vs_funcional_gas_portal.png"])
c2(D,R,"Radiografía de abdomen TUMBADO y DE PIE en una obstrucción: ¿qué signo ves en cada una y de qué parte del intestino es?",
 "TUMBADO: asas centrales con rayas que las cruzan ENTERAS («pila de monedas») = DELGADO. DE PIE: NIVELES HIDROAÉREOS (bordes planos).",
 ["De pie el líquido baja y el gas sube: por eso el borde es plano","Sin gas en la ampolla rectal"],fimg=["DG_T43_fig1_Rx_delgado.png","DG_T43_fig2_niveles.png"])
c2(D,R,"Términos de la obstrucción intestinal: SUBOCLUSIÓN, INCOMPLETA, ALTA/BAJA y PSEUDOOBSTRUCCIÓN. ¿Qué significa cada uno?",
 "SUBOCLUSIÓN: se resuelve sola o no es completa. INCOMPLETA: luz estrechada, pero pasa algo (un tumor). ALTA / BAJA: de delgado / de colon. PSEUDOOBSTRUCCIÓN: solo hay 2, la COLÓNICA AGUDA (Ogilvie) y la INTESTINAL CRÓNICA.")
case(D,R+" caso","Caso · Hombre de 74 años con un tumor de sigma que obstruye la luz. Radiografía: todo el colon dilatado, CIEGO de 12 cm (normal ≤ 9) e intestino delgado SIN dilatar. ¿Qué afirmación es correcta?",
 ["A) La válvula ileocecal es incompetente, y eso protege al ciego","B) El delgado normal indica que es leve y se puede esperar","C) La válvula ileocecal es competente, y hay riesgo de perforación del ciego","D) El hallazgo es típico de una obstrucción por bridas"],
 "C) VÁLVULA COMPETENTE → riesgo de PERFORACIÓN DEL CIEGO.",
 ["A) se descarta: si fuera incompetente, el delgado también estaría dilatado","B) se descarta: es MÁS urgente, el gas no tiene escape","D) se descarta: las bridas dilatan el delgado"])
save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cards_DG_T43_B1.json'))
a=[c for c in cards if 'reserva' not in c[2]];print(len(cards),'total',len(a),'activas')
im=set(re.findall(r'src="([^"]+)"',' '.join(c[0]+c[1] for c in cards)));print('faltan',[i for i in im if not os.path.exists(RAIZ+'/media/'+i)])
