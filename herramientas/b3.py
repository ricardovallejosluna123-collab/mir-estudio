# -*- coding: utf-8 -*-
from lib import *
D="MIR::Otorrinolaringologia::(Top 01) T1 Oído::B3 Pruebas auditivas y vestibulares"
S=[("CCE","células ciliadas externas (amplifican el sonido dentro de la cóclea)"),("Coclear / retrococlear","lesión en la cóclea / detrás de la cóclea: nervio VIII o tronco (p. ej., neurinoma)")]
SP=[("PEATC","potenciales evocados auditivos del tronco cerebral")]
SR=[("RVE","reflejos vestibuloespinales: mantienen el cuerpo recto (Romberg, Bárány, Unterberger, Babinski-Weil)")]

card(D,"B3","Audiograma: O y &lt; juntas que caen hacia los agudos (40 → 80 dB). ¿Qué oído y qué tipo de hipoacusia?<br><img src=\"OR_T1_fig8_neurosensorial_OD.png\">",
"Oído DERECHO; hipoacusia NEUROSENSORIAL (percepción).",
"O = VA derecha, &lt; = VO derecha. Las dos vías van JUNTAS y caídas → el daño está en la cóclea o el nervio. Afecta más a los agudos, lo típico de la percepción.",
None,"Dos líneas juntas y caídas = percepción.",None,[],[],[("VA / VO","vía aérea / vía ósea"),("dB","decibelios")])
card(D,"B3","Audiograma del oído izquierdo: &gt; (VO) caída entre 30-70 dB y X (VA) todavía peor, entre 60-85 dB, con gap. ¿Qué tipo de hipoacusia?<br><img src=\"OR_T1_fig9_mixta_OI.png\">",
"Hipoacusia MIXTA del oído izquierdo.",
"La VO también está caída (la cóclea está afectada) Y además hay gap entre VA y VO (componente de transmisión). Caídas + separadas = mixta.",
None,"Juntas y caídas = percepción · VO normal con gap = transmisión · VO caída CON gap = mixta.",None,[],[],[("VA / VO","vía aérea / vía ósea")])
card(D,"B3","Logoaudiometría (audiometría verbal): ¿cómo es la curva en la hipoacusia de transmisión, en la percepción coclear y en la retrococlear?",
"Transmisión: forma normal, llega al 100 %, desplazada a la derecha. Coclear: no llega al 100 % y cae en campana (ROLL-OVER). Retrococlear: meseta, y la verbal mucho peor que la tonal.",
"<ul><li>Eje vertical: % de palabras entendidas; eje horizontal: intensidad (dB).</li><li><b>Transmisión</b>: entiende todo, solo necesita más volumen.</li><li><b>Coclear</b>: al subir el volumen se distorsiona y entiende menos (roll-over).</li><li><b>Retrococlear</b> (neurinoma): oye los pitidos, pero no entiende las palabras → discrepancia entre la audiometría tonal y la verbal.</li></ul>",
"Verbal mucho peor que la tonal → pensar en NEURINOMA (retrococlear).",None,"«Roll-over = Rueda la campana = cóclea».",[],[],S)
card(D,"B3","Audiometría supraliminar: ¿qué es el RECLUTAMIENTO, en qué lesión aparece, qué estructura está dañada y con qué pruebas se estudia?",
"Pequeñas subidas de volumen se sienten ENORMES (el umbral de molestia llega antes). Típico de la lesión COCLEAR (MIR 14, 214), por daño de las CCE. Pruebas de Fowler y SISI.",
"Falta en las lesiones retrococleares.",
"Reclutamiento = coclear.",None,"«Reclutamiento = Receptor (cóclea)».",[],[],S)
card(D,"B3","Audiometría supraliminar: ¿qué es la ADAPTACIÓN PATOLÓGICA (fatiga auditiva), en qué lesión aparece, qué está dañado y con qué pruebas se estudia?",
"Ante un sonido mantenido, el paciente deja de oírlo y necesita más volumen. Típica de la lesión RETROCOCLEAR (nervio auditivo). Tone decay y audiometría de Bekesy.",
"",
"Fatiga auditiva = retrococlear = nervio.",None,"«Fatiga = Fibra nerviosa».",[],[],S)
card(D,"B3","Otoemisiones acústicas: ¿qué son, quién las produce, para qué se usan y qué se hace si son negativas?",
"Vibraciones producidas por las CCE, recogidas con una sonda en el CAE. Son el CRIBADO auditivo del recién nacido. Positivas = la cóclea funciona; negativas NO confirman sordera → confirmar con PEATC.",
"",
"Otoemisiones negativas en el RN → siguiente paso: PEATC.",None,None,[],[],S+SP+[("CAE","conducto auditivo externo"),("RN","recién nacido")])
card(D,"B3","PEATC: ¿qué miden, en quién son útiles y cuál es su papel principal?",
"Registran con electrodos la respuesta eléctrica de la vía auditiva (latencia y umbral de la ONDA V). Audiometría OBJETIVA: niños, no colaboradores y simuladores. Es la prueba MÁS IMPORTANTE para distinguir lesión coclear de retrococlear.",
"Si la onda V llega tarde (latencia alargada), el problema está en el nervio o el tronco (p. ej., neurinoma).",
"Coclear vs retrococlear → PEATC. Simulador → PEATC.",None,None,[],[],S+SP)
card(D,"B3","Impedanciometría (timpanometría): ¿qué mide y qué dos rasgos de la curva se miran?",
"Mide la COMPLIANZA: la facilidad con la que se mueve el conjunto tímpano-huesecillos al cambiar la presión. Se mira el TRAZADO de la curva y DÓNDE está el pico (punto de máxima complianza).",
"La impedancia es la resistencia al paso del sonido; los aparatos miden su inversa, la complianza. También informa indirectamente de la función de la trompa de Eustaquio.",
None,None,None,["OR_T1_fig10_timpanogramas.png"],[],[])
card(D,"B3","Tipos de timpanograma A y B: ¿cómo son y qué causas tiene cada uno?",
"A · NORMAL: pico en 0 (presión igual a ambos lados del tímpano). B · DISMINUIDO o PLANO: tímpano rígido → OTITIS SEROSA (puede ser plano), adherencias, timpanoesclerosis, otosclerosis.",
"",
"Otitis serosa → timpanograma plano.",None,"«Rígido (líquido o hueso) → curva baja».",["OR_T1_fig10_timpanogramas.png"],[],[])
card(D,"B3","Tipos de timpanograma C y D: ¿cómo son y qué causas tiene cada uno?",
"C · DESPLAZADO A PRESIONES NEGATIVAS (pico a la izquierda): DISFUNCIÓN DE LA TROMPA (ototubaritis). D · AUMENTADO: LUXACIÓN o DESCONEXIÓN de la cadena de huesecillos.",
"En la disfunción tubárica el aire del oído medio se reabsorbe y la presión allí baja (negativa).",
"Oído taponado tras un catarro, sin líquido → pico en presiones negativas.",None,"«Trompa cerrada → pico a la izquierda; cadena rota (suelta) → curva alta».",["OR_T1_fig10_timpanogramas.png"],[],[])
card(D,"B3","Reflejo estapedial: ¿con qué estímulo se dispara y cuál es su arco reflejo completo?",
"Sonido &gt; 70 dB por ENCIMA DEL UMBRAL. Arco: cóclea → VIII → núcleo auditivo del tronco → núcleo del facial → VII → músculo del estribo.",
"La contracción del músculo del estribo vuelve rígida la cadena y se ve en el timpanograma. Explora la integridad de todo el arco.",
None,None,"«Entra por el VIII, sale por el VII».",[],[],[])
card(D,"B3","Reflejo estapedial AUSENTE: 4 grupos de causas. ¿Qué significa que reaparezca en una parálisis facial?",
"1) Tímpano patológico, desconexión de la cadena u OTOSCLEROSIS. 2) Lesión RETROCOCLEAR (neurinoma). 3) Lesiones del TRONCO (bulbo y protuberancia). 4) PARÁLISIS FACIAL por encima del nervio del estribo. Si reaparece → BUEN pronóstico de la parálisis.",
"Falla cualquier punto del arco = reflejo ausente.",
"Otosclerosis: timpanograma casi normal con reflejo AUSENTE (estribo fijado).",None,None,[],[],[])
card(D,"B3","Nistagmo vestibular: ¿qué indica la fase LENTA, qué indica la fase RÁPIDA y cuál le da el nombre?",
"Fase LENTA → los ojos van hacia el oído ENFERMO (componente patológico). Fase RÁPIDA → corrección hacia el lado SANO. El nistagmo se NOMBRA por la fase RÁPIDA (MIR 24, 61).",
"«Nistagmo derecho» = la fase rápida va a la derecha → la fase lenta va a la izquierda → oído enfermo = IZQUIERDO.",
"Nistagmo hacia un lado = lesión del lado CONTRARIO.",None,"«El cuerpo cae al enfermo; el nistagmo (fase rápida) mira al sano».",["OR_T1_fig11_RVE_nistagmo.png"],[],SR)
card(D,"B3","Reflejos vestibuloespinales (RVE): ¿hacia dónde lateralizan y qué pruebas exploran el equilibrio estático y el dinámico?",
"Lateralizan hacia el oído ENFERMO (el que funciona menos). Estático: ROMBERG (de pie, pies juntos, ojos cerrados) y BÁRÁNY (sentado, brazos al frente). Dinámico: UNTERBERGER o FUKUDA (marcha en el sitio) y BABINSKI-WEIL (marcha en estrella).",
"",None,"Romberg cae a la izquierda = vestíbulo izquierdo enfermo.",None,[],[],SR)
card(D,"B3","¿Qué significa que un cuadro vestibular sea «ARMÓNICO»? Pon un ejemplo con el laberinto derecho.",
"Los RVE y la fase LENTA del nistagmo van al MISMO lado, el de la lesión. Es típico del vértigo PERIFÉRICO.",
"Ejemplo: hipofunción del laberinto DERECHO → el cuerpo cae a la DERECHA y aparece un nistagmo IZQUIERDO (fase rápida a la izquierda, fase lenta a la derecha).",
"Armónico = periférico; disarmónico = central.",None,None,["OR_T1_fig11_RVE_nistagmo.png","OR_T1_recuerda_vestibular.png"],[],SR)
card(D,"B3","Vértigo CENTRAL vs PERIFÉRICO (1/2): sensación, inicio, exploración y síntomas acompañantes.",
"PERIFÉRICO: giro de objetos, agudo en crisis, exploración ARMÓNICA, síntomas de OÍDO (hipoacusia, acúfenos, taponamiento). CENTRAL: inestabilidad o desequilibrio, agudo o progresivo, DISARMÓNICA, síntomas NEUROLÓGICOS (diplopía, disartria, cefalea, ataxia).",
"🚩 Nistagmo sin vértigo ni síntomas vegetativos (disociación clínica-exploración) → central.",
"Hipoacusia y acúfenos acompañando al vértigo → periférico (MIR 22, 202).",None,None,["OR_T1_tabla2_central_periferico.png"],[],SR)
card(D,"B3","Vértigo CENTRAL vs PERIFÉRICO (2/2): características del NISTAGMO (dirección, fatiga, fijación de la mirada, gafas de Frenzel, ley de Alexander).",
"PERIFÉRICO: horizontal u horizontorrotatorio UNIDIRECCIONAL, se AGOTA, DISMINUYE al fijar la mirada (MIR), AUMENTA con Frenzel y al mirar hacia la fase rápida (ley de Alexander). CENTRAL: VERTICAL, cambiante o pendular, no se agota, NO cambia con la fijación ni con Frenzel.",
"Las gafas de Frenzel quitan la fijación visual: por eso el periférico aumenta con ellas.",
"Nistagmo VERTICAL o que CAMBIA de dirección = central.",None,"Periférico = «Horizontal, Hacia un lado, se Hunde al fijar la mirada».",["OR_T1_tabla2_central_periferico.png"],[],SR)

# ---- valores normales (al mazo de valores) ----
card(D3,"B3 valores","Valores normales · GRUPO 7 · REFLEJO ESTAPEDIAL y TIMPANOGRAMA: umbral del reflejo y posición normal del pico.",
"Reflejo: PRESENTE, se dispara con &gt; 70 dB por encima del umbral · timpanograma: PICO en 0.",
"Plano = líquido; pico a la izquierda = disfunción de la trompa; muy alto = cadena rota.",None,None,None,[],[],[])
card(D3,"B3 valores","Valores normales · GRUPO 8 · OTOEMISIONES y PEATC: resultado normal y qué onda se mira.",
"Otoemisiones POSITIVAS = cóclea normal · PEATC: se miden la latencia y el umbral de la ONDA V.",
"Otoemisiones negativas no confirman sordera: confirmar con PEATC.",None,None,None,[],[],[("PEATC","potenciales evocados auditivos del tronco cerebral")])

# ---- casos ----
card(D,"B3 caso MIR","Varón de 40 años con vértigo de horas, sin hipoacusia, acúfenos ni taponamiento, con nistagmo espontáneo. ¿Qué característica orienta a origen PERIFÉRICO?<br>A) Horizontal, unidireccional, que aumenta al mirar hacia el lado de la fase rápida<br>B) Vertical, unidireccional, que no se suprime con la fijación<br>C) Horizontorrotatorio que cambia de dirección al mirar hacia el lado de la fase lenta<br>D) Horizontorrotatorio que no se suprime con la fijación",
"A) Horizontal, unidireccional, que aumenta al mirar hacia la fase rápida.",
"El periférico es horizontal, va SIEMPRE en la misma dirección, disminuye al fijar la mirada y aumenta al mirar hacia la fase rápida (ley de Alexander). B: vertical = central. C: cambiar de dirección = central. D: no suprimirse con la fijación = central.",
"Cualquier opción con «vertical», «cambia de dirección» o «no se suprime con la fijación» = central.",None,None,[],[],[])
card(D,"B3 caso MIR","¿Cuál de estos hallazgos NO apoya un vértigo central por lesión del tronco?<br>A) Diplopía acompañante<br>B) Hipoacusia y acúfenos acompañantes<br>C) Sensación de inestabilidad más que de giro<br>D) Nistagmo vertical",
"B) Hipoacusia y acúfenos: son síntomas de OÍDO, típicos del vértigo periférico.",
"La diplopía (A), la inestabilidad (C) y el nistagmo vertical (D) orientan a central.",
"Síntomas de oído → periférico; síntomas neurológicos → central.",None,None,[],[],[])
card(D,"B3 caso MIR","Varón de 40 años con giro de objetos, náuseas y vómitos desde hace horas. Nistagmo horizontorrotatorio hacia la DERECHA que aumenta al mirar a la derecha; Romberg cae a la IZQUIERDA. ¿Interpretación?<br>A) Periférico con lesión del oído derecho<br>B) Periférico armónico con lesión del oído izquierdo<br>C) Central porque nistagmo y Romberg van a lados opuestos<br>D) No se puede saber sin RM",
"B) Periférico armónico, lesión del oído IZQUIERDO.",
"<ol><li>Nistagmo «derecho» = fase RÁPIDA a la derecha → fase LENTA a la izquierda → la lesión está en la <b>izquierda</b>.</li><li>El Romberg cae a la izquierda → los RVE van al enfermo → izquierdo.</li><li>Fase lenta y RVE al mismo lado = <b>armónico</b> = periférico.</li></ol>Error típico (A): leer el nombre del nistagmo como el lado enfermo. El nombre (fase rápida) señala el lado SANO. C: que el nistagmo y el Romberg «vayan a lados opuestos» es justamente lo normal en el periférico. D: no hace falta imagen. (Era una neuritis vestibular izquierda.)",
"Nistagmo hacia un lado + Romberg al otro = periférico armónico, lesión del lado del Romberg.",None,None,["OR_T1_fig11_RVE_nistagmo.png"],[],SR+[("RM","resonancia magnética")])
card(D,"B3 caso","Niño de 4 años con hipoacusia de semanas y líquido detrás del tímpano (otitis serosa). ¿Qué timpanograma esperas?<br>A) Pico en 0<br>B) Aplanado o plano<br>C) Aumentado<br>D) Pico en presiones positivas",
"B) Aplanado o plano.",
"El líquido inmoviliza el tímpano → la complianza es mínima → curva plana.",
"Otitis serosa = timpanograma plano.",None,None,[],[],[])
card(D,"B3 caso","Mujer con oído taponado desde un catarro, con el tímpano algo retraído y sin líquido. ¿Timpanograma más probable?<br>A) Aumentado<br>B) Plano<br>C) Desplazado hacia presiones negativas<br>D) Normal",
"C) Desplazado hacia presiones negativas: disfunción de la trompa.",
"La trompa no se abre, el aire del oído medio se reabsorbe y la presión baja → el pico se va a la izquierda.",
"Ototubaritis = pico en negativas.",None,None,[],[],[])
card(D,"B3 caso MIR imagen","Mujer de 62 años con otosclerosis (imagen MIR 2019). ¿Qué timpanograma tiene y por qué falta el reflejo estapedial?<br><img src=\"OR_T1_MIR2019_img31.png\"><br>A) Plano; hay líquido<br>B) Con pico cerca de 0; el estribo está fijado<br>C) Aumentado; la cadena está rota<br>D) Desplazado a negativas; disfunción de la trompa",
"B) Pico cerca de 0; el reflejo falta porque el estribo está FIJADO.",
"🔍 <b>Cómo leerlo:</b> en la timpanometría mira <b>dónde está el pico sobre el eje horizontal</b> (presión): aquí está centrado en 0 → no hay líquido ni disfunción de la trompa. En el reflejo estapedial, las líneas son planas → ausente. D sería un pico desplazado claramente a la izquierda (presiones negativas), y aquí no lo está.",
"Otosclerosis = timpanograma casi normal + reflejo ausente.",None,None,["OR_T1_MIR2019_img31_anotada.png"],[],[])
card(D,"B3 caso","Recién nacido con otoemisiones acústicas NEGATIVAS en el cribado. ¿Siguiente paso?<br>A) Diagnosticar sordera y poner audífono<br>B) Confirmar con PEATC<br>C) Repetir a los 5 años<br>D) Audiometría tonal ese día",
"B) Confirmar con PEATC.",
"Unas otoemisiones negativas no son diagnósticas. Los PEATC son objetivos y sirven en bebés. La audiometría tonal (D) necesita colaboración.",
None,None,None,[],[],[("PEATC","potenciales evocados auditivos del tronco cerebral")])

save('cards_b3.json'); print(len(cards))
