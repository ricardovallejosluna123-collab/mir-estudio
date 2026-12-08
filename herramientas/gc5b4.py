# -*- coding: utf-8 -*-
# GC T5 B4 (7 dic): neoplasia trofoblástica gestacional + repaso de hemorragias del 1.er trimestre. Formato nuevo.
from lib2 import *
import lib2
lib2.AUTO.update({
    "ETG": "enfermedad trofoblástica gestacional", "NTG": "neoplasia trofoblástica gestacional",
    "MHC": "mola hidatiforme completa", "MHP": "mola hidatiforme parcial", "MHI": "mola hidatiforme invasora",
    "CC": "coriocarcinoma", "TTLP": "tumor trofoblástico del lecho placentario", "TTE": "tumor trofoblástico epitelioide",
    "hCG": "gonadotropina coriónica humana", "β-hCG": "subunidad beta de la gonadotropina coriónica humana",
    "HPL": "lactógeno placentario humano", "MTX": "metotrexato", "QT": "quimioterapia", "poliQT": "varios quimioterápicos juntos",
    "RT": "radioterapia", "EMA-CO": "etopósido + metotrexato + actinomicina D + ciclofosfamida + vincristina (Oncovin)",
    "TAC": "tomografía computarizada", "TC": "tomografía computarizada", "RM": "resonancia magnética", "Rx": "radiografía",
    "ECO-TV": "ecografía transvaginal", "SG": "saco gestacional", "LC": "latido cardiaco", "1T": "primer trimestre",
    "HSG": "histerosalpingografía"})
D = "MIR::Ginecologia::(Top 04) T5 Hemorragias del primer trimestre::B4 Neoplasia trofoblastica y repaso"
T = "GC_T5 B4"

c2(D, T, "NTG (neoplasia trofoblástica gestacional) tras el legrado de una mola: ¿cuáles son los 3 criterios diagnósticos (basta uno)?",
   "hCG en MESETA ≥ 3 semanas (días 7, 14 y 21) · hCG en AUMENTO ≥ 2 semanas (días 7 y 14) · DIAGNÓSTICO HISTOLÓGICO.",
   ["- Por qué: tras un legrado completo la hCG debe BAJAR cada semana; si se queda quieta o sube, hay tejido vivo fabricándola.",
    "- No confundir con la ETG RESISTENTE: hCG que se estanca o sube ≥ 3 semanas después del 1.er ciclo de QT."],
   img=["GC_T5_fig6_tto_ETG.png"], pista="Meseta 3 / aumento 2.")

c2(D, T, "NTG: ¿cuáles son los 4 tipos histológicos y cuál prolifera el trofoblasto INTERMEDIO y secreta HPL en vez de β-hCG? (fallada el 7 dic)",
   "MOLA INVASORA · CORIOCARCINOMA · TTLP · TTE. El TTLP (tumor del lecho/sitio placentario) = trofoblasto INTERMEDIO + secreta HPL (no β-hCG).",
   ["- Mola invasora: tejido molar CON vellosidades que invade el miometrio.",
    "- Coriocarcinoma: sincitio + citotrofoblasto SIN vellosidades coriales.",
    "- TTLP: tejido placentario maduro con proliferación del trofoblasto intermedio (MIR 21, 67).",
    "- TTE: tumor trofoblástico epitelioide.",
    "- Tu respuesta: nombraste los 4, pero en el TTLP faltó «INTERMEDIO» y que secreta HPL."],
   mnemo="«CC = Cero vellosidades; TTLP = trofoblasto inTermedio + HPL».",
   pista="Biopsia con «trofoblasto intermedio» meses-años después de un embarazo → TTLP.")

c2(D, T, "NTG (mola invasora / coriocarcinoma) de BAJO riesgo: ¿tratamiento de elección, qué se asocia y cuánto tiempo evitar el embarazo?",
   "METOTREXATO en monoterapia + ÁCIDO FOLÍNICO (rescata las células sanas). Alternativa: actinomicina D. Evitar embarazo 1 AÑO desde que TERMINA la QT.",
   ["- Cómo actúa el MTX: antifolato → frena la síntesis de ADN de las células que se dividen muy rápido (el trofoblasto).",
    "- Cura ≈ 100 % incluso con metástasis pulmonares.",
    "- El año sin embarazo: el MTX es teratógeno y la hCG de un embarazo nuevo taparía una recaída."],
   trampa="El año se cuenta desde el final de la QT, no desde el embarazo.")

c2(D, T, "TTLP y TTE (tumor trofoblástico del lecho placentario y epitelioide): ¿cómo se tratan y por qué no con metotrexato?",
   "CIRUGÍA: HISTERECTOMÍA + SALPINGUECTOMÍA BILATERAL + LINFADENECTOMÍA PÉLVICA ± poliQT si hay metástasis.",
   ["- Por qué: crecen lento y responden MAL a la QT → lo que cura es quitarlos.",
    "- La histerectomía también se plantea en la NTG si tiene los deseos genésicos cumplidos."],
   img=["GC_T5_fig6_tto_ETG.png"])

c2(D, T, "Enfermedad trofoblástica METASTÁSICA: criterios de ALTO riesgo (7) y tratamiento según el riesgo.",
   "ALTO riesgo: edad > 40 · embarazo A TÉRMINO previo · > 12 meses desde el embarazo · tumor ≥ 5 cm · hCG > 100.000 · metástasis en CEREBRO o HÍGADO · resistente a QT.",
   ["- BAJO riesgo → MTX en monoterapia (≈ 100 % de curación).",
    "- ALTO riesgo → poliQT EMA-CO (75-80 %) + RT si hay metástasis cerebrales o hepáticas.",
    "- La HISTERECTOMÍA NO sirve en la metastásica.",
    "- Curación = 5 años sin enfermedad."],
   mnemo="«Más tumor y más tiempo»: más edad, más meses, más centímetros, más hCG, órganos graves.",
   trampa="Metástasis PULMONARES solas NO son alto riesgo.")

c2(D, T, "ETG (enfermedad trofoblástica gestacional): ¿cuál es la 1.ª y la 2.ª localización de metástasis y qué estudio de extensión se pide ante una NTG? (fallada el 7 dic)",
   "1.º PULMÓN (Rx de tórax: «suelta de globos») · 2.º VAGINA → EXPLORARLA. Extensión: Body-TAC + RM pélvica + ECO-TV.",
   ["- Tu respuesta: pusiste cerebro e hígado; esas son las GRAVES (criterio de alto riesgo), no las más frecuentes.",
    "- Dato extra de la profesora: «explorad: a veces pedimos muchas pruebas cuando con una exploración bastaba».",
    "- Por qué tan pronto y por sangre: el trofoblasto está hecho para invadir los vasos maternos."],
   pista="Frecuentes = pulmón y vagina; graves = cerebro e hígado.")

c2(D, T, "Flujograma de la ETG: desde la sospecha de mola hasta el alta (pasos en orden).",
   "1) Hormonas TIROIDEAS + Rx de TÓRAX + ANTICONCEPCIÓN → 2) LEGRADO por ASPIRACIÓN → 3) hCG SEMANAL → negativa 3 semanas = mensual 6 m (MHP) / 12 m (MHC) → curada · meseta o aumento = NTG → Body-TAC + RM + ECO-TV → MHI/CC: bajo riesgo MTX, alto poliQT; TTLP/TTE: histerectomía + salpinguectomía + linfadenectomía ± poliQT.",
   ["- Nunca legra cortante (clase): abre vasos y disemina.",
    "- La anticoncepción evita que la hCG de un embarazo nuevo se confunda con una recaída."],
   img=["GC_T5_fig6_tto_ETG.png"])

c2(D, T, "Hemorragias del 1.er trimestre (amenaza, aborto, ectópico, mola): ¿qué dato llave distingue cada una en la exploración, la eco y la β-hCG?",
   "AMENAZA: sin dolor, cérvix CERRADO, CON latido, β-hCG sube · ABORTO: con dolor, cérvix MODIFICADO, sin latido/sin embrión, β-hCG BAJA · ECTÓPICO: dolor (shock), dolor a la movilización cervical, ÚTERO VACÍO, β-hCG sube pero NO SE DUPLICA en 48 h · MOLA: hiperémesis, hipertiroidismo, útero MAYOR que la amenorrea, «COPOS DE NIEVE», β-hCG > 100.000.",
   [], img=["GC_T5_tabla2_hemorragias_1T.png"],
   det="Útero grande + hiperémesis + β-hCG > 100.000 + vesículas sin embrión = mola.")

c2(D, T, "Metrorragia del 1T con ECO-TV en la que «no se ve nada»: ¿qué hacer según la β-hCG y qué significa su evolución a las 48 h?",
   "β-hCG < 1.500 → REPETIR en 48 h: BAJA = aborto · MESETA = ectópico · se DUPLICA = gestación evolutiva. β-hCG > 1.500 (ya debería verse el SG) → POSIBLE ECTÓPICO.",
   ["- SG intrauterino sin embrión o embrión < 7 mm sin LC → repetir en 7-10 días.",
    "- Aborto: embrión > 7 mm sin LC o SG > 25 mm vacío."],
   img=["GC_T5_fig7_algoritmo_metrorragia_1T.png"])

case(D, T + " caso", "Caso (MIR 2021 #67, reescrita) · Mujer de 26 años con un aborto espontáneo de 12 semanas hace 2 años (sin legrado). Desde hace un mes sangra a diario, sin fiebre ni dolor. ECO-TV: endometrio engrosado con imagen intracavitaria polipoidea. Biopsia endometrial: proliferación del trofoblasto intermedio. ¿Cuál es el diagnóstico?",
     ["A) Coriocarcinoma.", "B) Tumor trofoblástico del lecho placentario.", "C) Hiperplasia endometrial atípica.", "D) Pólipo endometrial."],
     "B) Tumor trofoblástico del lecho placentario (TTLP).",
     ["- Paso 1: embarazo previo + sangrado meses-años después → pensar en ETG.",
      "- Paso 2: «trofoblasto INTERMEDIO» es la firma del TTLP.",
      "- A: el coriocarcinoma es sincitio + citotrofoblasto sin vellosidades.",
      "- C y D: no tienen trofoblasto."])

case(D, T + " caso", "Caso (MIR 2019 #170, reescrita) · Mujer de 51 años con metrorragia abundante desde hace 2 horas, baches de amenorrea en el último año, última regla hace 2 meses, sin sofocos. Útero de 8 cm. ECO-TV: endometrio de 28 mm, hiperecogénico, con múltiples zonas hipoecoicas. ¿Qué prueba pedir en PRIMER lugar?",
     ["A) Histeroscopia diagnóstica con biopsia dirigida.", "B) Legrado uterino diagnóstico-terapéutico.", "C) β-hCG en sangre.", "D) Estudio hormonal (FSH, LH y estradiol)."],
     "C) β-hCG en sangre.",
     ["- Toda mujer en edad fértil que sangra → lo PRIMERO es descartar embarazo (aunque tenga 51 años y reglas irregulares: aún no es menopáusica).",
      "- La imagen (endometrio grueso con zonas hipoecoicas) puede ser una ETG.",
      "- A y B: biopsiar o legrar a una embarazada puede provocar un aborto; van después."],
     siglas=[("FSH", "hormona foliculoestimulante"), ("LH", "hormona luteinizante")])

case(D, T + " caso", "Caso (propia) · Mujer de 30 años con legrado por aspiración por mola completa. Rx de tórax inicial normal. β-hCG: día 7, 4.100; día 14, 4.050; día 21, 4.120 mUI/mL. Exploración normal. ¿Actitud correcta?",
     ["A) Seguir con β-hCG semanal hasta 3 negativas seguidas.", "B) Repetir el legrado por aspiración.", "C) Diagnosticar NTG y hacer estudio de extensión (Body-TAC, RM pélvica, ECO-TV) antes de tratar.", "D) Histerectomía total por ser mola completa."],
     "C) Diagnosticar NTG y hacer estudio de extensión.",
     ["- β-hCG en MESETA 3 semanas (7, 14, 21) = criterio de NTG.",
      "- A: seguir esperando retrasa el diagnóstico. B: no se re-legra por meseta. D: la histerectomía no es el paso siguiente."])

case(D, T + " caso", "Caso (propia; dudaste A/B el 7 dic) · Mujer de 27 años con mola completa evacuada hace 4 meses. β-hCG en aumento 2 semanas, ahora 9.000 mUI/mL. Dos nódulos pulmonares de 1 cm, sin lesiones cerebrales ni hepáticas; lesión uterina de 3 cm. Quiere más hijos. ¿Tratamiento de elección?",
     ["A) Metotrexato en monoterapia + ácido folínico.", "B) Poliquimioterapia EMA-CO.", "C) Histerectomía con salpinguectomía bilateral.", "D) Poliquimioterapia + radioterapia pulmonar."],
     "A) Metotrexato en monoterapia + ácido folínico.",
     ["- Paso 1: hCG subiendo 2 semanas → NTG.",
      "- Paso 2: cuenta criterios de alto riesgo: 27 años, viene de mola (no de parto), 4 meses, 3 cm, hCG 9.000, sin cerebro ni hígado → NINGUNO → BAJO riesgo.",
      "- Paso 3: bajo riesgo = MTX en monoterapia (cura ≈ 100 % aunque haya metástasis pulmonares).",
      "- B: EMA-CO es para alto riesgo. C: quiere hijos y la histerectomía no sirve en la metastásica. D: la RT solo si hay metástasis cerebrales o hepáticas."],
     pista="Metástasis pulmonares ≠ alto riesgo: cuenta siempre los criterios.")

case(D, T + " caso", "Caso (propia) · Mujer de 43 años con parto a término hace 15 meses. Cefalea y metrorragia. β-hCG 230.000 mUI/mL. TC: metástasis pulmonares y dos lesiones cerebrales. Biopsia: coriocarcinoma. ¿Tratamiento más adecuado?",
     ["A) Metotrexato en monoterapia con ácido folínico.", "B) Histerectomía total y observación con β-hCG.", "C) PoliQT EMA-CO + radioterapia de las metástasis cerebrales.", "D) Actinomicina D en monoterapia."],
     "C) PoliQT EMA-CO + radioterapia cerebral.",
     ["- Alto riesgo por muchos criterios: > 40 años, parto a término, > 12 meses, hCG > 100.000, metástasis cerebrales.",
      "- Alto riesgo = EMA-CO; con metástasis cerebrales o hepáticas, + RT.",
      "- A y D: monoterapia solo en bajo riesgo. B: la histerectomía no sirve en la metastásica."])

case(D, T + " caso", "Caso (MIR 2020 #9, reescrita; acertada con duda el 7 dic) · Mujer de 39 años, amenorrea de 7 semanas, sangrado escaso de 24 h sin dolor, náuseas y vómitos persistentes desde hace 4 días. Test de embarazo positivo, β-hCG 105.000 UI/L. ECO-TV en la imagen. ¿Qué indicarías?",
     ["A) Repetir eco y β-hCG cada 48 h.", "B) Reposo, antieméticos y eco en una semana.", "C) Misoprostol sistémico.", "D) Legrado uterino."],
     "D) Legrado uterino (evacuación por aspiración): es una MOLA.",
     ["- Cómo leer la eco: útero lleno de VESÍCULAS NEGRAS (anecoicas) de distintos tamaños («racimo de uvas» / «copos de nieve»), SIN saco gestacional ni embrión.",
      "- Hiperémesis + β-hCG > 100.000 + esa imagen = mola → legrado por aspiración.",
      "- A: repetir cada 48 h es para cuando no se ve nada y la β-hCG es < 1.500. B: retrasa el tratamiento. C: el misoprostol no se usa en la mola (las contracciones pueden embolizar tejido molar)."],
     fimg=["GC_T5_eco_MIR2020_9_sinpie.png"], img=["GC_T5_eco_MIR2020_9_anotada.png"],
     pista="Hiperémesis + β-hCG > 100.000 + vesículas sin embrión = mola → aspiración, nunca QT de entrada.")

case(D, T + " caso", "Caso (propia) · Mujer de 29 años, amenorrea de 6 semanas, sangrado escaso sin dolor. Constantes normales, abdomen blando, cérvix cerrado sin dolor a la movilización. ECO-TV: sin SG intrauterino, sin masas anexiales, sin líquido libre. β-hCG 900 mUI/mL. ¿Actitud correcta?",
     ["A) Metotrexato IM por sospecha de ectópico.", "B) Repetir la β-hCG en 48 horas.", "C) Laparoscopia diagnóstica.", "D) Legrado por aspiración por aborto diferido."],
     "B) Repetir la β-hCG en 48 horas.",
     ["- «No veo nada» + β-hCG < 1.500 → aún puede ser pronto para ver el saco → repetir en 48 h.",
      "- A: no hay diagnóstico de ectópico todavía. C: estable y sin líquido libre, no se opera. D: no hay saco que legrar (y podría ser un embarazo sano)."],
     siglas=[("IM", "intramuscular")])

# «Sorpresa» del Libro Gordo (no cupieron en el bloque)
case(D, T + " sorpresa", "Sorpresa (MIR 2017 #233, reescrita) · Mujer de 32 años, amenorrea de 9 semanas, hiperémesis de 6 días y metrorragia escasa; útero como de 14 semanas; eco con «copos de nieve» sin SG; β-hCG 110.000 mUI/mL. Tras evacuación por aspiración se diagnostica MOLA COMPLETA. ¿Qué seguimiento está indicado?",
     ["A) Metotrexato + ácido folínico semanales hasta normalizar la β-hCG.", "B) β-hCG semanal hasta 3 negativas seguidas y luego mensual hasta completar el año.", "C) TC cerebral y torácica cada 3 meses durante 1 año.", "D) Rx de tórax cada 3 meses durante 1 año."],
     "B) β-hCG semanal hasta 3 negativas, luego MENSUAL 12 meses (mola completa).",
     ["- Mola PARCIAL: mensual 6 meses; COMPLETA: 12 meses.",
      "- Si sigue negativa, está curada y puede buscar embarazo.",
      "- A: la mola NUNCA lleva QT de entrada. C y D: el seguimiento es con hCG, no con imagen."])

case(D, T + " sorpresa", "Sorpresa (MIR 2018 #104, reescrita) · Mujer de 36 años con 3 abortos espontáneos del 1.er trimestre y ningún embarazo a término. ¿Qué estudio NO se pide en primer término?",
     ["A) Histerosalpingografía.", "B) Cariotipo en sangre de ambos miembros de la pareja.", "C) Anticuerpos antifosfolípidos.", "D) Ecografía vaginal."],
     "A) Histerosalpingografía (HSG).",
     ["- Si se queda embarazada, sus trompas son permeables: la HSG (que mira la permeabilidad tubárica) no aporta nada.",
      "- Sí se piden: cariotipo de los padres (cromosomopatías = causa más frecuente de aborto precoz), antifosfolípidos (trombofilia) y eco vaginal (malformaciones uterinas: bicorne, septo)."],
     pista="Abortos de repetición: cariotipo de ambos + antifosfolípidos + eco; HSG no.")

case(D, T + " sorpresa", "Sorpresa (MIR 2025 #5, reescrita; en el examen llevaba foto de la laparoscopia) · Mujer de 18 años con dolor abdominal intenso, febrícula, test de embarazo positivo, manchado vaginal de 3 días y líquido libre en la eco. En la laparoscopia, tras aspirar sangre, se ve una trompa con una zona central abultada. ¿Diagnóstico?",
     ["A) Gestación ectópica.", "B) Quiste de ovario complicado.", "C) Apendicitis aguda.", "D) Enfermedad inflamatoria pélvica."],
     "A) Gestación ectópica (tratamiento: salpinguectomía).",
     ["- Embarazada + dolor + sangrado escaso + hemoperitoneo = ectópico hasta que se demuestre lo contrario.",
      "- La febrícula (irritación peritoneal) es un distractor que lleva a pensar en EIP o apendicitis.",
      "- Imagen: trompa con la parte central ABULTADA (el embarazo dentro de la trompa)."])

save('cards_GC_T5_B4.json')
print(len(cards))
