# -*- coding: utf-8 -*-
from lib import *
D="MIR::Otorrinolaringologia::(Top 01) T1 Oído::B6 Complicaciones y otosclerosis"
O=[("OMA / OMC","otitis media aguda / crónica")]
card(D,"B6","Complicaciones de las otitis medias: clasificación, la más frecuente de cada grupo y si son más frecuentes en la OMA o en la OMC.",
"INTRATEMPORALES (mastoiditis, la MÁS FRECUENTE en general (MIR); petrositis; parálisis facial; laberintitis) e INTRACRANEALES (MENINGITIS, la más frecuente; absceso cerebral; tromboflebitis del seno lateral). Más frecuentes en la OMC.",
"",None,None,None,[],[],O)
card(D,"B6","Mastoiditis (MIR 23, 65): edad, clínica, signo de Jacques y señales de alarma.",
"Sobre todo en MENORES DE 3 AÑOS. Dolor + fiebre + piel retroauricular roja y edematosa con el SURCO RETROAURICULAR BORRADO + SIGNO DE JACQUES (el pabellón se despega y se desplaza hacia delante, fuera y abajo). Alarma: somnolencia, cefalea o focalidad neurológica (extensión intracraneal).",
"",None,"Niño pequeño con OMA que recae + pabellón despegado + retroauricular roja = mastoiditis.",None,["OR_T1_fig25_mastoiditis.jpg"],[],O)
card(D,"B6","Mastoiditis: prueba de elección, tratamiento y cuándo se hace mastoidectomía.",
"TC DE PEÑASCO. INGRESO + CEFTRIAXONA INTRAVENOSA + MIRINGOTOMÍA con drenaje (si el tímpano está íntegro). MASTOIDECTOMÍA si hay ABSCESO o si NO MEJORA EN 48 HORAS.",
"",None,None,"«48 h sin mejorar o pus = quirófano».",[],[("Miringotomía","pequeño corte en el tímpano para drenar el oído medio.")],[("TC","tomografía computarizada")])
card(D,"B6","Abscesos de la mastoiditis (1/2): subperióstico y de Luc (fístula de Gellé). Localización y clínica.",
"SUBPERIÓSTICO (el MÁS FRECUENTE): entre el periostio y la cortical de la mastoides → tumefacción RETROAURICULAR roja y fluctuante. DE LUC: PARED POSTERIOR DEL CAE → tumefacción de esa pared ± salida de pus (fístula de Gellé); se confunde con una otitis externa.",
"",None,None,None,["OR_T1_tabla3_abscesos_mastoiditis.png"],[],[("CAE","conducto auditivo externo")])
card(D,"B6","Abscesos de la mastoiditis (2/2): de Bezold y de Mouret. Localización y clínica.",
"BEZOLD: punta de la mastoides, ENTRE EL ECM Y EL DIGÁSTRICO → tumefacción LATEROCERVICAL + TORTÍCOLIS. MOURET: por DEBAJO DEL DIGÁSTRICO hacia el espacio RETROFARÍNGEO → tortícolis, trismus, abombamiento faríngeo y RIESGO DE MEDIASTINITIS.",
"",None,None,"«Bezold baja al cuello (ECM); Mouret se Mete hacia el Mediastino».",["OR_T1_tabla3_abscesos_mastoiditis.png"],[],[("ECM","músculo esternocleidomastoideo")])
card(D,"B6","Parálisis facial otógena: diferencias entre la de la OMA y la del colesteatoma (instauración, tratamiento y segmento afectado).",
"OMA: BRUSCA → miringotomía ± drenaje + antibiótico. COLESTEATOMA (la causa más frecuente de parálisis facial otógena): LENTA → CIRUGÍA INMEDIATA revisando el 2.º CODO del facial (el segmento más afectado).",
"",None,None,None,[],[],O)
card(D,"B6","Petrositis y síndrome de Gradenigo: edad, tríada, pares implicados, diagnóstico y tratamiento.",
"Niños < 7 años. La infección llega a la punta del peñasco (pegada al ganglio de Gasser y al VI). GRADENIGO = OMA + DOLOR RETROORBITARIO (V) + DIPLOPÍA por estrabismo (VI), del mismo lado. TC (± RM para descartar complicaciones intracraneales). CEFALOSPORINA DE 3.ª GENERACIÓN ± cirugía.",
"Petrositis no es sinónimo de Gradenigo: puede haber afectación del ápex sin pares afectados.",
"Otitis + dolor detrás del ojo + visión doble = Gradenigo.",None,"«V de doloR, VI de Visión doble».",[],[("Ganglio de Gasser","ganglio del nervio trigémino (V par).")],O)
card(D,"B6","Laberintitis serosa vs purulenta: causa más frecuente, hipoacusia y dirección del nistagmo.",
"Causa: sobre todo colesteatoma que erosiona el conducto semicircular HORIZONTAL. SEROSA: hipoacusia de percepción (REVERSIBLE) + vértigo con nistagmo IRRITATIVO hacia el lado ENFERMO. PURULENTA (MIR): necrosis del laberinto, hipoacusia IRREVERSIBLE, nistagmo PARALÍTICO hacia el lado SANO («el nistagmo huye del pus»). Tratamiento de la purulenta: quitar el colesteatoma + laberintectomía + antibiótico.",
"La serosa es la excepción a la regla «el nistagmo mira al sano», porque el laberinto está irritado (hiperfunción).",
"Nistagmo que «huye» al sano + sordera total = laberintitis purulenta.",None,"«El nistagmo huye del pus».",[],[],[])
card(D,"B6","Meningitis otógena: frecuencia, germen y tratamiento.",
"Es la complicación INTRACRANEAL más frecuente de la OMA; germen: S. PNEUMONIAE (MIR); antibiótico intravenoso ± cirugía.",
"",None,None,None,[],[],O)
card(D,"B6","Tromboflebitis del seno lateral (sigmoide) (MIR 25, 4): clínica, signo de Griesinger, diagnóstico y tratamiento.",
"MASTOIDITIS + HIPERTENSIÓN INTRACRANEAL (fiebre alta, cefalea, vómitos, papiledema, pares bajos). GRIESINGER: eritema y edema retroauricular por congestión de las venas emisarias. Elección: RM o ANGIO-RM; en la TC con contraste: signo del DELTA VACÍO. Tratamiento: antibiótico de amplio espectro + cirugía.",
"El trombo puede extenderse a la yugular interna o al seno cavernoso; puede dar hidrocefalia otógena.",
"Mastoiditis + signos de hipertensión intracraneal = trombosis del seno lateral.",None,None,[],[],[("TC / RM","tomografía / resonancia")])
card(D,"B6","Absceso cerebeloso otógeno: clínica, diagnóstico y tratamiento.",
"DISMETRÍA y apraxia cerebelosa (+ fiebre); diagnóstico por TC o RM (MIR 23, 1); tratamiento: DRENAJE + antibiótico intravenoso.",
"",None,"Colesteatoma + inestabilidad y dismetría del mismo lado = absceso cerebeloso.",None,[],[],[("TC / RM","tomografía / resonancia")])
card(D,"B6","Tabla resumen de las otitis (1/3): otitis externa difusa vs otitis externa maligna (germen, clínica, diagnóstico, tratamiento y complicaciones).",
"DIFUSA: Pseudomonas/S. aureus; dolor, otorrea, hipoacusia leve; otoscopia; limpieza + gotas antibióticas con corticoide; celulitis o pericondritis. MALIGNA: Pseudomonas en diabéticos o inmunodeprimidos; otorrea persistente, granulación, parálisis facial; otoscopia, TC, gammagrafía Tc-99; ciprofloxacino intravenoso prolongado + control de la diabetes; osteomielitis temporal, meningitis, trombosis.",
"",None,None,None,["OR_T1_tabla4_diferencial_otitis.png"],[],[])
card(D,"B6","Tabla resumen de las otitis (2/3): OMA vs otitis serosa.",
"OMA: neumococo, H. influenzae, Moraxella; otalgia intensa + fiebre (el dolor cede con la otorrea); tímpano rojo y abombado; amoxicilina; mastoiditis, perforación, meningitis. SEROSA: disfunción de la trompa; hipoacusia sin dolor; tímpano retraído + timpanometría; conservador, drenajes si persiste; otitis adhesiva.",
"",None,None,None,["OR_T1_tabla4_diferencial_otitis.png"],[],O)
card(D,"B6","Tabla resumen de las otitis (3/3): OMC simple vs colesteatoma.",
"SIMPLE: perforación CENTRAL, otorrea indolora; antibiótico tópico + timpanoplastia; erosión de la cadena. COLESTEATOMA: epitelio escamoso con osteólisis; otorrea FÉTIDA, perforación MARGINAL en pars fláccida; otoscopia (escamas), TC (destrucción ósea), RM (difusión); CIRUGÍA obligatoria; mastoiditis, fístula laberíntica, meningitis, abscesos.",
"",None,None,None,["OR_T1_tabla4_diferencial_otitis.png"],[],O)
card(D,"B6","Otosclerosis (1/2): herencia, epidemiología, dónde se forma el hueso y clínica (con las 2 paracusias).",
"AUTOSÓMICA DOMINANTE (50-60 %), expresividad variable (MIR); MUJERES (2:1), raza blanca; EMPEORA CON EL EMBARAZO; BILATERAL en el 80 %. Hueso nuevo en la cápsula del laberinto, sobre todo en la VENTANA OVAL (MIR) → fija la PLATINA DEL ESTRIBO. Hipoacusia de TRANSMISIÓN progresiva y bilateral + acúfenos + autofonía. Paracusia de WILLIS (oye MEJOR con ruido) y de WEBER (peor al masticar).",
"",
"Mujer joven + hipoacusia de transmisión bilateral progresiva + tímpano normal + empeora en el embarazo = otosclerosis.",None,"«Willis = Wow, con ruido oigo mejor».",["OR_T1_fig26_otosclerosis.png"],[],[])
card(D,"B6","Otosclerosis (2/2): otoscopia, acumetría, impedanciometría, audiometría, tratamiento e imitadores.",
"Tímpano NORMAL (signo de SCHWARTZ: mancha rosada en el promontorio). Rinne −, Weber al afectado, Schwabach alargado, GELLÉ NEGATIVO. Complianza algo disminuida y REFLEJO ESTAPEDIAL disminuido o AUSENTE. Audiometría: transmisión con MUESCA DE CARHART (caída de la VO en 2000 Hz). Tratamiento: ESTAPEDECTOMÍA (MIR) o estapedotomía; si la rechaza, fluoruro sódico + audífono. Imitadores: Paget, osteítis fibrosa, osteogénesis imperfecta, enfermedades ligadas al X.",
"",
"Caída de la VO en 2000 Hz = muesca de Carhart = otosclerosis.",None,None,["OR_T1_MIR2019_img31_anotada.png"],[],[("VO","vía ósea")])
card("MIR::Otorrinolaringologia::(Top 01) T1 Oído::B2b Valores normales (por grupos)","B6 valores","Números clave · GRUPO 10 · COMPLICACIONES y OTOSCLEROSIS: edad de la mastoiditis y la petrositis, cuándo se hace mastoidectomía, herencia y bilateralidad de la otosclerosis y frecuencia de la muesca de Carhart.",
"Mastoiditis < 3 años; petrositis < 7 años; mastoidectomía si no mejora en 48 h; otosclerosis AD 50-60 %, mujeres 2:1, bilateral 80 %; Carhart en 2000 Hz.",
"",None,None,None,[],[],[])
# casos
card(D,"B6 caso MIR","Niño de 22 meses con OMA bilateral que mejoró con antibiótico; a los 12 días vuelve la fiebre, el pabellón está desplazado hacia fuera y abajo y la piel retroauricular roja y edematosa. ¿Diagnóstico?<br>A) Otitis externa<br>B) Mastoiditis<br>C) Condritis<br>D) Celulitis",
"B) Mastoiditis.","Signo de Jacques (pabellón despegado) + piel retroauricular inflamada tras una OMA en un menor de 3 años.","Pabellón despegado tras una OMA = mastoiditis.",None,None,["OR_T1_fig25_mastoiditis.jpg"],[],O)
card(D,"B6 caso MIR imagen","Varón de 45 años con otorrea izquierda fluctuante desde la infancia, epitelio en el ático, inestabilidad con lateropulsión y dismetría izquierdas, febrícula y leucocitosis. TC: ¿diagnóstico?<br><img src=\"OR_T1_MIR2023_img1.png\"><br>A) Laberintitis purulenta<br>B) Meningitis otógena<br>C) Absceso cerebeloso<br>D) Trombosis del seno sigmoide",
"C) Absceso cerebeloso.",
"🔍 <b>Cómo leer la TC:</b> es un corte axial de la fosa posterior. En TC y RM <b>el lado izquierdo del paciente aparece a la DERECHA de la imagen</b>. En el hemisferio cerebeloso de ese lado se ve una <b>zona redondeada más OSCURA</b> (hipodensa) que el resto del cerebelo: es la colección de pus. Compara con el otro lado: la mastoides del lado sano (izquierda de la imagen) tiene puntos NEGROS de aire, y la del lado enfermo no. Colesteatoma (ático) + clínica cerebelosa del mismo lado + lesión hipodensa en el cerebelo = absceso.",
"Colesteatoma + dismetría del mismo lado = absceso cerebeloso.",None,None,["OR_T1_MIR2023_img1.png"],[],[("TC","tomografía computarizada")])
card(D,"B6 caso MIR imagen","Niña de 7 años con otalgia y otorrea derechas de 3 semanas; tras recaer aparece una tumefacción retroauricular. RM (flecha): ¿qué sugiere?<br><img src=\"OR_T1_MIR2025_img4.png\"><br>A) Absceso subperióstico<br>B) Trombosis venosa (seno lateral)<br>C) Absceso cerebral retromastoideo<br>D) Cerebritis",
"B) Trombosis venosa cerebral del seno lateral (sigmoide).",
"🔍 <b>Cómo leer la RM:</b> es una RM axial con contraste a la altura de la fosa posterior. Los senos venosos llenos de sangre que circula <b>captan el contraste y se ven BLANCOS</b> (mira el seno del lado sano, el óvalo blanco a la derecha de la imagen). La flecha señala el seno del lado enfermo: tiene el <b>centro OSCURO con un borde que capta</b> → hay un trombo dentro que no deja pasar el contraste (el equivalente del «delta vacío» de la TC). A (subperióstico) estaría FUERA del hueso, bajo la piel, y no explica un hallazgo dentro del cráneo; C y D serían lesiones del parénquima cerebral.",
"Mastoiditis + seno venoso que no se rellena = tromboflebitis del seno lateral.",None,None,["OR_T1_MIR2025_img4.png"],[],[("RM","resonancia magnética")])
card(D,"B6 caso","Niño de 5 años con OMA derecha que, pese al tratamiento, presenta dolor detrás del ojo derecho y diplopía al mirar a la derecha. ¿Cuadro?<br>A) Gradenigo<br>B) Bezold<br>C) Laberintitis serosa<br>D) Parálisis facial otógena",
"A) Síndrome de Gradenigo (petrositis).","V (dolor retroorbitario) + VI (no abduce → diplopía al mirar al lado afectado).",None,None,None,[],[],O)
card(D,"B6 caso","Mujer de 32 años con hipoacusia bilateral progresiva que empeoró con el embarazo, oye mejor con ruido, tímpano normal y caída de la VO en 2000 Hz. ¿Tratamiento de elección?<br>A) Corticoides<br>B) Drenajes<br>C) Estapedectomía<br>D) Timpanoplastia con mastoidectomía",
"C) Estapedectomía.","Es una otosclerosis (Willis + Carhart + embarazo). Si rechaza la cirugía: fluoruro sódico + audífono.",None,None,None,[],[],[("VO","vía ósea")])
card(D,"B6 caso","Paciente con colesteatoma y vértigo intenso, sordera total e irreversible de ese oído y nistagmo hacia el lado SANO. ¿Complicación?<br>A) Laberintitis serosa<br>B) Laberintitis purulenta<br>C) Mastoiditis<br>D) Petrositis",
"B) Laberintitis purulenta.","Necrosis del laberinto: sordera irreversible + nistagmo paralítico hacia el sano («huye del pus»). En la serosa, la hipoacusia es reversible y el nistagmo va hacia el enfermo.",None,None,None,[],[],[])
save('cards_b6.json'); print(len(cards))
