# -*- coding: utf-8 -*-
# OR T3 express (4 dic): laringe. Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.OR)
lib2.AUTO.update({"VPH": "virus del papiloma humano", "TNM": "tumor, ganglios (N), metástasis (M)"})
D = "MIR::Otorrinolaringologia::(Top 05) T3 Laringe::B1 Express"
T = "OR_T3 B1"
c2(D, T, "Nervio laríngeo SUPERIOR: qué hace su rama INTERNA y su rama EXTERNA, y qué pasa si se lesiona cada una.",
   "INTERNA (sensitiva): sensibilidad de la laringe → si falla, laringe ANESTESIADA → ASPIRACIONES. EXTERNA (motora): mueve el CRICOTIROIDEO, que TENSA la cuerda → si falla, VOZ DÉBIL y SIN AGUDOS.",
   ["Nervio RECURRENTE: mueve todos los demás músculos; el IZQUIERDO se lesiona más (más largo, rodea el cayado aórtico)."],
   img=["OR_T3_fig4_vago.png"])
c2(D, T, "Parálisis de cuerdas vocales: causa más frecuente y clínica/tratamiento según la posición (paramediana uni/bilateral, intermedia).",
   "Causa más frecuente: PERIFÉRICA (90 %), sobre todo CIRUGÍA DE TIROIDES. PARAMEDIANA UNILATERAL: voz BITONAL → foniatría o inyección en la cuerda. PARAMEDIANA BILATERAL: DISNEA (URGENCIA) → TRAQUEOTOMÍA o cordectomía. INTERMEDIA: voz AÉREA + ASPIRACIONES → medializar la cuerda.",
   [], img=["OR_T3_tabla1_paralisis.png"],
   recuerda="💡 Paramediana = las cuerdas quedan casi juntas: se habla regular, pero si son las dos, NO pasa el aire.")
c2(D, T, "Disfonía ESPASMÓDICA vs disfonía por TENSIÓN MUSCULAR: clínica, exploración y tratamiento.",
   "ESPASMÓDICA: voz ENTRECORTADA, «ESTRANGULADA», temblorosa → TOXINA BOTULÍNICA en el músculo vocal (MIR 21, 63). TENSIÓN MUSCULAR: profesional de la voz con estrés; voz FORZADA y ÁSPERA, fatiga; fibroscopia: la laringe se ACORTA de delante atrás al hablar, SIN lesiones (MIR 24, 63) → higiene vocal y foniatría.", [])
c2(D, T, "¿Por qué se trata con TOXINA BOTULÍNICA la disfonía espasmódica?",
   "Es una DISTONÍA FOCAL: los músculos de la cuerda (en la aductora, el tiroaritenoideo) se contraen solos en ESPASMOS al hablar → voz estrangulada. La toxina BLOQUEA la liberación de ACETILCOLINA en la placa motora → DEBILITA parcialmente ese músculo → ya no puede hacer el espasmo y la voz sale fluida.",
   ["El efecto dura unos 3-4 meses → inyecciones PERIÓDICAS + logopedia.", "Es el mismo tratamiento que otras distonías focales: blefaroespasmo, tortícolis espasmódica."],
   trampa="Cortar el recurrente o quitar el músculo NO sirve; los relajantes musculares orales solo son paliativos.")
c2(D, T, "NÓDULOS vs PÓLIPO vs EDEMA DE REINKE: paciente típico, lado, localización y tratamiento.",
   "NÓDULOS: MUJERES que hablan mucho (profesoras) y NIÑOS; BILATERALES, unión tercio anterior-medio; mejoran con reposo → REPOSO VOCAL y FONIATRÍA (cirugía si no mejoran). PÓLIPO: HOMBRE, tabaco y esfuerzos de voz; UNILATERAL → MICROCIRUGÍA + anatomía patológica. REINKE: FUMADOR y hablador; edema de LAS DOS cuerdas → dejar el tabaco + DECORTICACIÓN («stripping»).",
   [], img=["OR_T3_tabla2_lesiones_gloticas.png"],
   mnemo="«Nódulos = Niñas y profes, los dos lados. Pólipo = Pepe fumador, un lado».")
c2(D, T, "Otras lesiones laríngeas benignas: úlcera de contacto, granuloma postintubación, papilomas y laringocele.",
   "ÚLCERA DE CONTACTO (Jackson): tercio POSTERIOR, mal hábito al hablar → foniatría. GRANULOMA POSTINTUBACIÓN: también POSTERIOR → láser si no involuciona. PAPILOMAS: VPH 6 y 11, NIÑOS (contagio en el parto), aspecto de COLIFLOR, RECIDIVAN. LARINGOCELE: bulto cervical BLANDO que CRECE CON VALSALVA (músicos, sopladores de vidrio) → CIRUGÍA (10 % asocia CARCINOMA).", [])
c2(D, T, "Cáncer de laringe: epidemiología, tipo histológico, factor de riesgo y cuándo hacer laringoscopia.",
   "Cáncer MÁS FRECUENTE de cabeza y cuello (MIR 17, 115). CARCINOMA EPIDERMOIDE. TABACO (el alcohol, sobre todo en el supraglótico). DISFONÍA de MÁS DE 15 DÍAS → LARINGOSCOPIA.", [])
c2(D, T, "Cáncer SUPRAGLÓTICO vs GLÓTICO vs SUBGLÓTICO: síntoma principal, ganglios y pronóstico. ¿Por qué el glótico tiene mejor pronóstico?",
   "SUPRAGLÓTICO (el más frecuente en España): síntomas VAGOS (PICOR de garganta, molestia, otalgia refleja), el que MÁS GANGLIOS da → mal pronóstico. GLÓTICO: DISFONÍA PRECOZ + cuerda SIN LINFÁTICOS → MEJOR pronóstico. SUBGLÓTICO: el más RARO; DISNEA y ESTRIDOR tardíos → muy mal pronóstico.",
   ["💡 El glótico avisa pronto (la voz cambia con lesiones mínimas) y no tiene por dónde dar ganglios."],
   recuerda="Factor pronóstico MÁS importante en cabeza y cuello: los GANGLIOS. 80 % de recidivas en los 2 primeros años.")
c2(D, T, "Cáncer de laringe: tratamiento según T y cuándo hacer vaciamiento cervical.",
   "T1-T2: cirugía PARCIAL (cordectomía, láser…) o RADIOTERAPIA. T3-T4: casi siempre LARINGUECTOMÍA TOTAL (o quimio + radio para intentar conservar la laringe; si falla, cirugía de rescate). VACIAMIENTO en todos los N0 SALVO T1-T2 GLÓTICOS (casi nunca dan ganglios).", [])
c2(D, T, "Obstrucción de vía aérea ALTA: signos y tratamiento. ¿Dónde se hace la traqueotomía y por qué no en el 1.er anillo?",
   "ESTRIDOR INSPIRATORIO + TIRAJE → TRAQUEOTOMÍA (MIR 19, 113). En el 2.º-3.er ANILLO, NUNCA en el 1.º (ESTENOSIS laringotraqueal). La CRICOTIROTOMÍA solo en extrema urgencia fuera del hospital.",
   [], trampa="La cianosis es INESPECÍFICA (aparece en cualquier insuficiencia respiratoria); lo que localiza la obstrucción en la laringe es el estridor INSPIRATORIO + tiraje.")
case(D, T + " caso", "Caso (MIR 2021 #2, reescrita) · Profesora de educación infantil con disfonía y voz cansada de 6 meses, relacionada con el esfuerzo vocal; empeora durante la semana y mejora el fin de semana. ¿Diagnóstico con esta laringoscopia?",
     ["A) Pólipos vocales", "B) Carcinoma de cuerdas vocales", "C) NÓDULOS VOCALES", "D) Quistes vocales"],
     "C) NÓDULOS VOCALES.",
     ["En la imagen: pequeñas elevaciones SIMÉTRICAS en las DOS cuerdas, en la unión del tercio anterior y medio.",
      "Profesora + mejora con el reposo + bilateral = nódulos. A: el pólipo es unilateral (hombre fumador). D: el quiste suele ser unilateral."],
     fimg=["OR_T3_MIR2021_img2_nodulos.png"])
case(D, T + " caso", "Caso (MIR 2024 #63, reescrita) · Hombre de 48 años, profesor universitario, con voz áspera y forzada, cambios de tono y fatiga al hablar desde hace años. Fibroscopia sin lesiones en las cuerdas, pero el vestíbulo laríngeo se ACORTA de delante atrás al hablar. ¿Diagnóstico?",
     ["A) Parálisis abductora laríngea", "B) Disfonía espasmódica", "C) Distonía de la musculatura extrínseca", "D) DISFONÍA POR TENSIÓN MUSCULAR"],
     "D) DISFONÍA POR TENSIÓN MUSCULAR.",
     ["Profesional de la voz + voz forzada + sin lesiones + acortamiento anteroposterior al hablar = tensión muscular.",
      "B: la espasmódica da voz ENTRECORTADA y estrangulada. A: daría voz aérea. C: la musculatura extrínseca sube y baja la laringe al tragar."])
case(D, T + " caso", "Caso (MIR 2024 #24, reescrita) · Bultos en los dos lados del cuello, molestias de garganta de meses, algo de disfagia, VOZ ENGOLADA, SIN disfonía ni disnea, pérdida de 3 kg; gran bebedor, no fuma. Boca y orofaringe normales. Con esta videofibroscopia, ¿qué es correcto?",
     ["A) Lesión que RESPETA las cuerdas vocales, sugestiva de carcinoma de SUPRAGLOTIS", "B) Lesión transglótica, carcinoma de laringe T2", "C) Lesión en seno piriforme, carcinoma de hipofaringe", "D) Lesión en amígdala derecha, carcinoma de orofaringe T2"],
     "A) Carcinoma de SUPRAGLOTIS.",
     ["Cómo leer la imagen: las CUERDAS VOCALES son las bandas blancas del centro y están LISAS (sin lesión); los SENOS PIRIFORMES (los «bolsillos» a cada lado) están LIBRES; la lesión irregular está en la CARA LARÍNGEA DE LA EPIGLOTIS = supraglotis.",
      "Paso a paso con la clínica: sin disfonía → no es glótico. Muchos ganglios bilaterales + síntomas vagos + alcohol → SUPRAGLÓTICO (el que más ganglios da). B: un T2 glótico daría disfonía y casi no da ganglios. D: la orofaringe era normal."],
     fimg=["OR_T3_MIR2024_img24_supraglotis.png"])
case(D, T + " caso", "Caso (MIR 2019 #113, reescrita) · A las 2 de la madrugada un paciente se asfixia en urgencias. Hay preparado un gotero de teofilina y un bisturí para traqueotomía. Eliges el bisturí porque el paciente:",
     ["A) Tiene estridor espiratorio y edema de pulmón", "B) Está muy cianótico", "C) Está taquicárdico y sudoroso", "D) Tiene ESTRIDOR INSPIRATORIO y TIRAJE"],
     "D) ESTRIDOR INSPIRATORIO y TIRAJE.",
     ["Paso a paso: la traqueotomía solo sirve si la obstrucción está ARRIBA (laringe). Lo que localiza la obstrucción alta es el estridor INSPIRATORIO + tiraje.",
      "B: la CIANOSIS es inespecífica: aparece en cualquier fallo respiratorio (asma, edema de pulmón…) y no dice dónde está el problema. A: el edema de pulmón es abajo (teofilina/diuréticos, no bisturí). C: inespecífico."])
case(D, T + " caso", "Caso (MIR 2017 #115, reescrita) · Hombre de 55 años, fumador de 1 paquete/día desde joven, con disfonía de 3 meses y desde hace un mes una masa laterocervical PÉTREA y algo de disnea de esfuerzo. ¿Diagnóstico?",
     ["A) Carcinoma indiferenciado nasofaríngeo", "B) Adenocarcinoma de base de lengua", "C) Carcinoma mucoepidermoide de hipofaringe", "D) CARCINOMA EPIDERMOIDE DE LARINGE"],
     "D) CARCINOMA EPIDERMOIDE de laringe.",
     ["Fumador + disfonía > 15 días + adenopatía dura = cáncer de laringe, tipo epidermoide (el más frecuente de cabeza y cuello)."])
save('cards_t3or.json')
print(len(cards))
