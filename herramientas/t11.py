# -*- coding: utf-8 -*-
# Deuda: Cardio T11 Enfermedades del miocardio (B1-B6), formato nuevo, con imágenes MIR y datos del profesor (clase CD).
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.CD)
P = "MIR::Cardiologia::(Top 08) T11 Enfermedades del miocardio::"
B1 = P + "B1 Miocarditis"
B2 = P + "B2 Clasificacion, diagnostico y MCD"
B3 = P + "B3 MCD adquiridas y MCH (etiologia y clinica)"
B4 = P + "B4 MCH (exploracion y tratamiento)"
B5 = P + "B5 Restrictiva y amiloidosis"
B6 = P + "B6 Takotsubo y corazon de atleta"
RM = ("RM", "resonancia magnética")
FE = ("FEVI", "fracción de eyección del ventrículo izquierdo (normal ≥ 50 %)")
VI = ("VI / VD", "ventrículo izquierdo / derecho")
DAI = ("DAI", "desfibrilador automático implantable")
MCH = ("MCH", "miocardiopatía hipertrófica")
MCD = ("MCD", "miocardiopatía dilatada")
MCR = ("MCR", "miocardiopatía restrictiva")
IC = ("IC", "insuficiencia cardiaca")
PROF = "🎓 Profesor (clase CD): "

# ================= B1 MIOCARDITIS =================
c2(B1, "CD_T11 B1", "Miocarditis: definición, a quién afecta, síndrome en el que se engloba y diferencia entre miopericarditis y perimiocarditis.",
   "Inflamación del miocardio; más en HOMBRES JÓVENES. Forma parte del SÍNDROME INFLAMATORIO MIOPERICÁRDICO.",
   ["MIOpericarditis: predomina la PERICARDITIS → se maneja como pericarditis (pero ingresada al inicio).",
    "PERImiocarditis: predomina la MIOCARDITIS → se maneja como miocarditis."],
   mnemo="Manda lo que va al FINAL de la palabra: mioPERICARDITIS = pericarditis; periMIOCARDITIS = miocarditis.",
   pista="Enfoque MIR: las miocarditis se preguntan POCO; lo importante del tema es la MCH.")
c2(B1, "CD_T11 B1", "Miocarditis: causa más frecuente (virus principales), otras causas y clínica.",
   "VÍRICA: ENTEROVIRUS (sobre todo COXSACKIE B), adenovirus, parvovirus B19, herpesvirus (VEB, VHH-6), influenza, coronavirus.",
   ["Otras: inmunomediadas (células gigantes, sarcoidosis), autoinmunes (lupus, AR, esclerosis sistémica), fármacos (INHIBIDORES DE CHECK-POINT), radioterapia torácica.",
    "Clínica: DOLOR TORÁCICO (> 80 %, a veces anginoso) + pródromos víricos (80 %); desde oligosintomática a fulminante (shock, arritmias)."],
   siglas=[("VEB / VHH-6", "virus de Epstein-Barr / herpesvirus humano 6"), ("AR", "artritis reumatoide")])
c2(B1, "CD_T11 B1", "Miocarditis: pruebas iniciales (ECG, laboratorio, Rx, eco) y por qué hay que descartar enfermedad coronaria.",
   "ECG: ELEVACIÓN DEL ST (> 50 %). TROPONINA elevada (+ PCR, BNP, TSH, función hepática y renal; NO serologías víricas de rutina). Rx para descartar otras causas. ECO: función y contractilidad (± strain aunque la FEVI sea normal).",
   ["Como simula un SCA (dolor anginoso + ST + troponina) hay que descartar coronarias: TC de coronarias (probabilidad baja-intermedia) o CORONARIOGRAFÍA (alta)."],
   pista=PROF + "troponina alta + coronarias NORMALES → RM: miocarditis, pericarditis, miocardiopatía o takotsubo (TC si se piensa en TEP).",
   siglas=[("SCA", "síndrome coronario agudo"), ("PCR / BNP", "proteína C reactiva / péptido natriurético"), FE])
c2(B1, "CD_T11 B1", "Miocarditis: prueba de confirmación según el riesgo (RM vs biopsia) y qué se ve en la RM.",
   "Riesgo BAJO-MODERADO → RM CARDIACA (T2 = EDEMA; realce tardío de gadolinio = fibrosis); alternativa PET-FDG. Riesgo ALTO → BIOPSIA ENDOMIOCÁRDICA (≥ 3 muestras).",
   ["La biopsia también si no responde al tratamiento: da la etiología (incluye genotipo del virus) → tratamiento dirigido."],
   img=["CD_T11_tabla1_riesgo_miocarditis.png"], siglas=[RM, ("PET-FDG", "tomografía por emisión de positrones con fluorodesoxiglucosa")])
c2(B1, "CD_T11 B1", "Miocarditis: criterios de riesgo ALTO, MODERADO y BAJO (tabla 1).",
   "ALTO: IC aguda grave/SHOCK, arritmias ventriculares SOSTENIDAS, NYHA III-IV refractaria, SÍNCOPE/parada, BAV avanzado, FEVI ≤ 40 %, realce de gadolinio EXTENSO. MODERADO: IC aguda, arritmias NO sostenidas, troponina persistente, FEVI 41-49 %, realce en ≥ 2 segmentos. BAJO: estable, FEVI ≥ 50 % y realce en 0-1 segmento.",
   [], img=["CD_T11_tabla1_riesgo_miocarditis.png"], siglas=[IC, FE, ("BAV", "bloqueo auriculoventricular")])
c2(B1, "CD_T11 B1", "Miocarditis: tratamiento general (dónde, dolor, ejercicio, betabloqueante, colchicina, corticoides, inmunosupresores) y pronóstico.",
   "INGRESO con monitorización ECG; soporte: analgésicos/AINE (mejor AINE si perimiocarditis); EVITAR EJERCICIO 6 MESES; BETABLOQUEANTE 6 meses; COLCHICINA 3-6 meses si perimiocarditis; CORTICOIDES solo en FULMINANTE tras descartar virus en la biopsia; NO inmunosupresores de rutina.",
   ["Causa confirmada: víricas → antivirales; inmunomediadas/autoinmunes → corticoides (1 mg/kg; megabolos si grave) ± inmunosupresores o inmunoglobulinas.",
    "Pronóstico: riesgo bajo → curación casi siempre. Riesgo alto → 50 % curación, 25 % disfunción persistente, 10-25 % MCD avanzada (trasplante o muerte). RM de control a los 6 MESES."],
   trampa="Los AINE ya NO están contraindicados (el riesgo de rotura cardiaca no se ha confirmado).", siglas=[("AINE", "antiinflamatorios no esteroideos"), MCD])
c2(B1, "CD_T11 B1", "Miocarditis especiales: de células gigantes, sarcoidosis cardiaca, inhibidores de check-point, Lyme y Chagas.",
   "CÉLULAS GIGANTES: autoinmune contra la miosina, MUY agresiva (shock, arritmias); diagnóstico por BIOPSIA; corticoide + 1-2 inmunosupresores. SARCOIDOSIS: RM + PET-FDG; corticoides; DAI si FEVI ≤ 35 % o realce extenso tras la fase aguda.",
   ["CHECK-POINT: troponina periódica (semanal las primeras 6 semanas); riesgo de BAV y caída de FEVI.",
    "LYME: BAV que se resuelve con antibiótico (doxiciclina, amoxicilina o cefuroxima). CHAGAS: aguda oligosintomática (benznidazol o nifurtimox); se ve sobre todo en la fase crónica como MCD."],
   siglas=[DAI, FE, ("BAV", "bloqueo auriculoventricular")])

# ================= B2 CLASIFICACIÓN, DIAGNÓSTICO Y MCD =================
c2(B2, "CD_T11 B2", "Miocardiopatías: definición y los 5 fenotipos (MCD, MCNDVI, MCH, MCR, MCAVD) con lo que define a cada uno.",
   "Enfermedad PRIMARIA del miocardio (sin HTA, coronaria, valvulopatía ni congénita). MCD: FEVI baja + VI DILATADO. MCNDVI: FEVI < 50 % (o fibrosis en RM) SIN dilatación. MCH: grosor aumentado sin poscarga que lo explique. MCR: fisiología RESTRICTIVA con grosor y volumen normales. MCAVD: VD sustituido por GRASA/FIBROSIS → arritmias.",
   ["Se clasifican por el FENOTIPO: la misma causa puede dar fenotipos distintos y viceversa.",
    "MCNDVI: genes de alto riesgo arrítmico (lamina A/C, filamina, fosfolambano, RBM20, desmoplaquina) → valorar DAI como en la MCD."],
   siglas=[MCD, MCH, MCR, ("MCNDVI", "miocardiopatía no dilatada del VI"), ("MCAVD", "miocardiopatía arritmogénica del VD"), FE, DAI])
c2(B2, "CD_T11 B2", "Sospecha de miocardiopatía: prueba de elección, papel de la RM y cada cuánto, y qué otras pruebas se piden en casos seleccionados.",
   "ECOCARDIOGRAMA = elección. RM a TODOS con diagnóstico y cada 2-5 años: la FIBROSIS (realce tardío) = riesgo de arritmias → decide el DAI (MCD, MCNDVI, MCH).",
   ["Selección: TC coronario (FEVI baja), gammagrafía con 99mTc (amiloidosis TTR), PET-FDG (sarcoidosis). Holter anual si alto riesgo arrítmico.",
    "Biopsia endomiocárdica: gold standard de inflamación; solo si lo demás no es concluyente (miocarditis, sarcoidosis, amiloidosis, depósito)."],
   siglas=[RM, DAI, ("TTR", "transtirretina")])
c2(B2, "CD_T11 B2", "Estudio genético en miocardiopatías: rentabilidad, para qué sirve y qué hacer con los familiares según el resultado.",
   "Rentabilidad: MCD ≈ 30 %; MCH y MCAVD ≈ 60 %. Sirve para confirmar el diagnóstico, pronóstico, decidir DAI, consejo reproductivo y diagnóstico EN CASCADA.",
   ["Familiar CON la mutación → seguimiento (penetrancia variable). Familiar SIN la mutación → ALTA.",
    "Si el estudio genético es NEGATIVO → los familiares de 1.er grado siguen controles indefinidos (se puede dejar a los 50 años si no hay enfermedad). Apoyo psicológico."],
   siglas=[MCD, MCH, DAI])
c2(B2, "CD_T11 B2", "MCD: «isquémica» vs «no isquémica» y causas de la MCD primaria (genéticas y adquiridas).",
   "La causa MÁS FRECUENTE de VI dilatado con FEVI baja es la CARDIOPATÍA ISQUÉMICA (no es miocardiopatía verdadera). Genética: TITINA (TTN, la más frecuente, buen pronóstico), lamina, filamina, sarcoméricas, desmosómicas.",
   ["Adquiridas: infecciones (miocarditis, CHAGAS, VIH), tóxicos (ALCOHOL, anabolizantes, cobalto, quimioterapia), déficits (BERI-BERI/tiamina, selenio, zinc), autoinmunes, PERIPARTO.",
    "Taquimiocardiopatía: por taquicardia sostenida muchos días; reversible al cortarla."],
   pista=PROF + "taquimiocardiopatía típica: obeso que no nota su FA y llega por IC → descartar coronarias, cardioversión + fármacos → la FEVI se recupera en 3-4 meses.",
   siglas=[VI, FE, ("FA", "fibrilación auricular")])
c2(B2, "CD_T11 B2", "MCD: clínica, exploración física y qué significa un soplo DIASTÓLICO.",
   "Síntomas GRADUALES de IC IZQUIERDA (disnea, fatiga); los derechos son TARDÍOS = mal pronóstico. Exploración: TA baja, PULSO ALTERNANTE, PVY alta, ápex desplazado, crepitantes, 3.er TONO y soplos sistólicos de IM/IT FUNCIONAL.",
   ["Soplo DIASTÓLICO → pensar en VALVULOPATÍA PRIMARIA (MIR), no en MCD.",
    "Riesgo arrítmico alto: lamina A/C, filamina C, fosfolambano, desmoplaquina, RBM20, TMEM43 y sarcoidosis."],
   siglas=[IC, ("PVY", "presión venosa yugular"), ("IM / IT", "insuficiencia mitral / tricuspídea")])
c2(B2, "CD_T11 B2", "MCD: Rx, ECG, ecocardiograma, RM y TC coronario (qué aporta cada uno).",
   "Rx: CARDIOMEGALIA + congestión. ECG: taquicardia sinusal, ST-T, BLOQUEO DE RAMA IZQUIERDA (mal pronóstico). ECO (prueba fundamental): disfunción sistólica GLOBAL + dilatación, trombos, IM.",
   ["RM: realce tardío = riesgo arrítmico (DAI); distribución: subendocárdico/transmural = ISQUÉMICA; intramiocárdico/subepicárdico/parcheado = MCD verdadera.",
    "TC coronario para excluir enfermedad coronaria."],
   img=["CD_T11_fig1_Rx_MCD.png", "CD_T11_fig2_eco_MCD_IM.png"], siglas=[RM, DAI, ("IM", "insuficiencia mitral")])
c2(B2, "CD_T11 B2", "MCD: tratamiento y qué puesto ocupa como indicación de trasplante.",
   "El de la IC SISTÓLICA (fármacos, resincronización, DAI, trasplante, con las mismas indicaciones que cualquier IC). La MCD idiopática es la 1.ª INDICACIÓN DE TRASPLANTE cardiaco en nuestro medio.",
   [], recuerda="IC con FEVI reducida: los 4 pilares = IECA/ARNI + betabloqueante + ARM + iSGLT2 (T5).", siglas=[IC, DAI])

# ================= B3 MCD ADQUIRIDAS + MCH =================
c2(B3, "CD_T11 B3", "Miocardiopatía ALCOHÓLICA y otras manifestaciones cardiacas del alcohol.",
   "MCD potencialmente REVERSIBLE si deja el alcohol. Además: TAQUIARRITMIAS en la intoxicación (sobre todo FA) e IC de ALTO GASTO por BERI-BERI (déficit de TIAMINA) (MIR).",
   [], siglas=[("FA", "fibrilación auricular"), IC])
c2(B3, "CD_T11 B3", "Cardiotoxicidad por fármacos oncológicos: antraciclinas (cómo prevenirla) y tabla de fármacos cardiotóxicos.",
   "ANTRACICLINAS (doxorrubicina…): DOSIS-DEPENDIENTE; prevenir con dosis bajas frecuentes y LIPOSOMALES; más riesgo con radioterapia o ANTI-HER2 (trastuzumab, mama). CHECK-POINT: miocarditis → troponina SEMANAL 6 semanas.",
   ["Otros: alquilantes (CICLOFOSFAMIDA), taxanos, inhibidores de tirosín-kinasa (sunitinib…, bevacizumab), de proteosoma (carfilzomib, bortezomib)."],
   img=["CD_T11_tabla2_cardiotoxicos.png"], siglas=[("HER2", "receptor 2 del factor de crecimiento epidérmico humano")])
c2(B3, "CD_T11 B3", "Cardiotoxicidad: a quién hacer ECOCARDIOGRAMA antes del tratamiento, seguimiento y cuándo tratar.",
   "Eco previo y derivación a cardiología si ALTO RIESGO (cardiopatía, FEVI < 50 %, edad avanzada…) o fármaco de alto riesgo (ANTRACICLINAS, ANTI-HER2 como TRASTUZUMAB, ITK) (MIR 25, 47). Ecos periódicos (MIR 10, 127) ± troponina y BNP.",
   ["Si la FEVI cae > 10 % y por debajo del 50 % → IECA + betabloqueante (CARVEDILOL) y valorar suspender el fármaco.",
    "Tras terminar: eco al año y luego cada 5 años (puede ser tardía)."],
   trampa="Taxanos: riesgo, pero NO alto → eco previo no obligatorio; trastuzumab SÍ (MIR 25, 47).",
   siglas=[FE, ("ITK", "inhibidores de tirosín-kinasa"), ("BNP", "péptido natriurético"), ("HER2", "receptor 2 del factor de crecimiento epidérmico humano")])
c2(B3, "CD_T11 B3", "Miocardiopatía del PERIPARTO: cuándo aparece, factores de riesgo, pronóstico y tratamiento.",
   "Último mes del embarazo o primeros 5 MESES posparto; MULTÍPARAS, RAZA NEGRA, > 30 AÑOS. Pronóstico: depende de que el corazón NORMALICE su tamaño (MIR 10, 155). Evitar nuevos embarazos (recurre).",
   ["Tratamiento de IC: IECA y ARA II contraindicados EN EL EMBARAZO (teratógenos) pero sí tras el parto. BROMOCRIPTINA podría ser útil (prolactina)."],
   siglas=[IC, ("IECA / ARA II", "inhibidores de la enzima convertidora / antagonistas del receptor de angiotensina")])
c2(B3, "CD_T11 B3", "MCH: definición (cifras de grosor), tipo de hipertrofia y su importancia en muerte súbita.",
   "Hipertrofia DESPROPORCIONADA a la carga: grosor ≥ 15 MM (≥ 13 mm en FAMILIARES) sin otra causa. ASIMÉTRICA, sobre todo SEPTAL (MIR 26, 124). Causa MÁS FRECUENTE de MUERTE SÚBITA en JÓVENES y ATLETAS (MIR), por arritmias en el ejercicio.",
   ["Valor normal: grosor del VI ≈ 6-11 mm."],
   pista=PROF + "la hipertrofia de la MCH NO es adaptativa (la de la HTA o la estenosis aórtica sí, por la poscarga).", siglas=[MCH, VI])
c2(B3, "CD_T11 B3", "MCH: herencia, genes más frecuentes, rentabilidad genética y FENOCOPIAS (con su tipo de hipertrofia).",
   "AUTOSÓMICA DOMINANTE; proteínas SARCOMÉRICAS: MYH7 (cadena pesada de β-miosina, CROMOSOMA 14) (MIR) y MYBPC3. Genética + en 40-60 %.",
   ["Fenocopias: FABRY, ATAXIA DE FRIEDREICH (MIR), amiloidosis, Danon, Pompe → hipertrofia SIMÉTRICA (la MCH verdadera es ASIMÉTRICA).",
    "Corazón de atleta: corazón sano (FEVI, strain y diástole normales; RM sin realce); se revierte al dejar el deporte."],
   img=["CD_T11_mnemo_FFF.png"], mnemo="Miocardiopatía hipertróFFFica: Fourteen (MYH7, cromosoma 14), Fabry, Friedreich.", siglas=[MCH])
c2(B3, "CD_T11 B3", "MCH: fisiopatología (diastólica, sistólica, obstrucción, SAM e isquemia).",
   "DISFUNCIÓN DIASTÓLICA (rigidez → presiones de llenado altas) (MIR). FEVI NORMAL pero strain reducido. Hipertrofia septal → OBSTRUCCIÓN del TSVI (gradiente → soplo). Efecto VENTURI arrastra la valva anterior mitral = SAM (25 %) → INSUFICIENCIA MITRAL. Más masa → ISQUEMIA sin lesiones coronarias.",
   [], img=["CD_T11_fig3_eco_SAM.png"], siglas=[("TSVI", "tracto de salida del ventrículo izquierdo"), ("SAM", "movimiento sistólico anterior de la mitral")])
c2(B3, "CD_T11 B3", "MCH: síntomas por orden de frecuencia y comparación con la estenosis aórtica.",
   "1.º DISNEA (diastólica) (MIR), 2.º ANGINA (75 %), 3.º SÍNCOPE (arritmias) (MIR 17, 58); empeoran con el EJERCICIO y NO dependen del gradiente. Estenosis aórtica: angina → síncope → IC.",
   [], img=["CD_T11_mnemo_EA_vs_MCH.png"], mnemo="En la estenosis aórtica el orden es «ASÍ» (Angina, Síncope, Insuficiencia); en la MCH el miocardio es tan fuerte que te «DAS» (Disnea, Angina, Síncope).",
   pista=PROF + "síncope MECÁNICO = estenosis aórtica o MCH obstructiva → eco a todo síncope con soplo; angina con coronarias sanas → piensa en EAo o MCH.", siglas=[MCH, ("EAo", "estenosis aórtica")])
c2(B3, "CD_T11 B3", "MCH y fibrilación auricular: anticoagulación, cardioversión y antiarrítmico de elección.",
   "FA más frecuente que en la población → ANTICOAGULACIÓN PERMANENTE SIEMPRE (sin mirar CHA₂DS₂-VA), puede ser con ACOD. Intentar volver a RITMO SINUSAL (la contracción auricular es clave en la IC diastólica); antiarrítmico de elección: AMIODARONA.",
   [], img=["CD_T11_recuerda_FA_MCH.png"],
   pista=PROF + "FA con EDEMA AGUDO DE PULMÓN → piensa en MCH, estenosis aórtica severa o estenosis mitral reumática severa. En MCH y amiloidosis se anticoagula siempre (como en la FA valvular) pero se pueden usar ACOD.",
   siglas=[("FA", "fibrilación auricular"), ("ACOD", "anticoagulantes orales directos")])

# ================= B4 MCH EXPLORACIÓN Y TRATAMIENTO =================
c2(B4, "CD_T11 B4", "MCH: exploración física (pulso venoso, carotídeo y auscultación) (MIR 16, 9).",
   "PVY con onda A prominente; pulso carotídeo BISFERIENS (MIR); 4.º TONO; soplo MESOSISTÓLICO EYECTIVO en BORDE ESTERNAL IZQUIERDO irradiado a carótidas (obstructiva) (MIR 10, 47) ± HOLOSISTÓLICO en la PUNTA a la axila (IM por SAM).",
   ["Pueden coexistir los dos soplos, uno solo o ninguno."], siglas=[("PVY", "presión venosa yugular"), ("SAM", "movimiento sistólico anterior de la mitral")])
c2(B4, "CD_T11 B4", "MCH: maniobras que AUMENTAN y que DISMINUYEN el soplo (y el gradiente).",
   "AUMENTAN (↓ precarga, ↓ poscarga o ↑ contractilidad): VALSALVA (MIR 23, 5; MIR 12, 44), BIPEDESTACIÓN, ejercicio isotónico, nitrito de amilo. DISMINUYEN: CUCLILLAS (↑ precarga), ejercicio ISOMÉTRICO y FENILEFRINA (↑ poscarga).",
   ["Idea: cuanto MÁS VACÍO está el VI, más se acerca el septo a la mitral → más obstrucción."],
   img=["CD_T11_recuerda_soplo_MCH.png"], det="Soplo sistólico en borde esternal izquierdo que AUMENTA con Valsalva = MCH obstructiva.", siglas=[VI])
c2(B4, "CD_T11 B4", "MCH: ECG típico (y qué hacer si hay ondas Q), MCH apical, Rx y Holter.",
   "ECG: HIPERTROFIA del VI (altos voltajes) + alteraciones ST-T (MIR 22, 23); ondas Q patológicas frecuentes (descartar AMILOIDOSIS). MCH APICAL: T GIGANTES NEGATIVAS en precordiales (MIR).",
   ["Rx: normal o crecimiento del VI. Holter 48 h al diagnóstico y en el seguimiento."],
   img=["CD_T11_MIR2022_img23_ECG_MCH.png", "CD_T11_MIR2023_img5_ECG_MCH.png"], siglas=[VI])
c2(B4, "CD_T11 B4", "MCH: ecocardiograma (qué se ve y cómo medir el gradiente), eco de esfuerzo/dobutamina, RM y fenocopias a descartar.",
   "ECO = prueba más importante (MIR): hipertrofia SEPTAL, FEVI normal, SAM en 25 % (MIR 18, 67). Medir el gradiente con VALSALVA y de PIE; si hay síntomas sin gradiente → ECO DE ESFUERZO. Eco con DOBUTAMINA CONTRAINDICADO.",
   ["RM: realce PARCHEADO en el 65 % (intramiocárdico, en zonas más hipertróficas); su extensión = peor pronóstico.",
    "Fenocopias: gammagrafía (amiloidosis); α-GALACTOSIDASA A (FABRY: sordera, angioqueratomas, córnea verticillata; ligada al X; tratamiento con agalsidasa)."],
   img=["CD_T11_fig3_eco_SAM.png"], trampa="El realce SUBENDOCÁRDICO es de la cardiopatía ISQUÉMICA, no de la MCH (MIR 26, 124).", siglas=[RM, FE])
c2(B4, "CD_T11 B4", "MCH: tratamiento de los síntomas (escalones) y fármacos CONTRAINDICADOS en la obstructiva.",
   "1.º BETABLOQUEANTE NO VASODILATADOR (MIR) (o VERAPAMILO/DILTIAZEM); diurético a dosis baja si congestión. Obstructiva ≥ 50 mmHg refractaria: + DISOPIRAMIDA o MAVACAMTEN → si NYHA III-IV o síncope: REDUCCIÓN SEPTAL (MIECTOMÍA o ALCOHOLIZACIÓN); si no se puede, marcapasos DDD.",
   ["CONTRAINDICADOS en la obstructiva: DIGOXINA (MIR 15, 49; MIR 13, 226) y VASODILATADORES (nitratos, inhibidores de la fosfodiesterasa).",
    "Evitar deporte de alta intensidad o competición (salvo bajo riesgo sin obstrucción)."],
   img=["CD_T11_fig4_tto_MCH.png"], pista="Todo lo que vacía el VI o aumenta la contractilidad EMPEORA la obstrucción.", siglas=[("DDD", "marcapasos bicameral (aurícula y ventrículo)")])
c2(B4, "CD_T11 B4", "MCH: indicaciones de DAI (secundaria y primaria con la escala HCM Risk-SCD, factores y cortes).",
   "SECUNDARIA: TV/FV con síncope, inestabilidad o muerte súbita. PRIMARIA (HCM Risk-SCD, 5 años): ≥ 6 % → DAI; 4-6 % → individualizar; < 4 % → no (salvo realce > 15 % o FEVI < 50 %).",
   ["Factores: EDAD joven, historia familiar de muerte súbita, SÍNCOPE no filiado, GRADIENTE, GROSOR máximo, tamaño de la AURÍCULA IZQUIERDA y TV NO SOSTENIDA. Niños: HCM Risk-Kids."],
   pista=PROF + "en la MCH, DAI sí; resincronizador NO (la TRC es para FEVI ≤ 35 % + QRS > 130 + BRI tras 3 meses de tratamiento).",
   siglas=[DAI, ("TV / FV", "taquicardia / fibrilación ventricular"), ("TRC", "terapia de resincronización cardiaca"), ("BRI", "bloqueo de rama izquierda")])

# ================= B5 RESTRICTIVA Y AMILOIDOSIS =================
c2(B5, "CD_T11 B5", "Miocardiopatía RESTRICTIVA: definición, mecanismo, afectación y causas (MIR 19, 65).",
   "FISIOLOGÍA RESTRICTIVA (disfunción diastólica extrema) con grosor y volumen NORMALES; BIVENTRICULAR → IC DERECHA. Causas: genética (troponina I, TNNI3), INFILTRATIVAS: AMILOIDOSIS (MIR 10, 48), HIERRO/HEMOCROMATOSIS (MIR), hiperoxaluria, sarcoidosis; RADIOTERAPIA; LOEFFLER (hipereosinofilia); fibrosis endomiocárdica (África).",
   ["En las infiltrativas el grosor suele estar AUMENTADO (fenotipo mixto MCH-MCR)."],
   trampa="El ALCOHOL da miocardiopatía DILATADA, no restrictiva (MIR 19, 65).", siglas=[MCR, IC])
c2(B5, "CD_T11 B5", "MCR: clínica, ECG, Rx y ecocardiograma.",
   "IC DERECHA: PVY muy alta, edemas, hepatomegalia, ascitis; signo de KUSSMAUL y pulso paradójico. ECG: BAJO VOLTAJE. Rx: ICT normal. ECO: FEVI CONSERVADA (MIR), DILATACIÓN BIAURICULAR severa, derrame leve; en infiltrativas, VI grueso con MOTEADO hiperecogénico.",
   [], img=["CD_T11_fig6_eco_amiloidosis.png"], pista=PROF + "disfunción diastólica tipo III = llenado RESTRICTIVO (E/A > 2), típico de la amiloidosis (Doppler tisular e').",
   siglas=[MCR, ("PVY", "presión venosa yugular"), ("ICT", "índice cardiotorácico")])
c2(B5, "CD_T11 B5", "MCR: RM, cateterismo (presiones típicas) y por qué el seno «y» es profundo.",
   "RM con gadolinio: diagnóstico etiológico y diferencial con la constrictiva. Cateterismo (si la imagen no basta; biopsia = gold standard): DIP-PLATEAU («raíz cuadrada») en ambos ventrículos + presión auricular en «W» (senos x e y PROFUNDOS).",
   ["Seno y PROFUNDO en MCR y constrictiva: el llenado rápido inicial está respetado. En el TAPONAMIENTO el seno y está DISMINUIDO (llenado comprometido toda la diástole)."],
   img=["CD_T11_fig5_presiones_MCR.png", "CD_T11_recuerda_seno_y.png"], siglas=[RM])
c2(B5, "CD_T11 B5", "Miocardiopatía RESTRICTIVA vs PERICARDITIS CONSTRICTIVA (tabla 3): calcificaciones, pulso apical, presiones, dip-plateau, voltaje, diagnóstico y tratamiento.",
   "CONSTRICTIVA: CALCIFICACIONES en Rx, pulso apical NO palpable, presiones diastólicas IGUALADAS, dip-plateau MÁS característico, bajo voltaje CASI SIEMPRE, RM/TC, PERICARDIECTOMÍA. RESTRICTIVA: sin calcio, apical palpable, VI > VD, bajo voltaje A VECES, RM (± biopsia), TRASPLANTE.",
   ["Tratamiento MCR: IC con FEVI preservada. PEOR PRONÓSTICO de las miocardiopatías (≈ 50 % de mortalidad a 5 años) → remitir a trasplante a tiempo."],
   img=["CD_T11_tabla3_MCR_vs_constrictiva.png"], pista="Enfoque MIR: saber diferenciar la MCR de la constrictiva.", siglas=[MCR, VI])
c2(B5, "CD_T11 B5", "Amiloidosis cardiaca: tipos (AL y transtirretina wild-type/hereditaria) y cuándo sospecharla.",
   "AL: cadenas ligeras. TRANSTIRRETINA (proteína hepática que transporta T4 y retinol): 90 % WILD-TYPE en ANCIANOS; 10 % HEREDITARIA en jóvenes. Sospechar en > 65 AÑOS con IC con FEVI preservada + HIPERTROFIA del VI INEXPLICADA; TA que BAJA (disautonomía); polineuropatía.",
   ["Laboratorio: troponina elevada persistente y BNP desproporcionado."],
   pista=PROF + "el típico es el abuelo de 85-90 años, hipertenso de siempre, al que ahora hay que BAJAR la medicación; con ortostatismo.",
   siglas=[IC, ("AL", "amiloidosis de cadenas ligeras"), ("BNP", "péptido natriurético")])
c2(B5, "CD_T11 B5", "Amiloidosis cardiaca: datos extracardiacos de la AL y de la transtirretina, y aspecto en el ecocardiograma.",
   "AL: MACROGLOSIA, equimosis periorbitaria «EN MAPACHE», insuficiencia renal con PROTEINURIA. TTR: SORDERA, ESTENOSIS DE CANAL LUMBAR, TÚNEL DEL CARPO BILATERAL, rotura del tendón BICIPITAL, depósitos en vítreo. ECO: VI grueso con MOTEADO hiperecogénico + derrame pericárdico.",
   [], img=["CD_T11_fig6_eco_amiloidosis.png"], pista="ECG con BAJO VOLTAJE + eco con VI GRUESO = amiloidosis (discordancia voltaje-masa).",
   siglas=[("TTR", "transtirretina")])
c2(B5, "CD_T11 B5", "Amiloidosis cardiaca: las 2 pruebas etiológicas (MIR 26, 122; MIR 22, 8) y el tratamiento de cada tipo.",
   "CADENAS LIGERAS en suero y orina (+ = AL → RM + biopsia extracardiaca) y GAMMAGRAFÍA con 99mTc (PYP, DPD, HMDP): CAPTACIÓN CARDIACA = diagnóstico de TRANSTIRRETINA (sin biopsia). Si ambas son + → biopsia endomiocárdica.",
   ["Tratamiento: IC con FEVI preservada (diuréticos). AL: quimioterapia o trasplante autólogo de médula. TTR: TAFAMIDIS (estabiliza la transtirretina).",
    "NO calcioantagonistas (forman complejos con el amiloide)."],
   img=["CD_T11_MIR2022_img8_gammagrafia_PYP.png"], siglas=[("PYP", "pirofosfato"), RM])
c2(B5, "CD_T11 B5", "Miocardiopatía por sobrecarga de HIERRO: causas, mecanismo, fenotipo, diagnóstico y tratamiento.",
   "HEMOCROMATOSIS hereditaria o TRANSFUSIONES múltiples. El hierro libre entra por canales de calcio → estrés oxidativo. Fenotipo RESTRICTIVO (a veces dilatado). Diagnóstico: RM en T2* («T2 estrella»). Tratamiento: QUELANTES (deferoxamina, deferiprona, deferasirox), pueden curarla.",
   [], siglas=[RM])

# ================= B6 TAKOTSUBO, HIPERTRABECULACIÓN, ATLETA =================
c2(B6, "CD_T11 B6", "Takotsubo (miocardiopatía de estrés) (MIR 10, 44): a quién afecta, desencadenantes y mecanismos.",
   "Transitoria; MUJERES POSMENOPÁUSICAS tras ESTRÉS físico o emocional (o exceso de catecolaminas: feocromocitoma, ictus). Papel central SIMPÁTICO: vasoespasmo, disfunción MICROVASCULAR, toxicidad directa.",
   ["NO es por enfermedad coronaria obstructiva (MIR 22, 201)."])
c2(B6, "CD_T11 B6", "Takotsubo: clínica, ECG, troponina, ecocardiograma y cómo se diferencia del SCA.",
   "Simula un SCA: dolor opresivo, cortejo vegetativo, ECG con ST ↑/↓ o T NEGATIVAS PROFUNDAS con QT largo, troponina moderada. ECO: aquinesia APICAL con base hipercontráctil = «APICAL BALLOONING».",
   ["Para diagnosticarlo: CORONARIOGRAFÍA (o TC coronario si no hay ST ↑ y la eco es típica) SIN lesiones que lo expliquen (MIR 22, 201) + descartar miocarditis."],
   img=["CD_T11_fig7_takotsubo.png"], det="Mujer posmenopáusica + estrés + «SCA» + coronarias normales + ápex balonado = takotsubo.",
   siglas=[("SCA", "síndrome coronario agudo")])
c2(B6, "CD_T11 B6", "Takotsubo: tratamiento y pronóstico.",
   "Fase aguda: BETABLOQUEANTE empírico. Al alta: IECA o ARA II hasta que se normalice la contractilidad. Fase aguda con complicaciones como un SCA; después recuperación COMPLETA y recurrencias bajas (5 %).",
   [], siglas=[("IECA / ARA II", "inhibidores de la enzima convertidora / antagonistas del receptor de angiotensina")])
c2(B6, "CD_T11 B6", "Hipertrabeculación del VI (antigua «no compactada»): qué es y qué se hace.",
   "Trabéculas del VI más largas y desarrolladas: VARIANTE NORMAL y frecuente, sin repercusión; NO requiere tratamiento ni seguimiento.",
   ["El nombre «no compactada» era incorrecto: en humanos no existe fase embrionaria de compactación."], siglas=[VI])
c2(B6, "CD_T11 B6", "Corazón de atleta: remodelado CONCÉNTRICO vs EXCÉNTRICO y cómo diferenciarlo de la MCH y la MCD.",
   "CONCÉNTRICO (deportes de fuerza + resistencia): hipertrofia SIMÉTRICA. EXCÉNTRICO (resistencia extrema: maratón, ciclismo): DILATACIÓN BIVENTRICULAR. Función sistólica y diastólica NORMALES; revierte al dejar el entrenamiento.",
   ["vs MCH: en el atleta FEVI, strain y diástole normales, hipertrofia simétrica y RM sin realce. vs MCD: en la MCD la FEVI está REDUCIDA."],
   siglas=[MCH, MCD, FE])
c2(B6, "CD_T11 B6", "Corazón de atleta: hallazgos eléctricos FISIOLÓGICOS y cuál es SIEMPRE patológico.",
   "Fisiológicos (tono VAGAL): BRADICARDIA y pausas sinusales, BAV de 1.er grado, Mobitz I e incluso BAV COMPLETO durmiendo (con el sinusal también lento), BLOQUEO DE RAMA DERECHA. SIEMPRE PATOLÓGICO: BLOQUEO DE RAMA IZQUIERDA (MIR 25, 100) → ecocardiograma.",
   ["BRI: 90 % idiopático; 10 % cardiopatía estructural (típico de la MCD).",
    "En el BAV por enfermedad del sistema de conducción, el sinusal se ACELERA (en el atleta se enlentece)."],
   siglas=[("BAV", "bloqueo auriculoventricular"), ("BRI", "bloqueo de rama izquierda")])

# ================= CASOS MIR (Libro Gordo) =================
case(B4, "CD_T11 caso", "Caso (MIR 2023 #5, reescrita) · Varón de 57 años con disnea de esfuerzo estable; soplo sistólico en borde paraesternal izquierdo cuya intensidad y duración AUMENTAN con Valsalva (ECG en la imagen). ¿Diagnóstico?",
     ["A) Insuficiencia tricuspídea", "B) Estenosis aórtica", "C) Miocardiopatía hipertrófica", "D) Insuficiencia mitral"],
     "C) MCH obstructiva.", ["Soplo sistólico que AUMENTA con Valsalva (↓ precarga) = MCH obstructiva; la estenosis aórtica y la IM DISMINUYEN con Valsalva."],
     fimg=["CD_T11_MIR2023_img5_ECG_MCH.png"])
case(B4, "CD_T11 caso", "Caso (MIR 2022 #23, reescrita) · 19 años, padre con muerte súbita, angina y síncopes de esfuerzo con palpitaciones; ECG en la imagen. ¿Qué es VERDADERO de su miocardiopatía?",
     ["A) La FEVI suele ser < 55 %", "B) Hipertrofia del tabique con obstrucción dinámica del TSVI", "C) No se asocia a disfunción diastólica", "D) El grosor del VI es normal o está disminuido"],
     "B) MCH: hipertrofia septal con obstrucción dinámica del tracto de salida.", ["ECG con altos voltajes y alteraciones de la repolarización. En la MCH la FEVI es NORMAL y el problema es la DIÁSTOLE."],
     fimg=["CD_T11_MIR2022_img23_ECG_MCH.png"], siglas=[("TSVI", "tracto de salida del VI"), FE])
case(B4, "CD_T11 caso", "Caso (MIR 2017 #58, reescrita) · Varón de 35 años con SÍNCOPE; ECG con ondas Q profundas; soplo sistólico en borde esternal izquierdo bajo. ¿Diagnóstico?",
     ["A) MCH obstructiva", "B) Estenosis mitral", "C) Insuficiencia aórtica", "D) CIA"],
     "A) MCH obstructiva.", ["Joven + síncope + soplo sistólico en borde esternal izquierdo = MCH; las ondas Q (pseudoinfarto) son frecuentes en la MCH."],
     siglas=[("CIA", "comunicación interauricular")])
case(B3, "CD_T11 caso", "Caso (MIR 2026 #124, reescrita) · Sobre la MCH, ¿cuál es CORRECTA?",
     ["A) Para diagnosticarla no hace falta excluir HTA, estenosis aórtica ni infiltrativas", "B) La obstrucción del TSVI es típica, pero puede aparecer en hipertrofias de otra causa con deshidratación o estados hiperdinámicos", "C) El realce de gadolinio típico es en anillo subendocárdico", "D) La IM de la obstructiva suele ser central por dilatación del anillo"],
     "B).", ["A: SÍ hay que excluir otras causas (≥ 15 mm sin otra explicación). C: el realce de la MCH es INTRAMIOCÁRDICO parcheado; el subendocárdico es isquémico. D: la IM por SAM es EXCÉNTRICA."], img=["CD_T11_fig3_eco_SAM.png"],
     siglas=[("TSVI", "tracto de salida del VI"), ("IM", "insuficiencia mitral")])
case(B5, "CD_T11 caso", "Caso (MIR 2022 #8, reescrita) · Varón de 86 años, HTA bien controlada, edemas y disnea progresiva; eco: hipertrofia LEVE CONCÉNTRICA con FEVI conservada; gammagrafía con pirofosfatos-99mTc en la imagen. ¿Diagnóstico?",
     ["A) IAM", "B) Gammagrafía normal", "C) Amiloidosis cardiaca por transtirretina", "D) Derrame pericárdico"],
     "C) Amiloidosis por transtirretina.", ["Anciano + IC con FEVI preservada + hipertrofia + GRAN CAPTACIÓN cardiaca de pirofosfato = TTR (la AL no capta o capta poco)."],
     fimg=["CD_T11_MIR2022_img8_gammagrafia_PYP.png"], siglas=[FE, ("TTR", "transtirretina")])
case(B5, "CD_T11 caso", "Caso (MIR 2019 #65, reescrita) · 45 años con IC izquierda; VI muy engrosado con volúmenes y FEVI normales; cateterismo: gasto bajo y presiones telediastólicas elevadas en ambos ventrículos; coronarias normales. ¿Qué es MENOS probable?",
     ["A) Amiloidosis", "B) Endocarditis de Loeffler", "C) Alcoholismo", "D) Hemocromatosis"],
     "C) Alcoholismo.", ["Es un fenotipo RESTRICTIVO (VI grueso, FEVI normal, presiones de llenado altas). Amiloidosis, Loeffler y hemocromatosis son causas de MCR; el alcohol da miocardiopatía DILATADA."])
case(B5, "CD_T11 caso", "Caso (MIR 2018 #67, reescrita) · ¿Qué hallazgo NO se encuentra en la miocardiopatía restrictiva?",
     ["A) Función sistólica normal o algo reducida", "B) Presiones de llenado izquierdas y derechas elevadas", "C) Movimiento sistólico anterior (SAM) de la mitral", "D) Bajo voltaje y trastornos de conducción en el ECG"],
     "C) El SAM es de la MCH obstructiva (efecto Venturi), no de la restrictiva.", [], img=["CD_T11_fig3_eco_SAM.png"], siglas=[("SAM", "movimiento sistólico anterior de la mitral"), ("ECG", "electrocardiograma")])
case(B3, "CD_T11 caso", "Caso (MIR 2025 #47, reescrita) · ¿Con cuál de estos fármacos en monoterapia es necesario un ecocardiograma ANTES de empezar?",
     ["A) Trastuzumab", "B) Tamoxifeno", "C) Paclitaxel", "D) Docetaxel"],
     "A) Trastuzumab (anti-HER2, riesgo de cardiotoxicidad MUY alto).", ["Los taxanos son cardiotóxicos pero de riesgo NO alto (eco previo no obligatorio). Técnica: C y D son casi iguales, así que ninguna puede ser la única correcta."])
case(B6, "CD_T11 caso", "Caso (MIR 2026 #122, reescrita) · Sobre la contracción global y segmentaria del VI, ¿cuál es CORRECTA?",
     ["A) MCD con aneurisma apical adelgazado e hiperecogénico → IAM agudo de la DA, activar código infarto", "B) El takotsubo se puede diagnosticar con ECG y eco (hipocinesia severa de todos los segmentos apicales con bases preservadas)", "C) Los trombos se pegan a los segmentos que MEJOR se contraen", "D) En la miocardiopatía arritmogénica nunca se altera la contractilidad segmentaria del VI"],
     "B) (respuesta oficial; pregunta polémica).", ["En la práctica las guías exigen además descartar enfermedad coronaria (coronariografía o TC), porque el takotsubo se confunde con un SCA. A: un aneurisma adelgazado es una secuela crónica, no un infarto agudo. C: los trombos se forman en las zonas QUE NO SE CONTRAEN."],
     img=["CD_T11_fig7_takotsubo.png"], siglas=[("DA", "arteria descendente anterior"), ("SCA", "síndrome coronario agudo")])
case(B6, "CD_T11 caso", "Caso (MIR 2022 #201, reescrita) · ¿Qué factor NO está implicado en la etiopatogenia del takotsubo?",
     ["A) Disfunción microvascular", "B) Mayor susceptibilidad de los receptores catecolaminérgicos", "C) Espasmo coronario", "D) Enfermedad coronaria obstructiva significativa"],
     "D) Enfermedad coronaria obstructiva: para diagnosticar takotsubo las coronarias NO deben tener lesiones que lo expliquen.", [])
case(B6, "CD_T11 caso", "Caso (MIR 2025 #100, reescrita) · Corazón de deportista por entrenamiento aeróbico intenso. Señala la adaptación INCORRECTA:",
     ["A) Bradicardia sinusal por tono vagal", "B) BAV de 1.er grado, Mobitz I e incluso de 3.er grado durante el sueño", "C) Bloqueo completo de rama IZQUIERDA por hipertrofia", "D) Bloqueo de rama derecha por dilatación fisiológica del VD"],
     "C) El bloqueo de rama IZQUIERDA es SIEMPRE patológico → ecocardiograma.", ["A, B y D son fisiológicas (tono vagal y dilatación del VD en resistencia)."],
     siglas=[("BAV", "bloqueo auriculoventricular")])

save('cards_t11.json')
import collections
print(len(cards), collections.Counter(c[3].split('::')[-1] for c in cards))
