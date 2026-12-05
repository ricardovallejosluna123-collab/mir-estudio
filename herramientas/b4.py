# -*- coding: utf-8 -*-
from lib import *
D="MIR::Otorrinolaringologia::(Top 01) T1 Oído::B4 Calórica y patología del oído externo"
C=[("CAE","conducto auditivo externo")]
card(D,"B4","Prueba calórica: ¿con qué temperaturas se hace, qué conducto semicircular estimula y hacia dónde va el nistagmo al irrigar agua FRÍA en el oído derecho?",
"30 °C y 44 °C; conducto semicircular HORIZONTAL; agua fría en OD → nistagmo IZQUIERDO (el nistagmo «huye» del frío).",
"El gradiente térmico mueve la endolinfa del conducto horizontal. Se comparan las 4 respuestas (frío y calor en cada oído) para ver si hay hipofunción.",
None,None,"«El FRÍO HUYE (lado contrario); el caliente va al mismo lado».",[],[],[("OD","oído derecho")])
card(D,"B4","Video head impulse test (vHIT): ¿qué explora y cómo?",
"El reflejo vestíbulo-ocular de los 6 conductos semicirculares: con gafas con cámara se registra si el ojo se mueve en sentido contrario al giro brusco de la cabeza para no perder el punto que mira.",
"Cuanto más se parece la respuesta del ojo al movimiento de la cabeza, mejor funciona el reflejo.",None,None,None,[],[],[("vHIT","video head impulse test")])
card(D,"B4","Otohematoma: ¿qué es, qué complicación deja y cómo se trata?",
"Hematoma SUBPERICONDRAL del pabellón (por traumatismo). Si se repite → «OREJA EN COLIFLOR». Tratamiento: EVACUAR (punción o cirugía) + antibiótico + compresión.",
"Se evacúa para que no se infecte y para que el cartílago no se deforme.",
"Boxeador con oreja deformada = otohematomas repetidos.",None,None,["OR_T1_fig12_desgarro_pabellon.jpg"],[],[])
card(D,"B4","Heridas y avulsión del pabellón; perniosis: ¿qué hay que hacer en cada caso?",
"Heridas: CUBRIR SIEMPRE el cartílago (riesgo de pericondritis). Avulsión total: sutura con microcirugía en < 3 h + heparina + antibiótico. Perniosis (nódulos por frío): calentar progresivamente + antibiótico, SIN manipular ni desbridar.",
"",None,None,None,["OR_T1_fig12_desgarro_pabellon.jpg"],[],[])
card(D,"B4","Otitis externa eccematosa, miringitis bullosa y erisipela del pabellón: causa, pista clínica y tratamiento.",
"Eccematosa: prurito y costras → corticoide tópico. Miringitis bullosa: Mycoplasma pneumoniae (hemorrágica: virus de la gripe), otalgia intensa + ampollas hemorrágicas en el tímpano y el CAE → gotas antibióticas + analgesia. Erisipela: estreptococo, lesión roja y caliente de bordes elevados + fiebre → penicilina.",
"",
"Ampollas hemorrágicas en el tímpano = miringitis bullosa (Mycoplasma).",None,None,[],[],C)
card(D,"B4","Síndrome de Ramsay Hunt (herpes zóster ótico): agente, clínica (4 datos + posible VIII) y tratamiento.",
"Virus varicela-zóster. Otalgia intensa (precedida de escozor) + VESÍCULAS en el pabellón y el CAE + adenopatía pretragal + PARÁLISIS FACIAL (peor pronóstico que la de Bell); puede dar hipoacusia neurosensorial y vértigo (VIII). Tratamiento: ANTIVÍRICO (aciclovir, famciclovir, valaciclovir) + antisépticos + CORTICOIDES SISTÉMICOS.",
"Las vesículas salen en el área de Ramsay Hunt (concha y CAE), inervada por el VII.",
"Vesículas en el oído + parálisis facial = Ramsay Hunt → antivírico + corticoide.",None,None,[],[],C+[("VVZ","virus varicela-zóster")])
card(D,"B4","Otomicosis: gérmenes, cómo distinguirlos, clínica, factores de riesgo y tratamiento.",
"Candida (otorrea BLANCA) y Aspergillus niger (NEGRA). Prurito intenso + otalgia + otorrea ALGODONOSA. Riesgo: agua, antibióticos prolongados, manipulación, otitis externa previa. Tratamiento: LIMPIEZA + ANTIFÚNGICOS TÓPICOS (imidazoles, alcohol boricado, povidona yodada); vía oral si es resistente.",
"",
"Picor intenso + «algodón» tras gotas antibióticas = otomicosis.",None,"«Negro = Niger».",["OR_T1_fig13_otomicosis.jpg"],[],C)
card(D,"B4","Otitis externa circunscrita (forúnculo): germen, localización y tratamiento.",
"S. AUREUS en un folículo pilosebáceo del TERCIO EXTERNO del CAE; trago +. Tratamiento: CLOXACILINA ORAL + pomada antibiótica + drenaje si hay fluctuación.",
"",None,"Inflamación localizada en la entrada del CAE = forúnculo.",None,[],[],C)
card(D,"B4","Otitis externa difusa (del nadador): gérmenes por orden (MIR), clínica y tratamiento de elección.",
"1.º PSEUDOMONAS AERUGINOSA, 2.º S. aureus. Otalgia con TRAGO + y otorrea; hipoacusia si el CAE se cierra por la inflamación (MIR 20, 74). Tratamiento: aspirado + CIPROFLOXACINO TÓPICO (de elección) (MIR 15, 141) ± corticoide tópico; vía oral si es resistente.",
"Factores: piscinas, erosiones, manipulación (alteran el pH de la piel).",
"Joven sano + otalgia con trago + + otorrea = otitis externa difusa.",None,None,["OR_T1_fig14_otitis_externa_difusa.jpg"],[],C)
card(D,"B4","Otitis externa MALIGNA (1/2): paciente típico, germen, clínica y signo PATOGNOMÓNICO.",
"DIABÉTICO (anciano, mal controlado) o inmunodeprimido; PSEUDOMONAS AERUGINOSA; empieza como una otitis externa difusa pero NO MEJORA con el tratamiento habitual (MIR 17, 105); signo patognomónico: TEJIDO DE GRANULACIÓN EN EL CAE.",
"Mortalidad del 50 %.",
"Trampa MIR: «el germen más frecuente es Haemophilus» → FALSO (es Pseudomonas).",
"Diabético mayor + otitis que no cura + granulación en el CAE = otitis externa maligna.",None,[],[],C)
card(D,"B4","Otitis externa MALIGNA (2/2): extensión (pares craneales en orden), pruebas (TC, Tc-99, Ga-67) y tratamiento.",
"Osteomielitis de la base del cráneo: PRIMERO el VII (parálisis facial) y luego IX, X, XI y XII → meningitis y abscesos. Diagnóstico: clínica + otoscopia + TC + gammagrafía con Tc-99 (diagnóstico PRECOZ) y con Ga-67 (indica CURACIÓN). Tratamiento HOSPITALARIO: controlar la diabetes + CIPROFLOXACINO a dosis altas 6-8 SEMANAS (intravenoso al inicio) ± desbridamiento.",
"",
"Parálisis facial en una otitis externa = extensión de la infección (maligna).",None,"«Tecnecio = Temprano; Galio = Ganó (curación)».",[],[],C+[("TC","tomografía computarizada"),("Tc-99 / Ga-67","tecnecio / galio radiactivos (gammagrafía)")])
card(D,"B4","Pericondritis del pabellón: germen, causa típica y tratamiento.",
"PSEUDOMONAS, tras heridas o PIERCING. Antibiótico oral (ceftazidima, ciprofloxacino) + compresión; DRENAR si hay fluctuación (absceso).",
"",None,None,"«Pseudomonas = agua y diabéticos»: nadador, maligna y piercing.",[],[],[])
card(D,"B4","Tapón de cerumen: ¿dónde se produce el cerumen y cuáles son las 3 formas de extracción con sus contraindicaciones?",
"Solo en el TERCIO EXTERNO (cartilaginoso). 1) IRRIGACIÓN con agua templada: solo con TÍMPANO ÍNTEGRO; en mayores y diabéticos, con agua ESTÉRIL (riesgo de otitis externa maligna). 2) ASPIRACIÓN bajo microscopio. 3) CERUMINOLÍTICOS: NO si hay dermatitis, otitis externa o PERFORACIÓN.",
"Los bastoncillos empujan el cerumen hacia dentro y pueden lesionar el tímpano.",
"Diabético + irrigación → agua estéril.",None,None,["OR_T1_fig15_bastoncillos.jpg"],[],[])
card(D,"B4","Cuerpo extraño en el CAE: ¿cómo se saca si es inanimado y qué se hace PRIMERO si es animado?",
"Inanimado: igual que el tapón. Animado (insecto): PRIMERO instilar ALCOHOL o un anestésico (matarlo) y DESPUÉS extraerlo.",
"",None,None,None,["OR_T1_fig16_piedra_CAE.jpg"],[],C)
card(D,"B4","Malformaciones del oído externo: ¿con qué se asocian, cuáles son menores y cuáles graves, y cuándo afectan a la audición?",
"Externo y medio suelen ir JUNTOS; el interno va aparte. Menores: orejas en asa, fístulas o quistes preauriculares (raíz del hélix, mamelones de His). Graves: MICROTIA y ANOTIA. Solo afectan a la audición si hay AGENESIA DEL CAE.",
"",None,None,None,["OR_T1_fig17_malformacion_atresia.jpg"],[],C)
card(D,"B4","Fístula auriculocervical: origen embriológico, trayecto, relación con el hioides, clínica y tratamiento.",
"Mala unión del 1.er ARCO con la 1.ª HENDIDURA branquial. Va del CAE o el pabellón al cuello ENTRE LA PARÓTIDA Y EL FACIAL, SIEMPRE POR ENCIMA DEL HIOIDES. Da síntomas al infectarse (tumefacción bajo el ángulo mandibular + otorrea). Antibiótico en la fase aguda y después EXÉRESIS.",
"",None,None,None,[],[],C)
card(D,"B4","Osteoma vs exostosis del CAE.",
"OSTEOMA: tumor benigno MÁS FRECUENTE del CAE, ÚNICO, óseo, cubierto de piel normal; TC y fresado. EXOSTOSIS: no son tumores; focos MÚLTIPLES y BILATERALES por periostitis en deportistas ACUÁTICOS (natación, surf); se quitan si dan hipoacusia o retienen agua.",
"",
"Surfista con varias masas óseas bilaterales en el CAE = exostosis.",None,"«Osteoma = One (uno)»; «eXostosis = eXtra (varias) + agua».",["OR_T1_fig18_exostosis.jpg"],[],C)
card(D,"B4","Tumores malignos del oído externo: ¿dónde son más frecuentes, cuál es el más frecuente del pabellón y cuál el del CAE, y cómo se tratan?",
"Más en el PABELLÓN. Pabellón → BASOCELULAR; CAE → ESPINOCELULAR; también melanoma. Tratamiento: exéresis precoz con márgenes.",
"",None,None,"«Basocelular en el Borde (pabellón); eSpinocelular en el conduCto».",["OR_T1_fig19_carcinoma_antehelix.jpg"],[],C)
# casos
card(D,"B4 caso MIR","Varón de 27 años, sano, con otalgia derecha intensa de horas que empeora al presionar el trago, otorrea purulenta, taponamiento, prurito e hipoacusia leve; CAE muy inflamado. ¿Diagnóstico?<br>A) Otitis media seromucosa<br>B) Otitis externa difusa<br>C) Otitis externa maligna<br>D) OMA perforada",
"B) Otitis externa difusa.",
"Trago + y otorrea con un CAE inflamado = otitis EXTERNA. No es maligna: el paciente es joven y sano, no es diabético y no hay granulación. La serosa no duele. La OMA perforada no da trago +.",
"Trago positivo = oído externo.",None,None,[],[],C+[("OMA","otitis media aguda")])
card(D,"B4 caso MIR","Diabético de 75 años mal controlado, con otalgia y otorrea que no mejoran con ciprofloxacino tópico; ahora tiene parálisis facial ipsilateral, granulación en el CAE y osteomielitis del peñasco en la TC. Señala la FALSA:<br>A) Más frecuente en diabéticos ancianos e inmunodeprimidos<br>B) El germen más implicado es Haemophilus influenzae<br>C) El tratamiento es antibiótico intravenoso 6-8 semanas<br>D) La afectación del facial indica extensión de la infección",
"B) FALSA: el germen es Pseudomonas aeruginosa, no Haemophilus.",
"A, C y D son ciertas. Ojo: en las preguntas de «señala la FALSA», hay que buscar el dato erróneo; el tratamiento de 6-8 semanas (C) es correcto.",
"Otitis externa maligna = Pseudomonas.",None,None,[],[],C+[("TC","tomografía computarizada")])
card(D,"B4 caso","Mujer de 60 años con otalgia urente intensa desde hace 2 días; hoy tiene vesículas en la concha y el CAE derechos, una adenopatía pretragal y no puede cerrar el ojo derecho. ¿Diagnóstico y tratamiento?<br>A) Bell; solo corticoides<br>B) Ramsay Hunt; antivírico + corticoides sistémicos<br>C) Otitis externa maligna; ciprofloxacino intravenoso<br>D) Miringitis bullosa; gotas antibióticas",
"B) Ramsay Hunt: antivírico + corticoides sistémicos.",
"Vesículas en el área del VII + parálisis facial = herpes zóster ótico. La parálisis de Bell no tiene vesículas.",None,None,None,[],[],C)
card(D,"B4 caso","Nadador de 35 años tras 2 semanas de gotas antibióticas, con picor intenso y otorrea algodonosa negruzca. ¿Germen y tratamiento?<br>A) Pseudomonas; ciprofloxacino tópico<br>B) Aspergillus niger; limpieza + antifúngico tópico<br>C) Candida; fluconazol intravenoso<br>D) S. aureus; cloxacilina",
"B) Aspergillus niger: limpieza + antifúngico tópico.",
"Picor + algodón + antibióticos previos = otomicosis; el color negro = Aspergillus niger (Candida es blanca).",None,None,None,["OR_T1_fig13_otomicosis.jpg"],[],[])
card(D,"B4 caso","Diabético de 78 años con un tapón de cerumen y el tímpano íntegro. Si se extrae por irrigación, ¿qué precaución es la correcta?<br>A) Agua fría<br>B) Agua estéril, por el riesgo de otitis externa maligna<br>C) Contraindicado cualquier método<br>D) Ceruminolíticos aunque tenga una otitis externa",
"B) Agua estéril.",
"En mayores y diabéticos se usa agua estéril (templada) para no inocular Pseudomonas. Los ceruminolíticos están contraindicados si hay otitis externa.",None,None,None,[],[],[])
save('cards_b4.json'); print(len(cards))
