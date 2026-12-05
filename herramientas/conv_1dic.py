# -*- coding: utf-8 -*-
# Tarjetas del 1 dic (OR T1 B3-B6 + Cardio T13 B3) pasadas al formato nuevo. Mismo contenido, menos tarjetas.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.OR)
P = "MIR::Otorrinolaringologia::(Top 01) T1 Oído::"
B3 = P + "B3 Pruebas auditivas y vestibulares"
B4 = P + "B4 Calórica y patología del oído externo"
B5 = P + "B5 Oído medio I (otitis)"
B6 = P + "B6 Complicaciones y otosclerosis"
V = P + "B2b Valores normales (por grupos)"
VAVO = ("VA / VO", "vía aérea / vía ósea")
CAE = ("CAE", "conducto auditivo externo")
PEATC = ("PEATC", "potenciales evocados auditivos del tronco cerebral")
CCE = ("CCE", "células ciliadas externas (amplifican el sonido dentro de la cóclea)")
RVE = ("RVE", "reflejos vestibuloespinales: mantienen el cuerpo recto (Romberg, Bárány, Unterberger, Babinski-Weil)")
OMA = ("OMA / OMC", "otitis media aguda / crónica")
TCRM = ("TC / RM", "tomografía computarizada / resonancia magnética")

# ================= B3 =================
c2(B3, "OR_T1 B3", "Audiograma: O y < juntas que caen hacia los agudos (40 → 80 dB). ¿Qué oído y qué tipo de hipoacusia?",
   "Oído DERECHO; hipoacusia NEUROSENSORIAL (percepción).",
   ["O = VA derecha, < = VO derecha: las dos vías van JUNTAS y caídas → el daño está en la cóclea o el nervio.",
    "Afecta más a los agudos, lo típico de la percepción."],
   det="Dos líneas juntas y caídas = percepción.", siglas=[VAVO, ("dB", "decibelios")], fimg=["OR_T1_fig8_neurosensorial_OD.png"])
c2(B3, "OR_T1 B3", "Audiograma del oído izquierdo: > (VO) caída entre 30-70 dB y X (VA) todavía peor, entre 60-85 dB, con gap. ¿Qué tipo de hipoacusia?",
   "Hipoacusia MIXTA del oído izquierdo.",
   ["La VO también está caída (la cóclea está afectada) y además hay gap entre VA y VO (componente de transmisión): caídas + separadas = mixta."],
   det="Juntas y caídas = percepción · VO normal con gap = transmisión · VO caída CON gap = mixta.", siglas=[VAVO], fimg=["OR_T1_fig9_mixta_OI.png"])
c2(B3, "OR_T1 B3", "Logoaudiometría (audiometría verbal): ¿cómo es la curva en la hipoacusia de transmisión, en la percepción coclear y en la retrococlear?",
   "Transmisión: forma normal, llega al 100 %, desplazada a la derecha. Coclear: no llega al 100 % y cae en campana (ROLL-OVER). Retrococlear: meseta, verbal mucho peor que la tonal.",
   ["Ejes: % de palabras entendidas (vertical) frente a intensidad en dB (horizontal).",
    "Transmisión: entiende todo, solo necesita más volumen. Coclear: al subir el volumen se distorsiona y entiende menos.",
    "Retrococlear (neurinoma): oye los pitidos pero no entiende las palabras → discrepancia tonal-verbal."],
   pista="Verbal mucho peor que la tonal → pensar en NEURINOMA (retrococlear).", mnemo="«Roll-over = Rueda la campana = cóclea».",
   siglas=[("Coclear / retrococlear", "lesión en la cóclea / detrás de la cóclea (nervio VIII o tronco)")])
c2(B3, "OR_T1 B3", "Audiometría supraliminar: RECLUTAMIENTO vs ADAPTACIÓN PATOLÓGICA (fatiga auditiva). ¿Qué es cada uno, en qué lesión aparece y con qué pruebas se estudia?",
   "RECLUTAMIENTO = lesión COCLEAR (daño de las CCE): pruebas de Fowler y SISI. ADAPTACIÓN PATOLÓGICA = lesión RETROCOCLEAR (nervio): tone decay y Bekesy.",
   ["Reclutamiento: pequeñas subidas de volumen se sienten ENORMES (el umbral de molestia llega antes) (MIR 14, 214); falta en las retrococleares.",
    "Adaptación patológica: ante un sonido mantenido deja de oírlo y necesita más volumen."],
   mnemo="«Reclutamiento = Receptor (cóclea)»; «Fatiga = Fibra nerviosa».", siglas=[CCE])
c2(B3, "OR_T1 B3", "Otoemisiones acústicas y PEATC: ¿qué mide cada una, para qué se usan y qué se hace si las otoemisiones salen negativas?",
   "Otoemisiones = vibraciones de las CCE: CRIBADO del recién nacido; negativas NO confirman sordera → PEATC. PEATC = audiometría OBJETIVA y la prueba MÁS IMPORTANTE para distinguir coclear de retrococlear.",
   ["Otoemisiones: se recogen con una sonda en el CAE; positivas = la cóclea funciona.",
    "PEATC: electrodos registran la respuesta de la vía auditiva (latencia y umbral de la ONDA V); útiles en niños, no colaboradores y simuladores.",
    "Onda V con latencia alargada → problema en el nervio o el tronco (p. ej., neurinoma)."],
   pista="Otoemisiones negativas en el RN → PEATC. Coclear vs retrococlear o simulador → PEATC.", siglas=[CCE, PEATC, CAE, ("RN", "recién nacido")])
c2(B3, "OR_T1 B3", "Impedanciometría (timpanometría): ¿qué mide, qué se mira en la curva y cómo son los timpanogramas A y B?",
   "Mide la COMPLIANZA (lo fácil que se mueve tímpano-huesecillos al cambiar la presión); se mira el trazado y DÓNDE está el pico. A = NORMAL (pico en 0). B = DISMINUIDO o PLANO (tímpano rígido).",
   ["La impedancia es la resistencia al paso del sonido; el aparato mide su inversa (complianza) e informa indirectamente de la trompa.",
    "Causas de B: OTITIS SEROSA (puede ser plano), adherencias, timpanoesclerosis, otosclerosis."],
   img=["OR_T1_fig10_timpanogramas.png"], pista="Otitis serosa → timpanograma plano.", mnemo="«Rígido (líquido o hueso) → curva baja».")
c2(B3, "OR_T1 B3", "Timpanogramas C y D: ¿cómo son y qué causas tiene cada uno?",
   "C = pico DESPLAZADO A PRESIONES NEGATIVAS (a la izquierda): DISFUNCIÓN DE LA TROMPA (ototubaritis). D = AUMENTADO: LUXACIÓN o DESCONEXIÓN de la cadena.",
   ["En la disfunción tubárica el aire del oído medio se reabsorbe y la presión baja (negativa)."],
   img=["OR_T1_fig10_timpanogramas.png"], pista="Oído taponado tras un catarro, sin líquido → pico en negativas.",
   mnemo="«Trompa cerrada → pico a la izquierda; cadena rota (suelta) → curva alta».")
c2(B3, "OR_T1 B3", "Reflejo estapedial: estímulo, arco reflejo y 4 grupos de causas de reflejo AUSENTE. ¿Qué significa que reaparezca en una parálisis facial?",
   "Sonido > 70 dB por encima del umbral; arco: cóclea → VIII → núcleo auditivo → núcleo del facial → VII → músculo del estribo. Si reaparece en una parálisis facial → BUEN pronóstico.",
   ["Ausente si falla cualquier punto: 1) tímpano patológico, desconexión de la cadena u OTOSCLEROSIS; 2) lesión RETROCOCLEAR (neurinoma); 3) lesiones del TRONCO; 4) PARÁLISIS FACIAL por encima del nervio del estribo.",
    "La contracción del músculo del estribo vuelve rígida la cadena y se ve en el timpanograma."],
   pista="Otosclerosis: timpanograma casi normal con reflejo AUSENTE (estribo fijado).", mnemo="«Entra por el VIII, sale por el VII».")
c2(B3, "OR_T1 B3", "Nistagmo vestibular: ¿qué indica la fase LENTA, qué la RÁPIDA y cuál le da el nombre?",
   "Fase LENTA → hacia el oído ENFERMO. Fase RÁPIDA → corrección hacia el SANO. Se NOMBRA por la fase RÁPIDA (MIR 24, 61).",
   ["«Nistagmo derecho» = rápida a la derecha → lenta a la izquierda → oído enfermo IZQUIERDO."],
   img=["OR_T1_fig11_RVE_nistagmo.png"], pista="Nistagmo hacia un lado = lesión del lado CONTRARIO.",
   mnemo="«El cuerpo cae al enfermo; el nistagmo (fase rápida) mira al sano».")
c2(B3, "OR_T1 B3", "Reflejos vestibuloespinales (RVE): ¿hacia dónde lateralizan, qué pruebas los exploran y qué es un cuadro «ARMÓNICO» (ejemplo con el laberinto derecho)?",
   "Lateralizan hacia el oído ENFERMO. ARMÓNICO = RVE y fase LENTA del nistagmo al MISMO lado (el de la lesión) → vértigo PERIFÉRICO.",
   ["Estático: ROMBERG (de pie, pies juntos, ojos cerrados) y BÁRÁNY (sentado, brazos al frente). Dinámico: UNTERBERGER/FUKUDA (marcha en el sitio) y BABINSKI-WEIL (marcha en estrella).",
    "Ejemplo: hipofunción del laberinto DERECHO → cae a la DERECHA + nistagmo IZQUIERDO (rápida a la izquierda, lenta a la derecha)."],
   img=["OR_T1_fig11_RVE_nistagmo.png", "OR_T1_recuerda_vestibular.png"],
   pista="Armónico = periférico; disarmónico = central. Romberg cae a la izquierda = vestíbulo izquierdo enfermo.", siglas=[RVE])
c2(B3, "OR_T1 B3", "Vértigo CENTRAL vs PERIFÉRICO (1/2): sensación, inicio, exploración y síntomas acompañantes.",
   "PERIFÉRICO: giro de objetos, agudo en crisis, ARMÓNICO, síntomas de OÍDO. CENTRAL: inestabilidad, agudo o progresivo, DISARMÓNICO, síntomas NEUROLÓGICOS.",
   ["Síntomas de oído: hipoacusia, acúfenos, taponamiento. Neurológicos: diplopía, disartria, cefalea, ataxia.",
    "🚩 Nistagmo sin vértigo ni síntomas vegetativos (disociación clínica-exploración) → central."],
   img=["OR_T1_tabla2_central_periferico.png"], pista="Hipoacusia y acúfenos acompañando al vértigo → periférico (MIR 22, 202).")
c2(B3, "OR_T1 B3", "Vértigo CENTRAL vs PERIFÉRICO (2/2): características del NISTAGMO (dirección, fatiga, fijación, gafas de Frenzel, ley de Alexander).",
   "PERIFÉRICO: horizontal u horizontorrotatorio UNIDIRECCIONAL, se AGOTA, DISMINUYE al fijar la mirada, AUMENTA con Frenzel y al mirar hacia la fase rápida (Alexander). CENTRAL: VERTICAL, cambiante o pendular, no se agota, NO cambia con fijación ni Frenzel.",
   ["Las gafas de Frenzel quitan la fijación visual: por eso el periférico aumenta con ellas."],
   img=["OR_T1_tabla2_central_periferico.png"], pista="Nistagmo VERTICAL o que CAMBIA de dirección = central.",
   mnemo="Periférico = «Horizontal, Hacia un lado, se Hunde al fijar la mirada».")
c2(V, "OR_T1 B3 valores", "Valores normales · GRUPO 7 · REFLEJO ESTAPEDIAL, TIMPANOGRAMA, OTOEMISIONES y PEATC.",
   "Reflejo PRESENTE (se dispara con > 70 dB sobre el umbral) · timpanograma con PICO en 0 · otoemisiones POSITIVAS · PEATC: latencia y umbral de la ONDA V.",
   ["Plano = líquido; pico a la izquierda = trompa; muy alto = cadena rota.", "Otoemisiones negativas no confirman sordera: confirmar con PEATC."], siglas=[PEATC])
case(B3, "OR_T1 B3 caso MIR", "Caso MIR · Varón de 40 años con vértigo de horas, sin hipoacusia, acúfenos ni taponamiento, con nistagmo espontáneo. ¿Qué característica orienta a origen PERIFÉRICO?",
     ["A) Horizontal, unidireccional, que aumenta al mirar hacia el lado de la fase rápida", "B) Vertical, unidireccional, que no se suprime con la fijación",
      "C) Horizontorrotatorio que cambia de dirección al mirar hacia el lado de la fase lenta", "D) Horizontorrotatorio que no se suprime con la fijación"],
     "A) Horizontal, unidireccional, que aumenta al mirar hacia la fase rápida (ley de Alexander).",
     ["B: vertical = central. C: cambiar de dirección = central. D: no suprimirse con la fijación = central."],
     pista="Cualquier opción con «vertical», «cambia de dirección» o «no se suprime con la fijación» = central.")
case(B3, "OR_T1 B3 caso MIR", "Caso MIR · ¿Cuál de estos hallazgos NO apoya un vértigo central por lesión del tronco?",
     ["A) Diplopía acompañante", "B) Hipoacusia y acúfenos acompañantes", "C) Sensación de inestabilidad más que de giro", "D) Nistagmo vertical"],
     "B) Hipoacusia y acúfenos: son síntomas de OÍDO (periférico).", ["Diplopía (A), inestabilidad (C) y nistagmo vertical (D) orientan a central."])
case(B3, "OR_T1 B3 caso MIR", "Caso MIR · Varón de 40 años con giro de objetos, náuseas y vómitos desde hace horas. Nistagmo horizontorrotatorio hacia la DERECHA que aumenta al mirar a la derecha; Romberg cae a la IZQUIERDA. ¿Interpretación?",
     ["A) Periférico con lesión del oído derecho", "B) Periférico armónico con lesión del oído izquierdo", "C) Central porque nistagmo y Romberg van a lados opuestos", "D) No se puede saber sin RM"],
     "B) Periférico armónico, lesión del oído IZQUIERDO (era una neuritis vestibular izquierda).",
     ["Paso a paso: nistagmo «derecho» = fase RÁPIDA a la derecha → fase LENTA a la izquierda → lesión izquierda. Romberg a la izquierda → RVE al enfermo → izquierdo. Lenta y RVE al mismo lado = armónico = periférico.",
      "Error típico (A): leer el nombre del nistagmo como el lado enfermo; el nombre señala el SANO. C: nistagmo y Romberg «opuestos» es lo normal del periférico. D: no hace falta imagen."],
     img=["OR_T1_fig11_RVE_nistagmo.png"], pista="Nistagmo hacia un lado + Romberg al otro = periférico armónico, lesión del lado del Romberg.", siglas=[RVE, ("RM", "resonancia magnética")])
case(B3, "OR_T1 B3 caso MIR imagen", "Caso MIR 2019 · Mujer de 62 años con otosclerosis. ¿Qué timpanograma tiene y por qué falta el reflejo estapedial?",
     ["A) Plano; hay líquido", "B) Con pico cerca de 0; el estribo está fijado", "C) Aumentado; la cadena está rota", "D) Desplazado a negativas; disfunción de la trompa"],
     "B) Pico cerca de 0; el reflejo falta porque el estribo está FIJADO.",
     ["🔍 Cómo leerlo: mira dónde está el pico en el eje de presión: centrado en 0 → no hay líquido ni disfunción de la trompa. En el reflejo estapedial las líneas son planas → ausente.",
      "D sería un pico claramente desplazado a la izquierda."],
     fimg=["OR_T1_MIR2019_img31.png"], img=["OR_T1_MIR2019_img31_anotada.png"], pista="Otosclerosis = timpanograma casi normal + reflejo ausente.")

# ================= B4 =================
c2(B4, "OR_T1 B4", "Pruebas vestibulares: prueba calórica (temperaturas, conducto que estimula, dirección del nistagmo con agua FRÍA en el oído derecho) y vHIT (qué explora y cómo).",
   "Calórica: 30 °C y 44 °C, conducto semicircular HORIZONTAL; agua fría en OD → nistagmo IZQUIERDO. vHIT: reflejo vestíbulo-ocular de los 6 conductos, con gafas con cámara.",
   ["Calórica: el gradiente térmico mueve la endolinfa; se comparan las 4 respuestas (frío y calor en cada oído) para ver si hay hipofunción.",
    "vHIT: registra si el ojo se mueve en sentido contrario al giro brusco de la cabeza para no perder el punto que mira; cuanto más se parece al movimiento de la cabeza, mejor funciona."],
   mnemo="«El FRÍO HUYE (lado contrario); el caliente va al mismo lado».", siglas=[("OD", "oído derecho"), ("vHIT", "video head impulse test")])
c2(B4, "OR_T1 B4", "Traumatismos del pabellón: otohematoma, heridas, avulsión total y perniosis. ¿Qué hacer en cada uno?",
   "Otohematoma (hematoma SUBPERICONDRAL): EVACUAR + antibiótico + compresión. Heridas: CUBRIR SIEMPRE el cartílago. Avulsión: microcirugía en < 3 h + heparina + antibiótico. Perniosis: calentar progresivamente + antibiótico, SIN manipular.",
   ["Otohematoma repetido → «OREJA EN COLIFLOR»; se evacúa para que no se infecte ni se deforme el cartílago.",
    "Heridas: cubrir el cartílago por riesgo de pericondritis.",
    "Perniosis: nódulos pruriginosos por frío (puede llegar a congelación); contraindicado desbridar o extirpar, solo mantener limpio."],
   img=["OR_T1_fig12_desgarro_pabellon.jpg"], pista="Boxeador con oreja deformada = otohematomas repetidos.")
c2(B4, "OR_T1 B4", "Otitis externa eccematosa y miringitis bullosa: causa, pista clínica y tratamiento.",
   "Eccematosa: prurito y costras → corticoide tópico. Miringitis bullosa: Mycoplasma pneumoniae (hemorrágica: virus de la gripe) → gotas antibióticas + analgesia.",
   ["Miringitis bullosa: otalgia intensa + ampollas hemorrágicas en el tímpano y el CAE."],
   pista="Ampollas hemorrágicas en el tímpano = miringitis bullosa (Mycoplasma).", siglas=[CAE])
c2(B4, "OR_T1 B4", "Infecciones del pabellón: erisipela vs pericondritis (germen, causa, clínica y tratamiento).",
   "Erisipela: ESTREPTOCOCO (por herida en la piel) → PENICILINA. Pericondritis: PSEUDOMONAS tras heridas o PIERCING → ceftazidima o ciprofloxacino oral + compresión; DRENAR si hay absceso.",
   ["Erisipela: lesión roja, caliente, de bordes elevados + fiebre, adenopatías y mal estado general."],
   mnemo="«Pseudomonas = agua y diabéticos»: nadador, maligna y piercing.")
c2(B4, "OR_T1 B4", "Síndrome de Ramsay Hunt (herpes zóster ótico): agente, clínica y tratamiento.",
   "Virus varicela-zóster: otalgia intensa + VESÍCULAS en el pabellón y el CAE + adenopatía pretragal + PARÁLISIS FACIAL (peor pronóstico que la de Bell). Tratamiento: ANTIVÍRICO + CORTICOIDES SISTÉMICOS + antisépticos.",
   ["La otalgia va precedida de escozor; puede afectar al VIII: hipoacusia neurosensorial y vértigo.",
    "Antivíricos: aciclovir, famciclovir o valaciclovir. Las vesículas salen en el área de Ramsay Hunt (concha y CAE), inervada por el VII."],
   pista="Vesículas en el oído + parálisis facial = Ramsay Hunt → antivírico + corticoide.",
   recuerda="Parálisis de Bell = parálisis facial periférica idiopática, SIN vesículas.", siglas=[CAE])
c2(B4, "OR_T1 B4", "Otomicosis: gérmenes (cómo distinguirlos), clínica, factores de riesgo y tratamiento.",
   "Candida (otorrea BLANCA) y Aspergillus niger (NEGRA); prurito intenso + otorrea ALGODONOSA. Tratamiento: LIMPIEZA + ANTIFÚNGICOS TÓPICOS.",
   ["Además otalgia. Riesgo: agua, antibióticos prolongados, manipulación, otitis externa previa.",
    "Tópicos: imidazoles, alcohol boricado, povidona yodada; vía oral si es resistente."],
   img=["OR_T1_fig13_otomicosis.jpg"], pista="Picor intenso + «algodón» tras gotas antibióticas = otomicosis.", mnemo="«Negro = Niger».")
c2(B4, "OR_T1 B4", "Otitis externa CIRCUNSCRITA (forúnculo) vs DIFUSA (del nadador): germen, localización, clínica y tratamiento.",
   "Circunscrita: S. AUREUS en el TERCIO EXTERNO del CAE → CLOXACILINA ORAL + pomada (drenar si fluctúa). Difusa: 1.º PSEUDOMONAS, 2.º S. aureus → aspirado + CIPROFLOXACINO TÓPICO (de elección, MIR 15, 141) ± corticoide.",
   ["Ambas con TRAGO +. Difusa: otalgia, otorrea e hipoacusia si el CAE se cierra (MIR 20, 74); vía oral si es resistente.",
    "Factores de la difusa: piscinas, erosiones, manipulación (alteran el pH de la piel)."],
   img=["OR_T1_fig14_otitis_externa_difusa.jpg"], pista="Joven sano + otalgia con trago + + otorrea = otitis externa difusa.", siglas=[CAE])
c2(B4, "OR_T1 B4", "Otitis externa MALIGNA (1/2): paciente típico, germen, clínica y signo PATOGNOMÓNICO.",
   "DIABÉTICO anciano mal controlado o inmunodeprimido; PSEUDOMONAS AERUGINOSA; otitis externa que NO MEJORA con el tratamiento (MIR 17, 105); patognomónico: TEJIDO DE GRANULACIÓN EN EL CAE.",
   ["Mortalidad del 50 %."],
   trampa="«el germen más frecuente es Haemophilus» → FALSO (es Pseudomonas).",
   det="Diabético mayor + otitis que no cura + granulación en el CAE = otitis externa maligna.", siglas=[CAE])
c2(B4, "OR_T1 B4", "Otitis externa MALIGNA (2/2): extensión (pares en orden), pruebas (TC, Tc-99, Ga-67) y tratamiento.",
   "Osteomielitis de la base del cráneo: PRIMERO el VII, luego IX-XII → meningitis y abscesos. Tc-99 = diagnóstico PRECOZ; Ga-67 = CURACIÓN. HOSPITAL: control de la diabetes + CIPROFLOXACINO a dosis altas 6-8 SEMANAS (iv al inicio) ± desbridamiento.",
   ["Diagnóstico: clínica + otoscopia + TC + gammagrafías."],
   pista="Parálisis facial en una otitis externa = extensión de la infección (maligna).", mnemo="«Tecnecio = Temprano; Galio = Ganó (curación)».",
   siglas=[("TC", "tomografía computarizada"), ("Tc-99 / Ga-67", "tecnecio / galio radiactivos (gammagrafía)")])
c2(B4, "OR_T1 B4", "Tapón de cerumen y cuerpo extraño en el CAE: dónde se produce el cerumen, 3 formas de extracción con sus contraindicaciones y qué hacer PRIMERO si el cuerpo extraño es un insecto.",
   "Cerumen solo en el TERCIO EXTERNO. 1) IRRIGACIÓN: solo con TÍMPANO ÍNTEGRO (en mayores y diabéticos, agua ESTÉRIL). 2) ASPIRACIÓN bajo microscopio. 3) CERUMINOLÍTICOS: NO si hay dermatitis, otitis externa o PERFORACIÓN. Insecto: PRIMERO alcohol o anestésico, DESPUÉS extraer.",
   ["Cuerpo extraño inanimado: se saca igual que el tapón.", "Los bastoncillos empujan el cerumen y pueden lesionar el tímpano."],
   img=["OR_T1_fig15_bastoncillos.jpg", "OR_T1_fig16_piedra_CAE.jpg"], pista="Diabético + irrigación → agua estéril (riesgo de otitis externa maligna).", siglas=[CAE])
c2(B4, "OR_T1 B4", "Malformaciones del oído externo: con qué se asocian, cuáles son menores y cuáles graves, y cuándo afectan a la audición.",
   "Externo y medio van JUNTOS (el interno aparte). Menores: orejas en asa, fístulas o quistes preauriculares. Graves: MICROTIA y ANOTIA. Solo afectan a la audición si hay AGENESIA DEL CAE.",
   ["Fístulas preauriculares: en la raíz del hélix (mamelones de His)."], img=["OR_T1_fig17_malformacion_atresia.jpg"], siglas=[CAE])
c2(B4, "OR_T1 B4", "Fístula auriculocervical: origen embriológico, trayecto, relación con el hioides, clínica y tratamiento.",
   "1.er ARCO + 1.ª HENDIDURA branquial; del CAE o pabellón al cuello ENTRE LA PARÓTIDA Y EL FACIAL, SIEMPRE POR ENCIMA DEL HIOIDES. Antibiótico en la fase aguda y después EXÉRESIS.",
   ["Da síntomas al infectarse: tumefacción bajo el ángulo mandibular + otorrea."], siglas=[CAE])
c2(B4, "OR_T1 B4", "Osteoma vs exostosis del CAE.",
   "OSTEOMA: tumor benigno MÁS FRECUENTE del CAE, ÚNICO → TC y fresado. EXOSTOSIS: NO tumor; MÚLTIPLES y BILATERALES en deportistas ACUÁTICOS → quitar si dan hipoacusia o retienen agua.",
   ["Osteoma: óseo, cubierto de piel normal. Exostosis: por periostitis (natación, surf)."],
   img=["OR_T1_fig18_exostosis.jpg"], pista="Surfista con varias masas óseas bilaterales en el CAE = exostosis.",
   mnemo="«Osteoma = One (uno)»; «eXostosis = eXtra (varias) + agua».", siglas=[CAE])
c2(B4, "OR_T1 B4", "Tumores malignos del oído externo: dónde son más frecuentes, el más frecuente del pabellón y del CAE, y tratamiento.",
   "Más en el PABELLÓN. Pabellón → BASOCELULAR; CAE → ESPINOCELULAR; también melanoma. Exéresis precoz con márgenes.",
   img=["OR_T1_fig19_carcinoma_antehelix.jpg"], mnemo="«Basocelular en el Borde (pabellón); eSpinocelular en el conduCto».", siglas=[CAE])
case(B4, "OR_T1 B4 caso MIR", "Caso MIR · Varón de 27 años, sano, con otalgia derecha intensa de horas que empeora al presionar el trago, otorrea purulenta, taponamiento, prurito e hipoacusia leve; CAE muy inflamado. ¿Diagnóstico?",
     ["A) Otitis media seromucosa", "B) Otitis externa difusa", "C) Otitis externa maligna", "D) OMA perforada"],
     "B) Otitis externa difusa.",
     ["Trago + y otorrea con CAE inflamado = otitis EXTERNA. No es maligna: joven, sano, no diabético, sin granulación.", "La serosa no duele; la OMA perforada no da trago +."],
     pista="Trago positivo = oído externo.", siglas=[CAE, ("OMA", "otitis media aguda")])
case(B4, "OR_T1 B4 caso MIR", "Caso MIR · Diabético de 75 años mal controlado, con otalgia y otorrea que no mejoran con ciprofloxacino tópico; ahora parálisis facial ipsilateral, granulación en el CAE y osteomielitis del peñasco en la TC. Señala la FALSA:",
     ["A) Más frecuente en diabéticos ancianos e inmunodeprimidos", "B) El germen más implicado es Haemophilus influenzae", "C) El tratamiento es antibiótico intravenoso 6-8 semanas", "D) La afectación del facial indica extensión de la infección"],
     "B) FALSA: el germen es Pseudomonas aeruginosa.",
     ["A, C y D son ciertas. En «señala la FALSA» busca el dato erróneo: las 6-8 semanas (C) son correctas."], pista="Otitis externa maligna = Pseudomonas.", siglas=[CAE])

# ================= B5 =================
c2(B5, "OR_T1 B5", "Hipoacusia de transmisión por patología del oído medio: ¿qué acumetría y audiometría da?",
   "Rinne − en el oído enfermo, Weber al ENFERMO, Schwabach alargado; audiometría con VA peor que VO (gap).",
   ["Tratamiento: el de la causa o un audífono."], siglas=[VAVO])
c2(B5, "OR_T1 B5", "Ototubaritis: causa, 3 síntomas, otoscopia y tratamiento.",
   "Obstrucción transitoria de la trompa tras un catarro → hipoacusia de transmisión + TAPONAMIENTO + AUTOFONÍA; tímpano RETRAÍDO. Valsalva + antiinflamatorios + descongestionantes nasales.",
   ["La presión del oído medio se vuelve negativa. Autofonía = oír la propia voz retumbando dentro del oído."],
   det="Taponamiento y autofonía tras un catarro = ototubaritis.")
c2(B5, "OR_T1 B5", "Otitis serosa (secretora): causa principal y qué obstrucción mecánica buscas en el niño, en el adolescente y en el adulto.",
   "Causa principal (OMS): trompa ANORMALMENTE PERMEABLE (niños, fisura palatina). Obstrucción: niño → VEGETACIONES; adolescente → ANGIOFIBROMA de cavum; adulto → CARCINOMA de cavum (sobre todo si es UNILATERAL).",
   ["Por la trompa permeable suben gérmenes → inflamación y obstrucción. Cavum = rinofaringe, donde desemboca la trompa."],
   pista="Adulto con otitis serosa unilateral sin catarro → explorar la nasofaringe (MIR 22, 67).")
c2(B5, "OR_T1 B5", "Otitis serosa: edad, clínica, estacionalidad, otoscopia (aguda y crónica) e impedanciometría.",
   "Causa más frecuente de sordera infantil (2-6 años); SIN otalgia ni otorrea; peor en INVIERNO (MIR). Aguda: NIVELES HIDROAÉREOS (MIR 12, 166); crónica: «BLUE DRUM». Impedanciometría PLANA.",
   ["A menudo asintomática; hipoacusia fluctuante y autofonía. Tímpano retraído (congestivo en la aguda).",
    "Más en el síndrome de Down y las malformaciones del paladar; la parálisis facial es muy rara."],
   img=["OR_T1_fig20_blue_drum.jpg"], det="Niño con hipoacusia sin dolor + tímpano azul o con burbujas = otitis serosa. 🧠 «Serosa = Silenciosa».")
c2(B5, "OR_T1 B5", "Otitis serosa: evolución natural, tratamiento y secuelas.",
   "El 75 % se CURA SOLA (MIR 26, 103). Si se repite o persiste con vegetaciones grandes → ADENOIDECTOMÍA + DRENAJES TRANSTIMPÁNICOS. Antihistamínicos y AINE NO sirven.",
   ["Drenajes en los cuadrantes inferiores. Secuelas: retraso del lenguaje, timpanoesclerosis, otitis adhesiva.",
    "El manual cita corticoides, descongestionantes y antibióticos, pero el Libro Gordo insiste en la curación espontánea en 2-3 meses."],
   img=["OR_T1_fig21_drenaje.jpg"], pista="Pregunta «CIERTA» sobre la serosa → se cura sola en la mayoría.", siglas=[("AINE", "antiinflamatorios no esteroideos")])
c2(B5, "OR_T1 B5", "OMA: gérmenes en el niño y en el adulto. ¿Qué es la OMA necrosante?",
   "Niño: S. PNEUMONIAE (1.º, MIR) > H. influenzae > M. catarrhalis. Adulto: S. pneumoniae y H. influenzae. Necrosante: muy agresiva, tras sarampión, escarlatina, varicela o gripe.",
   ["Necrosante: perforación amplia, destruye la cadena, laberintitis.", "La OMA es la infección localizada más frecuente de la infancia (6 meses-3 años)."], siglas=[OMA])
c2(B5, "OR_T1 B5", "OMA: las 2 fases (clínica y otoscopia). ¿Por qué mejora el dolor al supurar y dónde suele perforarse?",
   "PRECOZ: otalgia PULSÁTIL + fiebre; tímpano ABOMBADO y ROJO. SUPURATIVA: se PERFORA → otorrea y el dolor MEJORA (sale la presión del pus); perforación en la pars tensa, cuadrante POSTEROINFERIOR.",
   ["Precoz: también malestar e hipoacusia de transmisión."],
   det="Niño con fiebre + otalgia intensa + tímpano abombado = OMA. 🧠 «Aguda = dolor que se alivia al salir la otorrea».", siglas=[OMA])
c2(B5, "OR_T1 B5", "OMA: antibiótico de elección, cuándo amoxicilina-clavulánico, alternativa en alérgicos y qué hacer si se repite.",
   "AMOXICILINA oral. Amoxicilina-clavulánico si es GRAVE o hubo antibiótico en el ÚLTIMO MES. Alérgicos: MACRÓLIDO. Recurrente: DRENAJES TRANSTIMPÁNICOS ± adenoidectomía (sin profilaxis antibiótica).",
   ["Macrólidos: claritromicina, azitromicina. En la fase supurativa se pueden añadir gotas."], img=["OR_T1_fig21_drenaje.jpg"], siglas=[OMA])
c2(B5, "OR_T1 B5", "OMC: qué tienen en común sus dos formas. OMC SIMPLE: origen, cuándo da otorrea, otoscopia, osículo más afectado, TC y tratamiento.",
   "Común: otorrea de repetición + hipoacusia de transmisión + SIN otalgia (MIR). Simple: otorrea al ENTRAR AGUA (MIR 25, 55); perforación CENTRAL; TC SIN osteólisis; antibiótico en la otorrea + TIMPANOPLASTIA tras 3-6 meses seca.",
   ["Formas: OMC simple (benigna o supurativa) y colesteatomatosa. Origen de la simple: perforaciones + trompa que funciona mal; también otorrea con catarros.",
    "Perforación central = annulus intacto. Lo más dañado: apófisis larga del YUNQUE. Temporal poco neumatizado."],
   img=["OR_T1_fig22_perforacion_central.jpg"], pista="Perforación central + otorrea al mojarse = OMC simple → ciprofloxacino en gotas.",
   mnemo="«Central = Calma (simple); Marginal = Maligno (colesteatoma)».", siglas=[OMA])
c2(B5, "OR_T1 B5", "Colesteatoma (OMCC): qué es y sus 3 tipos (¿cuál tiene el tímpano íntegro?).",
   "EPITELIO QUERATINIZADO (piel) DENTRO DEL OÍDO MEDIO que DESTRUYE HUESO (MIR). Tipos: CONGÉNITO (niños, TÍMPANO ÍNTEGRO, MIR); ADQUIRIDO PRIMARIO (el más frecuente, bolsa de retracción en la pars fláccida); ADQUIRIDO SECUNDARIO (piel del CAE por una perforación).",
   ["Descama y migra: comportamiento pseudotumoral. El primario se forma por presión negativa."],
   pista="Niño con masa blanca tras un tímpano íntegro = colesteatoma congénito.", siglas=[("OMCC", "otitis media crónica colesteatomatosa"), CAE])
c2(B5, "OR_T1 B5", "Colesteatoma: clínica, otoscopia y otros hallazgos de la exploración.",
   "Otorrea FÉTIDA crónica SIN dolor + hipoacusia de transmisión + VÉRTIGO si erosiona un conducto semicircular. Otoscopia: perforación MARGINAL (pars fláccida) + ESCAMAS BLANQUECINAS. Signo de la fístula +.",
   ["La hipoacusia puede volverse mixta; el conducto más erosionado es el horizontal.",
    "Un PÓLIPO del ático obliga a descartar colesteatoma. La perforación marginal afecta al annulus."],
   img=["OR_T1_fig23_colesteatoma.jpg"], det="Otorrea fétida + perforación en el ático + escamas blancas = colesteatoma.")
c2(B5, "OR_T1 B5", "Colesteatoma: pruebas de imagen (TC y RM: ¿qué secuencia?) y tratamiento.",
   "TC: partes blandas + EROSIÓN ÓSEA. RM con DIFUSIÓN (MIR 17, 114): restricción = colesteatoma. Tratamiento: SIEMPRE CIRUGÍA (MIR): timpanoplastia + MASTOIDECTOMÍA ± reconstrucción de la cadena.",
   ["La RM con difusión sirve para el diagnóstico diferencial y el seguimiento postquirúrgico."],
   img=["OR_T1_fig24_RM_difusion_colesteatoma.jpg"], pista="Duda entre colesteatoma y otra cosa → RM con DIFUSIÓN (no timpanotomía exploradora).", siglas=[TCRM])
c2(V, "OR_T1 B5 valores", "Números clave · GRUPO 9 · OTITIS: edades de la serosa y la OMA, % de curación de la serosa y cuándo se hace la timpanoplastia en la OMC simple.",
   "Serosa: 2-6 años, el 75 % se cura sola. OMA: 6 meses-3 años. OMC simple: timpanoplastia tras 3-6 meses sin otorrea.",
   ["Serosa: 10 % de los preescolares. OMA: 2/3 de los menores de 3 años."], siglas=[OMA])
case(B5, "OR_T1 B5 caso MIR", "Caso MIR · Sobre la otitis media secretora, ¿qué es CIERTO?",
     ["A) Más frecuente en verano", "B) Tratamiento de elección quirúrgico", "C) En la mayoría se cura sola", "D) Los antihistamínicos son útiles"],
     "C) En la mayoría se cura sola.", ["A: es más frecuente en INVIERNO. B: la cirugía se reserva para los persistentes. D: los antihistamínicos no sirven."])
case(B5, "OR_T1 B5 caso MIR", "Caso MIR · Varón de 40 años con hipoacusia izquierda, burbujas y líquido ambarino tras el tímpano, Rinne − OI y Weber al OI, sin catarro ni rinorrea. ¿Diagnóstico y actitud?",
     ["A) OMA; antibiótico", "B) Colesteatoma; cirugía", "C) Otitis serosa; explorar la nasofaringe", "D) Neurosensorial; audiometría"],
     "C) Otitis serosa: explorar la nasofaringe.", ["Adulto + serosa unilateral sin causa catarral → descartar un carcinoma de cavum que obstruya la trompa."],
     pista="Serosa unilateral en adulto = mirar el cavum.", siglas=[("OI", "oído izquierdo")])
case(B5, "OR_T1 B5 caso MIR", "Caso MIR · Varón de 26 años con otorrea derecha de una semana tras revolcarle una ola; drenajes en la infancia; sin dolor ni vértigo; perforación CENTRAL de bordes lisos con otorrea del oído medio. ¿Diagnóstico y tratamiento?",
     ["A) Reactivación de una OMC simple; ciprofloxacino en gotas y derivar a ORL", "B) OMA; gentamicina en gotas", "C) Colesteatoma; gentamicina en gotas", "D) Otitis externa complicada; ciprofloxacino en gotas"],
     "A) Reactivación de una OMC simple: ciprofloxacino en gotas y derivar a ORL.",
     ["Perforación central + otorrea al mojarse + sin dolor = OMC simple. B: la OMA duele y da fiebre, y la gentamicina es ototóxica con tímpano perforado.",
      "C: el colesteatoma tiene perforación marginal y otorrea fétida. D: la otorrea viene del oído medio, no del CAE."],
     img=["OR_T1_fig22_perforacion_central.jpg"], pista="Gotas con el tímpano perforado → ciprofloxacino (no aminoglucósidos).", siglas=[("ORL", "otorrinolaringología")])
case(B5, "OR_T1 B5 caso MIR", "Caso MIR · Varón de 45 años con otorrea fétida intermitente de 4 años, perforación pequeña en el ático, hipoacusia de transmisión moderada y en la TC ocupación de partes blandas con un defecto óseo en el techo de la caja. ¿Qué es lo más adecuado?",
     ["A) RM con secuencias de difusión", "B) Timpanotomía exploradora", "C) Cultivo del exudado", "D) Gammagrafía con tecnecio"],
     "A) RM con secuencias de difusión.",
     ["Sospecha de colesteatoma (fétida + ático + erosión); la RM con difusión lo confirma sin cirugía. B es invasiva; C no diagnostica colesteatoma; D es la de la otitis externa MALIGNA."],
     img=["OR_T1_fig24_RM_difusion_colesteatoma.jpg"], pista="Colesteatoma dudoso → RM DIFUSIÓN.", siglas=[TCRM])

# ================= B6 =================
c2(B6, "OR_T1 B6", "Complicaciones de las otitis medias: clasificación, la más frecuente de cada grupo, si son más de la OMA o de la OMC, y meningitis otógena (germen y tratamiento).",
   "INTRATEMPORALES: MASTOIDITIS (la más frecuente en general, MIR), petrositis, parálisis facial, laberintitis. INTRACRANEALES: MENINGITIS (la más frecuente; S. PNEUMONIAE, MIR), absceso cerebral, tromboflebitis del seno lateral. Más en la OMC.",
   ["Meningitis otógena: la complicación intracraneal más frecuente de la OMA → antibiótico intravenoso ± cirugía."], siglas=[OMA])
c2(B6, "OR_T1 B6", "Mastoiditis (MIR 23, 65): edad, clínica, signo de Jacques, señales de alarma, prueba, tratamiento y cuándo mastoidectomía.",
   "MENORES DE 3 AÑOS; surco retroauricular BORRADO + SIGNO DE JACQUES. TC DE PEÑASCO. INGRESO + CEFTRIAXONA iv + MIRINGOTOMÍA. MASTOIDECTOMÍA si ABSCESO o NO MEJORA EN 48 h.",
   ["Clínica: dolor + fiebre + piel retroauricular roja y edematosa; Jacques = pabellón despegado hacia delante, fuera y abajo.",
    "Alarma: somnolencia, cefalea o focalidad neurológica (extensión intracraneal).",
    "Miringotomía (corte en el tímpano para drenar) con drenaje si el tímpano está íntegro."],
   img=["OR_T1_fig25_mastoiditis.jpg"], det="Niño pequeño con OMA que recae + pabellón despegado + retroauricular roja = mastoiditis. 🧠 «48 h sin mejorar o pus = quirófano».",
   siglas=[("TC", "tomografía computarizada"), OMA])
c2(B6, "OR_T1 B6", "Abscesos de la mastoiditis (1/2): subperióstico y de Luc (fístula de Gellé). Localización y clínica.",
   "SUBPERIÓSTICO (el MÁS FRECUENTE): entre periostio y cortical → tumefacción RETROAURICULAR fluctuante. DE LUC: PARED POSTERIOR DEL CAE ± salida de pus (fístula de Gellé).",
   ["El de Luc se confunde con una otitis externa."], img=["OR_T1_tabla3_abscesos_mastoiditis.png"], siglas=[CAE])
c2(B6, "OR_T1 B6", "Abscesos de la mastoiditis (2/2): de Bezold y de Mouret. Localización y clínica.",
   "BEZOLD: punta de la mastoides, ENTRE ECM Y DIGÁSTRICO → tumefacción LATEROCERVICAL + TORTÍCOLIS. MOURET: DEBAJO DEL DIGÁSTRICO → espacio RETROFARÍNGEO → RIESGO DE MEDIASTINITIS.",
   ["Mouret: tortícolis, trismus y abombamiento faríngeo."], img=["OR_T1_tabla3_abscesos_mastoiditis.png"],
   mnemo="«Bezold baja al cuello (ECM); Mouret se Mete hacia el Mediastino».", siglas=[("ECM", "músculo esternocleidomastoideo")])
c2(B6, "OR_T1 B6", "Parálisis facial otógena: OMA vs colesteatoma (instauración, tratamiento y segmento afectado).",
   "OMA: BRUSCA → miringotomía ± drenaje + antibiótico. COLESTEATOMA (causa más frecuente de parálisis facial otógena): LENTA → CIRUGÍA INMEDIATA revisando el 2.º CODO del facial.",
   siglas=[OMA])
c2(B6, "OR_T1 B6", "Petrositis y síndrome de Gradenigo: edad, tríada, pares implicados, diagnóstico y tratamiento.",
   "Niños < 7 años. GRADENIGO = OMA + DOLOR RETROORBITARIO (V) + DIPLOPÍA (VI), del mismo lado. TC (± RM). CEFALOSPORINA DE 3.ª GENERACIÓN ± cirugía.",
   ["La infección llega a la punta del peñasco, pegada al ganglio de Gasser (V) y al VI.",
    "Petrositis no es sinónimo de Gradenigo: puede afectar al ápex sin pares."],
   pista="Otitis + dolor detrás del ojo + visión doble = Gradenigo.", mnemo="«V de doloR, VI de Visión doble».", siglas=[OMA, TCRM])
c2(B6, "OR_T1 B6", "Laberintitis serosa vs purulenta: causa más frecuente, hipoacusia, dirección del nistagmo y tratamiento de la purulenta.",
   "Causa: COLESTEATOMA que erosiona el conducto HORIZONTAL. SEROSA: hipoacusia REVERSIBLE + nistagmo IRRITATIVO hacia el ENFERMO. PURULENTA (MIR): hipoacusia IRREVERSIBLE + nistagmo PARALÍTICO hacia el SANO.",
   ["Purulenta = necrosis del laberinto → quitar el colesteatoma + laberintectomía + antibiótico.",
    "La serosa es la excepción a «el nistagmo mira al sano»: el laberinto está irritado (hiperfunción)."],
   pista="Nistagmo que «huye» al sano + sordera total = laberintitis purulenta.", mnemo="«El nistagmo huye del pus».")
c2(B6, "OR_T1 B6", "Tromboflebitis del seno lateral (sigmoide) (MIR 25, 4): clínica, signo de Griesinger, diagnóstico y tratamiento.",
   "MASTOIDITIS + HIPERTENSIÓN INTRACRANEAL. GRIESINGER: eritema y edema retroauricular (venas emisarias). Elección: RM o ANGIO-RM; TC con contraste: DELTA VACÍO. Antibiótico de amplio espectro + cirugía.",
   ["HTIC: fiebre alta, cefalea, vómitos, papiledema, pares bajos.", "El trombo puede extenderse a la yugular interna o al seno cavernoso; puede dar hidrocefalia otógena."],
   img=["OR_T1_MIR2025_img4.png"], pista="Mastoiditis + signos de hipertensión intracraneal = trombosis del seno lateral.", siglas=[TCRM, ("HTIC", "hipertensión intracraneal")])
c2(B6, "OR_T1 B6", "Absceso cerebeloso otógeno: clínica, diagnóstico y tratamiento.",
   "DISMETRÍA y apraxia cerebelosa (+ fiebre); TC o RM (MIR 23, 1); DRENAJE + antibiótico intravenoso.",
   det="Colesteatoma + inestabilidad y dismetría del mismo lado = absceso cerebeloso.", siglas=[TCRM])
c2(B6, "OR_T1 B6", "Tabla resumen de las otitis (1/3): otitis externa difusa vs maligna (germen, clínica, diagnóstico, tratamiento y complicaciones).",
   "DIFUSA: Pseudomonas/S. aureus; limpieza + gotas antibióticas con corticoide. MALIGNA: Pseudomonas en diabéticos; granulación + parálisis facial; ciprofloxacino iv prolongado.",
   ["Difusa: dolor, otorrea, hipoacusia leve; otoscopia; complicaciones: celulitis o pericondritis.",
    "Maligna: otorrea persistente; otoscopia, TC, gammagrafía Tc-99; control de la diabetes; complicaciones: osteomielitis temporal, meningitis, trombosis."],
   img=["OR_T1_tabla4_diferencial_otitis.png"])
c2(B6, "OR_T1 B6", "Tabla resumen de las otitis (2/3): OMA vs otitis serosa.",
   "OMA: neumococo, H. influenzae, Moraxella; otalgia + fiebre; tímpano rojo y abombado; amoxicilina. SEROSA: disfunción de la trompa; hipoacusia sin dolor; tímpano retraído; conservador, drenajes si persiste.",
   ["OMA: el dolor cede con la otorrea; complicaciones: mastoiditis, perforación, meningitis.", "Serosa: diagnóstico con timpanometría; complicación: otitis adhesiva."],
   img=["OR_T1_tabla4_diferencial_otitis.png"], siglas=[OMA])
c2(B6, "OR_T1 B6", "Tabla resumen de las otitis (3/3): OMC simple vs colesteatoma.",
   "SIMPLE: perforación CENTRAL, otorrea indolora; antibiótico tópico + timpanoplastia. COLESTEATOMA: perforación MARGINAL, otorrea FÉTIDA, osteólisis; CIRUGÍA obligatoria.",
   ["Simple: complicación típica, erosión de la cadena.", "Colesteatoma: otoscopia (escamas), TC (destrucción ósea), RM (difusión); complicaciones: mastoiditis, fístula laberíntica, meningitis, abscesos."],
   img=["OR_T1_tabla4_diferencial_otitis.png"], mnemo="«Central = Calma; Marginal = Maligno».")
c2(B6, "OR_T1 B6", "Otosclerosis (1/2): herencia, epidemiología, dónde se forma el hueso y clínica (con las 2 paracusias).",
   "AUTOSÓMICA DOMINANTE (50-60 %); MUJERES, EMPEORA CON EL EMBARAZO, BILATERAL 80 %. Hueso nuevo en la VENTANA OVAL → fija la PLATINA DEL ESTRIBO → hipoacusia de TRANSMISIÓN progresiva. Paracusia de WILLIS (oye MEJOR con ruido) y de WEBER (peor al masticar).",
   ["Expresividad variable (MIR); 2:1 mujeres, raza blanca. El hueso nuevo se forma en la cápsula del laberinto (MIR).", "Además acúfenos y autofonía."],
   img=["OR_T1_fig26_otosclerosis.png"],
   pista="Mujer joven + transmisión bilateral progresiva + tímpano normal + empeora en el embarazo = otosclerosis. 🧠 «Willis = Wow, con ruido oigo mejor».")
c2(B6, "OR_T1 B6", "Otosclerosis (2/2): otoscopia, acumetría, impedanciometría, audiometría, tratamiento e imitadores.",
   "Tímpano NORMAL (SCHWARTZ: mancha rosada). Rinne −, Weber al afectado, GELLÉ NEGATIVO. Reflejo estapedial AUSENTE. MUESCA DE CARHART (VO cae en 2000 Hz). ESTAPEDECTOMÍA (MIR) o estapedotomía.",
   ["Schwabach alargado; complianza algo disminuida. Si rechaza la cirugía: fluoruro sódico + audífono.",
    "Imitadores: Paget, osteítis fibrosa, osteogénesis imperfecta, enfermedades ligadas al X."],
   img=["OR_T1_MIR2019_img31_anotada.png"], pista="Caída de la VO en 2000 Hz = muesca de Carhart = otosclerosis.", siglas=[("VO", "vía ósea")])
c2(V, "OR_T1 B6 valores", "Números clave · GRUPO 10 · COMPLICACIONES y OTOSCLEROSIS: edades de mastoiditis y petrositis, cuándo mastoidectomía, herencia, bilateralidad y frecuencia de la muesca de Carhart.",
   "Mastoiditis < 3 años · petrositis < 7 años · mastoidectomía si no mejora en 48 h · otosclerosis AD 50-60 %, mujeres 2:1, bilateral 80 % · Carhart en 2000 Hz.")
case(B6, "OR_T1 B6 caso MIR", "Caso MIR · Niño de 22 meses con OMA bilateral que mejoró con antibiótico; a los 12 días vuelve la fiebre, el pabellón está desplazado hacia fuera y abajo y la piel retroauricular roja y edematosa. ¿Diagnóstico?",
     ["A) Otitis externa", "B) Mastoiditis", "C) Condritis", "D) Celulitis"], "B) Mastoiditis.",
     ["Signo de Jacques (pabellón despegado) + piel retroauricular inflamada tras una OMA en un menor de 3 años."], img=["OR_T1_fig25_mastoiditis.jpg"], siglas=[OMA])
case(B6, "OR_T1 B6 caso MIR imagen", "Caso MIR 2023 · Varón de 45 años con otorrea izquierda fluctuante desde la infancia, epitelio en el ático, inestabilidad con lateropulsión y dismetría izquierdas, febrícula y leucocitosis. TC: ¿diagnóstico?",
     ["A) Laberintitis purulenta", "B) Meningitis otógena", "C) Absceso cerebeloso", "D) Trombosis del seno sigmoide"], "C) Absceso cerebeloso.",
     ["🔍 TC axial de fosa posterior: el lado izquierdo del paciente sale a la DERECHA de la imagen; ahí, en el cerebelo, una zona redondeada OSCURA (hipodensa) = pus.",
      "La mastoides sana tiene puntos NEGROS de aire; la enferma no. Colesteatoma + clínica cerebelosa del mismo lado + lesión hipodensa = absceso."],
     fimg=["OR_T1_MIR2023_img1.png"], img=["OR_T1_MIR2023_img1.png"], pista="Colesteatoma + dismetría del mismo lado = absceso cerebeloso.", siglas=[("TC", "tomografía computarizada")])
case(B6, "OR_T1 B6 caso MIR imagen", "Caso MIR 2025 · Niña de 7 años con otalgia y otorrea derechas de 3 semanas; tras recaer aparece una tumefacción retroauricular. RM (flecha): ¿qué sugiere?",
     ["A) Absceso subperióstico", "B) Trombosis venosa (seno lateral)", "C) Absceso cerebral retromastoideo", "D) Cerebritis"], "B) Trombosis venosa del seno lateral (sigmoide).",
     ["🔍 RM axial con contraste: los senos con sangre que circula se ven BLANCOS (mira el sano). El de la flecha tiene el centro OSCURO con borde que capta → trombo (equivale al «delta vacío» de la TC).",
      "A estaría FUERA del hueso, bajo la piel; C y D serían lesiones del parénquima."],
     fimg=["OR_T1_MIR2025_img4.png"], img=["OR_T1_MIR2025_img4.png"], pista="Mastoiditis + seno venoso que no se rellena = tromboflebitis del seno lateral.", siglas=[("RM", "resonancia magnética")])

# ================= Cardio T13 B3 =================
CD = "MIR::Cardiologia::(Top 09) T13 Cardiopatias congenitas::B3 Coartacion y TGV"
PGE = ("PGE1", "prostaglandina E1: mantiene ABIERTO el ductus")
VV = ("VI / VD", "ventrículo izquierdo / derecho")
c2(CD, "CD_T13 B3", "Coartación de aorta: ¿dónde está y en qué se diferencian la forma preductal y la posductal (edad, gravedad, clínica y ECG)?",
   "Istmo aórtico, DISTAL a la SUBCLAVIA IZQUIERDA. PREDUCTAL: neonato GRAVE (ICC → SHOCK al cerrarse el ductus). POSDUCTAL: la MÁS FRECUENTE, adolescente o adulto con HTA EN LOS BRAZOS.",
   ["Brazos y cabeza reciben bien la sangre (salen antes); las PIERNAS reciben poca.",
    "Posductal: cefalea, epistaxis ± claudicación o frialdad de piernas; suele descubrirse al estudiar una HTA en un adulto joven (MIR).",
    "ECG: adulto → sobrecarga del VI con eje izquierdo; neonato (preductal) → sobrecarga del VD."],
   det="Adulto joven con HTA + pulsos femorales débiles = coartación.", siglas=[("ICC", "insuficiencia cardiaca congestiva"), ("HTA", "hipertensión arterial"), VV])
c2(CD, "CD_T13 B3", "Coartación: ¿con qué anomalías se asocia (la más frecuente) y con qué síndrome?",
   "VÁLVULA AÓRTICA BICÚSPIDE (la más frecuente) y SÍNDROME DE TURNER.",
   ["También CIV y estenosis aórtica."], pista="Niña con Turner + HTA en los brazos → buscar coartación con ecocardiograma.", siglas=[("CIV", "comunicación interventricular")])
c2(CD, "CD_T13 B3", "Coartación de aorta en el adulto: ¿qué encuentras en la exploración y en la radiografía de tórax?",
   "Pulsos femorales débiles y retrasados + PA en brazos > piernas (diferencia > 20 mmHg). Rx: muescas costales (signo de ROESLER) y signo del «3» (casi patognomónico).",
   ["Colaterales MAMARIAS-INTERCOSTALES: se palpan en tórax, axila y zona interescapular; las intercostales dilatadas «muerden» el borde inferior de las costillas.",
    "Soplo mesosistólico aórtico (continuo si es severa). Rx: además aorta ascendente dilatada.",
    "Diagnóstico de elección: ecocardiograma; TC, RM o cateterismo para planificar."],
   img=["CD_T13_fig5_muescas_costales.jpg", "CD_T13_fig6_RM_coartacion.jpg"],
   trampa="DAP con Eisenmenger → diferencia de COLOR; coartación → de PRESIÓN y pulsos.",
   recuerda="Eisenmenger = shunt izquierda→derecha (CIA, CIV o DAP) que, por hipertensión pulmonar, se invierte (derecha→izquierda) → cianosis. En el DAP la sangre sin oxígeno entra en la aorta DESPUÉS de la subclavia izquierda: solo se ponen azules las piernas.",
   siglas=[("PA", "presión arterial"), ("Rx", "radiografía"), ("DAP", "ductus arterioso persistente"), ("CIA / CIV", "comunicación interauricular / interventricular")])
c2(CD, "CD_T13 B3", "Tratamiento de la coartación: neonato, neonato en shock, recoartación y resto de pacientes (indicaciones).",
   "Neonatos: CIRUGÍA (MIR); si hay shock, primero PGE1. Recoartación: ANGIOPLASTIA con balón ± STENT. Resto: STENT o cirugía si hay SÍNTOMAS o GRADIENTE > 20 mmHg.", siglas=[PGE])
c2(CD, "CD_T13 B3", "PGE1 vs ibuprofeno en el ductus: ¿qué hace cada uno, en qué cardiopatías se usa y por qué la coartación preductal entra en shock al cerrarse el ductus?",
   "PGE1 MANTIENE ABIERTO el ductus: coartación preductal crítica y TGV (cardiopatías dependientes del ductus). IBUPROFENO lo CIERRA: DAP del prematuro.",
   ["En la preductal la mitad inferior del cuerpo DEPENDE DEL DUCTUS: al cerrarse → shock; primer tratamiento: perfusión de PGE1 hasta la cirugía (MIR 25, 105).",
    "El ductus se mantiene abierto por las prostaglandinas; los AINE bloquean su síntesis."],
   pista="Neonato en shock por coartación → PGE1 (no ibuprofeno, que cerraría el ductus).", mnemo="«PGE1 = Para Guardar Abierto».",
   siglas=[PGE, ("TGV", "transposición de grandes vasos"), ("DAP", "ductus arterioso persistente"), ("AINE", "antiinflamatorios no esteroideos")])
c2(CD, "CD_T13 B3", "Transposición de grandes vasos (TGV): frecuencia, anatomía y por qué solo es viable con comunicaciones.",
   "Cardiopatía CIANÓTICA más frecuente del RECIÉN NACIDO (MIR 24, 119). AORTA del VD y PULMONAR del VI → 2 circuitos paralelos; solo vive si hay MEZCLA: CIA, DAP o CIV.",
   ["Sinónimo: transposición de grandes ARTERIAS (TGA). Sin tratamiento, mortalidad muy alta."],
   siglas=[VV, ("CIA / CIV / DAP", "comunicación interauricular / interventricular / ductus arterioso persistente")])
c2(CD, "CD_T13 B3", "TGV: exploración, ECG y radiografía típica.",
   "CIANOSIS DESDE EL NACIMIENTO (empeora al cerrarse el ductus); ECG con sobrecarga del VD; Rx con PLÉTORA pulmonar + «HUEVO COLGANDO DE UN HILO».",
   ["«Huevo»: corazón ovalado y pedículo estrecho por la superposición de los grandes vasos. Diagnóstico: ecocardiograma.",
    "El test de hiperoxia no sube la PaO₂ por encima de 100 mmHg."],
   img=["CD_T13_fig10_Rx_zueco_huevo_munieco.jpg"],
   det="RN cianótico desde el nacimiento + «huevo» = TGV (Fallot = «zueco» y cianosis en la lactancia).", siglas=[VV, ("RN", "recién nacido"), ("ECG / Rx", "electrocardiograma / radiografía"), ("PaO₂", "presión arterial de oxígeno")])
c2(CD, "CD_T13 B3", "TGV: tratamiento en 2 tiempos (técnicas y plazo de la cirugía).",
   "1) Asegurar la MEZCLA: PGE1 (MIR) + ATRIOSEPTOSTOMÍA DE RASHKIND. 2) Cirugía de JATENE (switch ARTERIAL) ANTES DE LAS 3 SEMANAS, con reimplante de las coronarias.",
   ["Rashkind: un catéter-balón rasga el tabique interauricular y agranda la CIA.",
    "Mustard y Senning (switch AURICULAR) en desuso: dejan el VD como ventrículo sistémico → fracaso ventricular y arritmias."],
   mnemo="«Jatene antes de las 3 semanas».", siglas=[PGE, VV])
case(CD, "CD_T13 B3 caso MIR", "Caso MIR · Neonato de 10 días con rechazo de las tomas e hipotonía; coartación de aorta preductal crítica que evoluciona a shock cardiogénico. ¿Primer tratamiento?",
     ["A) Prostaglandinas en perfusión", "B) Ibuprofeno", "C) Cirugía emergente", "D) Rashkind"], "A) Perfusión continua de prostaglandinas (PGE1).",
     ["Reabrir el ductus devuelve el flujo a la mitad inferior hasta la cirugía. B cerraría el ductus. D es para la TGV."], siglas=[PGE])
case(CD, "CD_T13 B3 caso MIR", "Caso MIR · RN a término cianótico, pO₂ 30 mmHg, hipertrofia del VD e imagen «de huevo» en la Rx. ¿Diagnóstico?",
     ["A) Transposición de grandes arterias", "B) DAP", "C) Tetralogía de Fallot", "D) Ebstein"], "A) Transposición de grandes arterias (= TGV).",
     ["TGA y TGV son lo mismo. El DAP es acianótico (shunt I→D). El Fallot da cianosis en la lactancia y corazón «en zueco»."],
     img=["CD_T13_fig10_Rx_zueco_huevo_munieco.jpg"],
     pista="Cuidado con los sinónimos: TGA = TGV.", siglas=[("TGA / TGV", "transposición de grandes arterias / vasos"), ("DAP", "ductus arterioso persistente"), ("RN / VD", "recién nacido / ventrículo derecho")])

save('cards_1dic_v2.json')
import collections
print(len(cards), collections.Counter(c[3].split('::')[-1] for c in cards))
