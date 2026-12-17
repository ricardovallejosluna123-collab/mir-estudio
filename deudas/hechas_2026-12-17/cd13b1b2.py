# -*- coding: utf-8 -*-
# Tarjetas que te debo: CD T13 B1-B2 (estudiado el 30 nov, hechas el 17 dic)
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"CIA": "comunicación interauricular", "CIV": "comunicación interventricular", "DAP": "ductus arterioso persistente", "TGV": "transposición de las grandes arterias", "FOP": "foramen oval permeable",
 "AI": "aurícula izquierda", "AD": "aurícula derecha", "VI": "ventrículo izquierdo", "VD": "ventrículo derecho", "AV": "auriculoventricular", "BRD": "bloqueo de rama derecha", "HBAI": "hemibloqueo anterior izquierdo",
 "ECG": "electrocardiograma", "Qp/Qs": "flujo del pulmón dividido entre el flujo del cuerpo (normal = 1)", "IECA": "inhibidores de la enzima convertidora de angiotensina", "IAM": "infarto agudo de miocardio",
 "ALCAPA": "coronaria izquierda que nace de la arteria pulmonar", "ARCAPA": "coronaria derecha que nace de la arteria pulmonar", "PaO2": "presión de oxígeno en la sangre arterial"})
ID = [("I→D", "cortocircuito de izquierda a derecha"), ("D→I", "cortocircuito de derecha a izquierda")]
M = "MIR::Cardiologia::(Top 09) T13 Cardiopatias congenitas::"
D = M + "B1 Generalidades y CIA"; T = "CD_T13 B1"
c2(D, T, "CARDIOPATÍAS CONGÉNITAS: ¿cuál es la más frecuente en la población general, la 2.ª en neonatos y la 2.ª en adultos? ¿Y la CIANÓTICA más frecuente en el neonato y en mayores de 1 año?",
   "POBLACIÓN GENERAL, 1.ª: VÁLVULA AÓRTICA BICÚSPIDE. NEONATOS, 2.ª: CIV. ADULTOS, 2.ª: CIA. CIANÓTICA DEL NEONATO: TGV. CIANÓTICA EN > 1 AÑO: TETRALOGÍA DE FALLOT.",
   ["Si no cuentas la bicúspide, la más frecuente es la CIV"], mnemo="TGV = azul desde que nace; FALLOT = azul más tarde.", trampa="Las cianóticas van por EDAD: no pongas las dos en > 1 año.")
c2(D, T, "Cardiopatías congénitas: ¿qué significa ACIANÓTICA? Clínica del cortocircuito I→D y del D→I. (MIR)",
   "ACIANÓTICA: el niño NO está azul (la «a» niega). I→D: MÁS sangre al pulmón → INFECCIONES respiratorias repetidas, INSUFICIENCIA CARDIACA e HIPERTENSIÓN PULMONAR con 2.º ruido fuerte. D→I: MENOS sangre al pulmón → CIANOSIS, crisis hipoxémicas, POLICITEMIA, ABSCESOS CEREBRALES y EMBOLIAS PARADÓJICAS.",
   ["Por qué los abscesos y embolias: la sangre venosa pasa a la arterial sin el filtro del pulmón"], img=["CD_T13_fig1_shunts.png"], siglas=ID)
c2(D, T, "SÍNDROME DE EISENMENGER: cómo se llega a él, qué signo aparece, cómo se trata y qué está CONTRAINDICADO.",
   "CÓMO SE LLEGA: años de I→D dañan las arteriolas pulmonares → sube la resistencia → el cortocircuito SE INVIERTE (D→I). SIGNO: CIANOSIS. TRATAMIENTO: VASODILATADORES PULMONARES; si es grave, trasplante. CONTRAINDICADO: CERRAR EL DEFECTO.",
   ["Por qué no se cierra: el agujero es la válvula de escape del lado derecho, que trabaja a presión muy alta"], img=["CD_T13_recuerda_CIA_Eisenmenger.png"], siglas=ID)
c2(D, T, "CARDIOPATÍA CIANÓTICA: ¿por qué hay riesgo de TROMBOSIS, desde qué hematocrito y qué 2 cosas hay que evitar?",
   "POR QUÉ: hipoxemia crónica → la médula fabrica más glóbulos rojos (POLICITEMIA) → sangre ESPESA → TROMBOSIS. HEMATOCRITO: > 65 %. EVITAR: DESHIDRATACIÓN y CORTICOIDES.",
   ["Casos graves: eritroféresis (extraer glóbulos rojos)", "Hematocrito normal: 36-50 %"], trampa="No es porque llegue poca sangre al pulmón: es por la sangre ESPESA.")
c2(D, T, "Cardiopatías congénitas: clasifica las ACIANÓTICAS y las CIANÓTICAS según el flujo pulmonar (mnemotecnias FEA y TDT). (MIR 16, 149)",
   "ACIANÓTICAS, flujo NORMAL: estenosis pulmonar y COARTACIÓN de aorta. ACIANÓTICAS, flujo AUMENTADO: CIA, CIV y DAP. CIANÓTICAS, flujo NORMAL o BAJO: FEA. CIANÓTICAS, flujo AUMENTADO: TDT.",
   ["FEA: Fallot, Ebstein, Atresia tricuspídea", "TDT: TGV, Drenaje venoso pulmonar anómalo, Truncus"], img=["CD_T13_mnemo_acianoticas_cianoticas.png"])
c2(D, T, "FORAMEN OVAL PERMEABLE: ¿es una enfermedad? ¿Cuándo se trata y cómo? ¿Qué es una EMBOLIA PARADÓJICA?",
   "¿ENFERMEDAD?: NO, es una variante normal; asintomático NO se trata. SE TRATA: tras un ICTUS SIN CAUSA conocida → CIERRE PERCUTÁNEO con dispositivo por catéter. EMBOLIA PARADÓJICA: un trombo de las VENAS pasa del corazón derecho al izquierdo y llega al cerebro.",
   [], img=["CD_T13_recuerda_embolia_paradojica_FOP.png"], pista="Joven + ictus criptogénico + burbujas en el eco = cerrar el foramen oval.")
c2(D, T, "CIA: los 3 tipos, dónde está cada uno y a qué se asocia. ¿Qué es el CANAL AV COMÚN? (MIR)",
   "OSTIUM SECUNDUM: 90 %, en el CENTRO (fosa oval). OSTIUM PRIMUM: BAJO, junto a las válvulas AV; síndrome de DOWN y hendidura MITRAL. SENO VENOSO: ALTO, junto a la vena cava superior; venas pulmonares derechas mal conectadas. CANAL AV COMÚN: la forma más grave del primum = CIA + CIV + UNA sola válvula AV, por defecto de los COJINETES ENDOCÁRDICOS.",
   ["Síndrome de la cimitarra: las venas pulmonares derechas van a la cava INFERIOR, con pulmón derecho pequeño", "El canal AV da insuficiencia cardiaca en los primeros meses"])
c2(D, T, "CIA: los 3 hallazgos de la AUSCULTACIÓN y por qué el desdoblamiento del 2.º ruido es FIJO. (MIR 19, 175; 14, 26)",
   "1) DESDOBLAMIENTO FIJO del 2.º ruido. 2) 1.er ruido FUERTE. 3) SOPLO SISTÓLICO EYECTIVO PULMONAR por hiperaflujo.",
   ["POR QUÉ ES FIJO: al lado derecho le sobra sangre SIEMPRE, al inspirar y al espirar → la válvula pulmonar se cierra tarde SIEMPRE → la separación no cambia", "Lo normal: solo se separa al inspirar", "Canal AV común: además, soplo pansistólico de insuficiencia mitral", "Así lo preguntó el MIR 2019 #175: chico con CIA → soplo eyectivo + desdoblamiento amplio y fijo"],
   pista="Adulto + desdoblamiento FIJO + BRD = CIA ostium secundum.")
c2(D, T, "CIA: ECG del ostium secundum y del primum, radiografía, técnica de elección y qué muestra el cateterismo. (MIR 14, 25; 12, 134)",
   "SECUNDUM: BRD + eje DERECHO. PRIMUM: BRD + HBAI = eje IZQUIERDO. RADIOGRAFÍA: cavidades DERECHAS grandes y mucha vascularización pulmonar (plétora). DE ELECCIÓN: ECOCARDIOGRAMA. CATETERISMO: SALTO de saturación en la AD; significativa si Qp/Qs > 1,5.",
   ["Cómo leer la imagen: mosaico azul, rojo y amarillo entre las dos aurículas = sangre que pasa con turbulencia", "Cateterismo: solo si se duda en intervenir"],
   img=["CD_T13_fig2_CIA_eco.png", "CD_T13_mnemo_secundum_primum.png"], mnemo="secunDum → Derecho; prImum → Izquierdo.")
case(D, T + " caso fallada", "Caso (MIR 2025 #97, reescrita) · Mujer de 28 años con una CIA evolucionada. ¿Qué hallazgo NO esperarías?",
   ["A) Soplo mesosistólico", "B) Silueta cardiaca aumentada en la radiografía", "C) Bloqueo de rama derecha en el ECG", "D) Hipertrofia del ventrículo izquierdo"],
   "D) HIPERTROFIA DEL VENTRÍCULO IZQUIERDO: la CIA sobrecarga el lado DERECHO.",
   ["Truco «el ventrículo de más allá»: sigue la sangre de sobra: AI → AD → VD → pulmón. Crecen AD y VD; el VI no se toca", "A) sí se espera: soplo eyectivo pulmonar por el exceso de flujo", "B) sí se espera (la que marcaste): la silueta crece a costa de las cavidades derechas", "C) sí se espera: sobrecarga del VD"],
   pista="CIA = cavidades DERECHAS. CIV y DAP = cavidades IZQUIERDAS.")
case(D, T + " caso fallada", "Caso · Neonato de 2 días, cianótico, con PaO2 de 40 mmHg. Tras 10 minutos con oxígeno al 100 %, la PaO2 sube a 70 mmHg. ¿Qué es lo más probable?",
   ["A) Cianosis de causa pulmonar", "B) Cardiopatía congénita cianótica", "C) Respuesta normal de un recién nacido sano", "D) Hay que repetirlo con oxígeno al 50 % para concluir"],
   "B) CARDIOPATÍA CIANÓTICA: en el test de HIPEROXIA no pasa de 100.",
   ["Mira solo la cifra FINAL: > 150 = PULMÓN; < 100 = CORAZÓN", "Por qué: la sangre se salta el pulmón por el cortocircuito; da igual cuánto oxígeno respire", "A) se descarta (tu duda): subió, pero tendría que pasar de 150", "C) se descarta: un recién nacido sano no está cianótico", "D) se descarta: la prueba siempre es con oxígeno al 100 %"])
case(D, T + " caso", "Caso · Niña de 4 meses con síndrome de Down, soplo pansistólico mitral y signos de insuficiencia cardiaca. ECG: bloqueo de rama derecha con eje IZQUIERDO. ¿Diagnóstico más probable y a qué edad se opera?",
   ["A) CIA ostium secundum; a los 3-6 años", "B) CIA seno venoso; a los 3-6 años", "C) Canal AV común (CIA ostium primum); a los 4-6 meses", "D) Foramen oval permeable; no se opera"],
   "C) CANAL AV COMÚN: cirugía a los 4-6 MESES.",
   ["Paso a paso: Down + soplo mitral + eje izquierdo = defecto de los cojinetes endocárdicos", "Por qué tan pronto: evitar la hipertensión pulmonar por hiperaflujo (MIR)", "A) se descarta: eje derecho y casi siempre asintomática", "B) se descarta: no afecta a la mitral", "D) se descarta: no da soplo ni insuficiencia cardiaca"],
   pista="Down + eje izquierdo = primum / canal AV.")
n1 = len(cards)
D = M + "B2 Cierre de la CIA, CIV, DAP y otros"; T = "CD_T13 B2"
c2(D, T, "CIA ostium secundum: las 3 indicaciones de CIERRE, la edad ideal y la TÉCNICA. ¿Cómo se cierran la primum, la seno venoso y el canal AV?",
   "INDICACIONES: cavidades DERECHAS grandes, defecto > 6-7 mm o EMBOLIA PARADÓJICA. EDAD: 3-6 años. TÉCNICA: PERCUTÁNEA por catéter, dispositivo de DOBLE PARAGUAS guiado por eco transesofágico. PRIMUM y SENO VENOSO: siempre CIRUGÍA. CANAL AV COMÚN: cirugía a los 4-6 MESES.",
   ["Secundum muy grande o con bordes insuficientes para anclar el paraguas: cirugía", "Las secundum pequeñas pueden cerrarse solas"], img=["CD_T13_recuerda_CIA_Eisenmenger.png"])
c2(D, T, "CIV: localización más frecuente y cuál se CIERRA SOLA más a menudo. (MIR 22, 81)",
   "MÁS FRECUENTE: MEMBRANOSA (80 %). SE CIERRA SOLA MÁS: la MUSCULAR, durante el primer año.",
   ["Media y punta del tabique = CIV muscular", "Pequeña: asintomática. Grande: insuficiencia cardiaca, a veces ya de lactante"], img=["CD_T13_fig3_CIV.png"],
   trampa="«La membranosa es la más frecuente Y la que más se cierra»: mitad verdad, mitad falsa.", mnemo="El MÚSCULO crece y tapa el agujero.")
c2(D, T, "CIV: cómo es el SOPLO, qué significa que DESAPAREZCA y qué muestran el ECG y el cateterismo. (MIR)",
   "SOPLO: PANSISTÓLICO, paraesternal izquierdo, ÁSPERO y FUERTE; más fuerte cuanto más PEQUEÑO es el agujero. SI DESAPARECE: mal signo = EISENMENGER. ECG: sobrecarga de los DOS ventrículos y de la AI. CATETERISMO: salto de saturación en el VD.",
   ["Radiografía: corazón grande y plétora pulmonar", "Técnica de elección: ecocardiograma"], img=["CD_T13_recuerda_soplo_pansistolico.png"], pista="Soplo PANSISTÓLICO = CIV o insuficiencia MITRAL.")
c2(D, T, "CIV: tratamiento si da INSUFICIENCIA CARDIACA y cuándo se cierra si es ASINTOMÁTICA. Compara su Qp/Qs con el de la CIA.",
   "CON INSUFICIENCIA CARDIACA: diuréticos + IECA y CIRUGÍA a los 6-12 MESES. ASINTOMÁTICA: cerrar si hay cavidades IZQUIERDAS dilatadas o Qp/Qs > 2. COMPARA: CIA > 1,5 · CIV > 2.",
   ["A veces se añade digoxina", "Si no responde al tratamiento médico: cirugía antes", "Algunas se cierran ya por catéter"], trampa="Los 6-12 meses son de la CIV CON insuficiencia cardiaca, no de la asintomática.")
c2(D, T, "DAP (ductus arterioso persistente): 2 factores de riesgo, cómo es el PULSO, cómo es el SOPLO y qué cavidades se sobrecargan. (MIR)",
   "RIESGO: PREMATURIDAD y RUBEOLA materna. PULSO: CELER y SALTÓN. SOPLO: CONTINUO, «en maquinaria» de GIBSON, foco pulmonar e infraclavicular izquierdo. SOBRECARGA: cavidades IZQUIERDAS (AI y VI).",
   ["Recorrido: aorta → pulmonar → pulmón → vuelve a AI y VI", "Lo normal: el ductus se cierra en las primeras horas"], img=["CD_T13_fig4_DAP.png", "CD_T13_mnemo_CONtinuo.png"], mnemo="Persistencia del CONducto = soplo CONtinuo.", pista="Soplo CONTINUO = DAP o fístula coronaria.")
c2(D, T, "DAP: tratamiento en el PREMATURO (1.ª opción, alternativa y por qué funciona) y en el niño A TÉRMINO. ¿Qué fármaco hace lo CONTRARIO?",
   "PREMATURO: IBUPROFENO intravenoso; si está contraindicado, PARACETAMOL intravenoso; si fracasa, cirugía. POR QUÉ: las PROSTAGLANDINAS lo mantienen abierto y el ibuprofeno las BLOQUEA. A TÉRMINO: cierre PERCUTÁNEO si da síntomas o dilata cavidades izquierdas. LO CONTRARIO: PROSTAGLANDINA E1, lo mantiene ABIERTO.",
   ["La E1 se usa en las cardiopatías que dependen del ductus (p. ej. coartación preductal)", "Antes se usaba indometacina", "A término, muy grande o tortuoso: cirugía"])
c2(D, T, "FÍSTULA CORONARIA y ALCAPA: qué es cada una y su dato llave. En el ALCAPA, ¿por qué no da síntomas al nacer y cuándo aparecen?",
   "FÍSTULA CORONARIA: una coronaria comunica con una cavidad (sobre todo el VD) o la pulmonar; SOPLO CONTINUO. ALCAPA: la coronaria IZQUIERDA nace de la PULMONAR; INFARTO en un LACTANTE. AL NACER: la presión pulmonar es ALTA y empuja sangre al miocardio. A LOS 1-2 MESES: la presión BAJA, el flujo se invierte e ISQUEMIA.",
   ["ALCAPA: ventrículo izquierdo dilatado, insuficiencia mitral o muerte súbita; cirugía URGENTE si debuta con infarto", "ARCAPA: lo mismo con la coronaria derecha", "Fístula: suele ser asintomática; cierre quirúrgico o percutáneo"])
case(D, T + " caso fallada", "Caso (MIR 2022 #81, reescrita) · Sobre las comunicaciones interventriculares (CIV) en la infancia, señala la INCORRECTA:",
   ["A) Exceptuando la válvula aórtica bicúspide, la CIV es la cardiopatía congénita más frecuente", "B) Las CIV de la porción media y apical del tabique son de tipo muscular", "C) La repercusión clínica y la necesidad de tratamiento dependen del tamaño del defecto", "D) Las CIV membranosas son las más frecuentes y las que más probabilidad tienen de cerrarse solas"],
   "D) INCORRECTA: la que más se cierra sola es la MUSCULAR.",
   ["Trampa: primera mitad verdad (membranosa, 80 %), segunda mitad FALSA", "A) verdadera", "B) verdadera (dudaste aquí): el centro y la punta del tabique son músculo", "C) verdadera (dudaste aquí): agujero más grande → más flujo al pulmón → más clínica"], pista="Lee las DOS mitades de cada frase.")
case(D, T + " caso", "Caso (MIR 2017 #174, reescrita) · Niño de 9 años con cansancio y disnea de esfuerzo progresivos. Al nacer le encontraron un soplo, pero no acudió a revisiones. Cara y manos rosadas, piernas CIANÓTICAS. ¿Qué lo explica?",
   ["A) Tetralogía de Fallot", "B) CIV con hipertensión pulmonar", "C) Ductus arterioso persistente con síndrome de Eisenmenger", "D) Coartación de aorta"],
   "C) DUCTUS CON EISENMENGER: cianosis DIFERENCIAL.",
   ["Paso a paso: el ductus desemboca en la aorta DESPUÉS de las arterias de cabeza y brazos → al invertirse, la sangre azul solo va a tronco y piernas", "A y B) se descartan: la mezcla ocurre dentro del corazón → cianosis en TODO el cuerpo", "D) se descarta: la coartación da pulsos débiles y piernas frías, sin sangre venosa"],
   img=["CD_T13_recuerda_DAP_Eisenmenger.png"], pista="Manos rosas + pies azules = ductus con Eisenmenger.")
case(D, T + " caso", "Caso · Varón de 30 años con una CIV nunca tratada. Antes tenía un soplo pansistólico fuerte; ahora el soplo ha DESAPARECIDO y está cianótico, con disnea de esfuerzo. ¿Qué es lo adecuado?",
   ["A) Cierre percutáneo urgente de la CIV", "B) Cirugía de cierre de la CIV", "C) No cerrar el defecto; vasodilatadores pulmonares y valorar trasplante si es grave", "D) Nada: la CIV se ha cerrado sola"],
   "C) NO CERRAR: es un síndrome de EISENMENGER.",
   ["Paso a paso: soplo que desaparece = presiones igualadas; cianosis = el cortocircuito se ha invertido", "A y B) se descartan: cerrar le quita la válvula de escape al ventrículo derecho", "D) se descarta: si se hubiera cerrado, NO estaría cianótico"], pista="Soplo que desaparece + cianosis = Eisenmenger = no cerrar.")
case(D, T + " caso", "Caso · Lactante de 2 meses, asintomático hasta ahora, con irritabilidad y sudoración al comer. ECG con patrón de infarto anterolateral; eco con ventrículo izquierdo dilatado e insuficiencia mitral. ¿Diagnóstico más probable?",
   ["A) CIV grande", "B) Origen anómalo de la coronaria izquierda en la arteria pulmonar (ALCAPA)", "C) Fístula coronaria", "D) Ductus arterioso persistente"],
   "B) ALCAPA: INFARTO en un lactante de 1-2 meses.",
   ["Paso a paso: 2 meses = ya bajó la presión pulmonar → la coronaria izquierda se queda sin flujo → infarto anterolateral", "A) se descarta: daría soplo pansistólico, sin infarto", "C) se descarta: soplo continuo y suele ser asintomática", "D) se descarta: soplo continuo y pulso saltón, sin infarto"])
import json
json.dump(cards[:n1], open('/home/claude/mir-estudio/deudas/hechas_2026-12-17/cards_CD_T13_B1.json','w'), ensure_ascii=False)
json.dump(cards[n1:], open('/home/claude/mir-estudio/deudas/hechas_2026-12-17/cards_CD_T13_B2.json','w'), ensure_ascii=False); print(n1, len(cards)-n1)
