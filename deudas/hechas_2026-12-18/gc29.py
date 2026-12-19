# -*- coding: utf-8 -*-
# Deuda GC T29 Patología uterina B1-B3 (18 dic)
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"DIU": "dispositivo intrauterino", "LNG": "levonorgestrel (gestágeno)", "ACO": "anticonceptivos orales", "GnRH": "hormona liberadora de gonadotropinas", "AINE": "antiinflamatorios no esteroideos", "SOP": "síndrome de ovario poliquístico", "ILV": "invasión linfovascular", "BSGC": "biopsia selectiva del ganglio centinela", "RM": "resonancia magnética", "TAC": "tomografía computarizada", "QT": "quimioterapia", "RT": "radioterapia", "MSI": "inestabilidad de microsatélites", "NSMP": "sin perfil molecular específico", "FIGO": "Federación Internacional de Ginecología y Obstetricia", "IHQ": "inmunohistoquímica", "HIFU": "ultrasonidos focalizados de alta intensidad"})
R = "MIR::Ginecologia::(Top 02) T29 Patologia uterina::"
D, T = R + "B1 Miomas", "GC_T29 B1"
c2(D, T, "MIOMAS: qué son, perfil de la mujer, de qué hormona dependen y qué factores los hacen MENOS frecuentes.",
   "QUÉ SON: tumor benigno de MÚSCULO LISO, el tumor genital MÁS FRECUENTE (20-25 %). PERFIL: 30-50 AÑOS, NULÍPARA, raza NEGRA. DEPENDEN de ESTRÓGENOS. MENOS en: FUMADORAS, MULTÍPARAS y usuarias de ACO.",
   ["Hipotiroidismo y déficit de vitamina D: más riesgo y más crecimiento"])
c2(D, T + " fallada", "MIOMAS, clasificación FIGO: ¿qué números son SUBMUCOSOS, INTRAMURALES y SUBSEROSOS? ¿Cuáles sangran más y cuáles son los más frecuentes? ¿Qué son el 0, el 7 y el 8?",
   "SUBMUCOSOS: 0, 1 y 2, los que MÁS SANGRAN. INTRAMURALES: 3 y 4, los MÁS FRECUENTES. SUBSEROSOS: 5, 6 y 7, comprimen. 0: TODO en la cavidad. 7: PEDICULADO por fuera. 8: cervical, en el ligamento ancho o parásito.",
   ["Tipo 1: más del 50 % dentro de la cavidad; tipo 2: 50 % o menos", "«Mioma parido»: submucoso que asoma por el cuello, con dolor y sangrado"],
   img=["GC_T29_fig1_tipos_miomas_FIGO.png"], mnemo="0-1-2 sangran dentro, 3-4 callan en la pared, 5-6-7 aprietan fuera.")
c2(D, T, "MIOMAS: clínica (¿cuántos son asintomáticos y cuál es el síntoma más frecuente?) y DEGENERACIONES: la más frecuente, la del embarazo y la más rara.",
   "CLÍNICA: 50 % ASINTOMÁTICOS; lo más frecuente, la HEMORRAGIA. DEGENERACIONES: HIALINA la más frecuente; ROJA, típica del EMBARAZO; MALIGNA (sarcoma), muy rara.",
   ["También: dolor, compresión de vejiga o recto, anemia ferropénica", "Quística: se ve negra en la ecografía; cálcica: deja sombra", "Diagnóstico: ecografía (nódulo hipoecoico con Doppler periférico); histeroscopia en los submucosos"])
c2(D, T + " fallada", "MIOMA y EMBARAZO: ¿qué complicaciones da y cuál NO? Si es PREVIO (tapa el cérvix), ¿cómo termina el parto y se quita el mioma en ese momento? (MIR 24, 66)",
   "COMPLICACIONES: crece, DEGENERACIÓN ROJA, aborto, PARTO PRETÉRMINO, abruptio, malposición fetal. NO: leiomiosarcoma. MIOMA PREVIO: CESÁREA, y el mioma NO se quita (hemorragia incontrolable).",
   ["También: retención de placenta"], pista="Mioma previo = cesárea, y el mioma se queda.")
c2(D, T, "MIOMAS: ¿cuáles se tratan? ¿Qué 5 EXCEPCIONES se tratan aunque no den síntomas? (MIR 17, 162; 12, 149)",
   "REGLA: solo los SINTOMÁTICOS; el resto, ecografías. EXCEPCIONES: MUY GRANDE, CRECIMIENTO RÁPIDO, SUBMUCOSO con problemas de FERTILIDAD, ANEMIA importante, COMPRESIÓN importante.",
   [], img=["GC_T29_fig5_manejo_miomas.png"], mnemo="GRAnde, RÁpido, Fértil, Anemia, Compresión.")
c2(D, T, "MIOMAS, tratamiento MÉDICO: 1.ª y 2.ª opción hormonal, para qué sirven los agonistas de la GnRH y por qué solo 3-6 meses. ¿Qué fármaco se evita?",
   "1.ª: DIU DE LEVONORGESTREL (no si el mioma DEFORMA la cavidad). 2.ª: ACO. AGONISTAS GnRH: PUENTE a la cirugía, corrigen la anemia y reducen el mioma un 50 %; solo 3-6 MESES porque dan una MENOPAUSIA artificial. SE EVITA: ULIPRISTAL (fallo hepático).",
   ["Para el sangrado: ácido tranexámico o AINE", "Antagonistas GnRH (relugolix, linzagolix): hoy se usan más que los agonistas; con estrógeno añadido (add-back) protegen el hueso"])
c2(D, T, "MIOMAS, tratamiento QUIRÚRGICO: ¿qué operación en un SUBMUCOSO, en un INTRAMURAL o SUBSEROSO con deseo de hijos y con el deseo cumplido? ¿Y si no se puede operar? (MIR 24, 67)",
   "SUBMUCOSO (0-1-2): MIOMECTOMÍA HISTEROSCÓPICA. INTRAMURAL O SUBSEROSO con deseo de hijos: MIOMECTOMÍA LAPAROSCÓPICA o laparotómica. DESEO CUMPLIDO: HISTERECTOMÍA TOTAL SIMPLE. SIN CIRUGÍA: EMBOLIZACIÓN, RADIOFRECUENCIA o HIFU.",
   ["Radiofrecuencia: intramurales o tipo 2, ≤ 6 cm, hasta 3 miomas; hace efecto en 3-12 meses"], img=["GC_T29_fig5_manejo_miomas.png"])
case(D, T + " caso", "Caso (MIR 2024 #67, reescrita) · Mujer de 36 años, nuligesta, con sangrado entre reglas y reglas cada vez más abundantes. Hemograma y coagulación normales. Ecografía: nódulo hipoecoico de 28 mm con Doppler periférico, tipo 1 de la FIGO. ¿Actitud?",
   ["A) Descartar que el mioma sea la causa por su localización", "B) Probablemente es la causa: consulta de histeroscopias", "C) Probablemente es la causa: miomectomía laparoscópica", "D) RM preferente, análogo de la GnRH y revisión"],
   "B) HISTEROSCOPIA: mioma SUBMUCOSO (tipo 1) sintomático.",
   ["A) se descarta: el tipo 1 es el que más sangra", "C) se descarta: la laparoscopia es para los tipos 3 a 7", "D) se descarta: ya está localizado; retrasa el tratamiento"])
case(D, T + " caso", "Caso (MIR 2017 #162, reescrita) · Mujer de 44 años con dos hijos. Mioma intramural de 4 cm en una ecografía de revisión. Reglas regulares algo abundantes, sin coágulos, dolor ni anemia. ¿Qué recomiendas?",
   ["A) Repetir la ecografía en 6 meses", "B) Miomectomía", "C) Histerectomía conservando los ovarios", "D) Agonistas de la GnRH durante 6 meses"],
   "A) VIGILAR con ecografía: es asintomático.",
   ["B y C) se descartan: sin síntomas ni excepciones no se opera", "D) se descarta: son un puente a la cirugía, que aquí no toca"])
case(D, T + " sorpresa", "Sorpresa (MIR 2024 #64, ANULADA) · ¿En cuál de estas pacientes NO estaría indicada una histeroscopia diagnóstica?",
   ["A) Mujer de 32 años con ecografía normal, dismenorrea grave y esterilidad primaria", "B) Mujer de 70 años con metrorragia posmenopáusica de 1 mes", "C) Mujer de 45 años con hemorragia uterina anormal cíclica de 6 meses", "D) Mujer de 43 años con hemorragia acíclica y sospecha de mioma tipo 2 de la FIGO"],
   "A) Se sospecha ENDOMETRIOSIS: la histeroscopia no la diagnostica.",
   ["Se anuló porque decía «como primera línea» y la primera prueba en todas es la ECOGRAFÍA", "B y C) sí: hay que descartar hiperplasia o cáncer con biopsia", "D) sí: el tipo 2 es submucoso, se ve y se trata por histeroscopia"])
D, T = R + "B2 Polipo e hiperplasia endometrial", "GC_T29 B2"
c2(D, T + " fallada", "PÓLIPO ENDOMETRIAL: síntoma más frecuente, cómo se confirma y por qué se extirpan TODOS. (MIR 12, 150)",
   "SÍNTOMA: METRORRAGIA (aunque la mayoría no da síntomas). CONFIRMA: HISTEROSCOPIA. SE EXTIRPAN TODOS: el 0,5-5 % esconde CARCINOMA.",
   ["Pico hacia los 50 años; sésil o pediculado", "La ecografía da la sospecha"], img=["GC_T29_fig6_polipo_histeroscopia.png"])
c2(D, T + " fallada", "ENDOMETRIO: ¿por qué se dice «ESTRÓGENOS = GASOLINA, GESTÁGENOS = FRENO»? Di 5 factores que aumentan el riesgo de hiperplasia y cáncer y 3 que PROTEGEN. (MIR 21, 64)",
   "El estrógeno hace CRECER el endometrio y el gestágeno lo FRENA. AUMENTAN: OBESIDAD, SOP (anovulación), MENOPAUSIA TARDÍA, TAMOXIFENO, ESTRÓGENOS SOLOS. PROTEGEN: ACO, GESTÁGENOS (implante, DIU-LNG) y TABACO.",
   ["También aumentan: edad, nuliparidad, diabetes, menarquia precoz, síndrome de Lynch"], img=["GC_T29_mnemo_ENDOMETRICA.png"], mnemo="Una regla ENDOMETRICA.")
c2(D, T + " fallada", "HIPERPLASIA ENDOMETRIAL: riesgo de cáncer SIN atipias y CON atipias, y tratamiento de cada una (joven con deseo de hijos, deseo cumplido, con atipias).",
   "SIN ATIPIAS: 1-2 % acaba en cáncer. JOVEN: GESTÁGENOS a dosis altas 6 MESES o DIU DE LEVONORGESTREL. DESEO CUMPLIDO: histerectomía + doble anexectomía. CON ATIPIAS: hasta el 40 % YA TIENE un carcinoma → HISTERECTOMÍA TOTAL + DOBLE ANEXECTOMÍA.",
   ["Es el principal precursor del adenocarcinoma de endometrio"], pista="Atipias = útero fuera. Sin atipias + quiere hijos = gestágenos.")
c2(D, T + " fallada", "GROSOR ENDOMETRIAL a partir del cual se BIOPSIA: posmenopáusica QUE SANGRA y premenopáusica ASINTOMÁTICA. (MIR 22, 73)",
   "POSMENOPÁUSICA QUE SANGRA: > 4 MM. PREMENOPÁUSICA ASINTOMÁTICA: > 14 MM.", [], mnemo="La que sangra sin regla, 4; la que tiene regla y no sangra, 14.")
c2(D, T + " fallada", "GROSOR ENDOMETRIAL para biopsiar: posmenopáusica ASINTOMÁTICA sin y con factores de riesgo. ¿Y la premenopáusica SINTOMÁTICA?",
   "POSMENOPÁUSICA ASINTOMÁTICA: sin factores > 11 MM; con factores > 5 MM. PREMENOPÁUSICA SINTOMÁTICA: SIEMPRE si tiene ≥ 45 AÑOS, o < 45 con factores de riesgo.", [], recuerda="factores de riesgo: obesidad, SOP, tamoxifeno, Lynch.")
c2(D, T + " fallada", "BIOPSIA DE ENDOMETRIO: ¿cuándo HISTEROSCOPIA y cuándo cánula de CORNIER? Si el enunciado dice «la más EFICIENTE», ¿qué marcas? (MIR 17, 163; 19, 166)",
   "POSMENOPÁUSICA: HISTEROSCOPIA con biopsia dirigida (patrón oro). PREMENOPÁUSICA con ecografía normal: CORNIER; histeroscopia si no es valorable o sigue sangrando. «MÁS EFICIENTE»: ECOGRAFÍA + CORNIER.",
   ["Cornier = aspiración en consulta, barata y rápida"])
case(D, T + " caso fallada", "Caso (MIR 2022 #73, reescrita) · Mujer de 52 años, menopáusica desde hace año y medio, con manchado de 2 semanas. Endometrio de 7 mm. Señala la correcta:",
   ["A) El endometrio está engrosado y, por la clínica, se toma biopsia con cánula de Cornier", "B) No está engrosado: ácido tranexámico y seguimiento", "C) Histeroscopia diagnóstica sin necesidad de biopsia", "D) No está engrosado, pero por la metrorragia se hace biopsia"],
   "A) ENGROSADO → BIOPSIA: posmenopáusica que sangra, corte > 4 MM.",
   ["Paso a paso: sin regla + sangra → corte 4 mm → 7 > 4 → biopsia", "B y D) se descartan (tu duda): 7 mm SÍ es engrosado", "C) se descarta: sin biopsia no hay diagnóstico"])
case(D, T + " caso fallada", "Caso (MIR 2021 #64, reescrita) · ¿Cuál es un factor PROTECTOR frente al cáncer de endometrio?",
   ["A) Menopausia tardía", "B) Implante de etonorgestrel", "C) Síndrome de ovario poliquístico", "D) Endometriosis ovárica"],
   "B) IMPLANTE DE ETONORGESTREL: es un GESTÁGENO, el freno.",
   ["A) se descarta (la que marcaste): más años de estrógeno", "C) se descarta: no ovula, estrógeno sin progesterona", "D) se descarta: no influye en el endometrio"])
case(D, T + " caso fallada", "Caso · Mujer de 34 años con SOP y obesidad, ciclos irregulares y reglas abundantes. Biopsia: hiperplasia SIN atipias. Desea embarazo. ¿Tratamiento?",
   ["A) Histerectomía con doble anexectomía", "B) Gestágenos a dosis altas 6 meses o DIU de levonorgestrel", "C) Estrógenos solos para regular el ciclo", "D) Observación sin tratamiento"],
   "B) GESTÁGENOS 6 meses o DIU-LNG.",
   ["Paso a paso: sin atipias + quiere hijos → conservar el útero → poner el FRENO", "C) se descarta (la que marcaste): es echar más gasolina", "A) se descarta: perdería la fertilidad", "D) se descarta: puede progresar"])
case(D, T + " caso fallada", "Caso · Mujer de 57 años, posmenopáusica, con metrorragia. Biopsia: hiperplasia CON atipias. ¿Actitud?",
   ["A) Gestágenos 6 meses y nueva biopsia", "B) DIU de levonorgestrel", "C) Histerectomía total con doble anexectomía", "D) Legrado y seguimiento anual"],
   "C) HISTERECTOMÍA TOTAL + DOBLE ANEXECTOMÍA.",
   ["Paso a paso: atipias → hasta el 40 % ya esconde un cáncer → útero fuera", "B) se descarta (la que marcaste): solo sin atipias y con deseo de hijos", "A y D) se descartan: dejarían un posible cáncer"])
case(D, T + " caso fallada", "Caso · Mujer de 47 años en tratamiento con TAMOXIFENO por cáncer de mama. Metrorragia y endometrio de 12 mm. ¿Actitud?",
   ["A) Efecto normal del tamoxifeno: solo vigilar", "B) Cambiar a raloxifeno sin más estudios", "C) Estudio endometrial con histeroscopia y biopsia", "D) Añadir estrógenos para estabilizar el endometrio"],
   "C) HISTEROSCOPIA + BIOPSIA.",
   ["Paso a paso: tamoxifeno = ESTRÓGENO en el endometrio (y freno en la mama) → sangra y está grueso → descartar cáncer", "D) se descarta (tu duda): más gasolina", "A y B) se descartan: nunca sin biopsia"], recuerda="el raloxifeno y los inhibidores de la aromatasa no aumentan el riesgo.")
D, T = R + "B3 Carcinoma de endometrio", "GC_T29 B3"
c2(D, T + " fallada", "Detección rápida · CÁNCER DE ENDOMETRIO: ¿cómo se PRESENTA en la posmenopáusica y en la premenopáusica? ¿A qué edad y qué lugar ocupa entre los ginecológicos?",
   "POSMENOPÁUSICA: METRORRAGIA «en agua de lavar carne». PREMENOPÁUSICA: sangrado ENTRE REGLAS y reglas abundantes. EDAD: > 50 años, pico a los 70. LUGAR: el más frecuente tras el de mama.",
   ["Síndrome de Lynch: riesgo del 40-60 %, entre los 40 y 50 años"])
c2(D, T + " fallada", "CÁNCER DE ENDOMETRIO: orden del DIAGNÓSTICO ante un sangrado posmenopáusico y pruebas de EXTENSIÓN. ¿Por qué el estadio es QUIRÚRGICO? (MIR 18, 96; 13, 149; 11, 171)",
   "1.º ECOGRAFÍA TRANSVAGINAL. 2.º BIOPSIA si > 4 MM. 3.º EXTENSIÓN: RM PÉLVICA + TAC toracoabdominopélvico. ESTADIO QUIRÚRGICO: solo con la PIEZA al microscopio se ve la invasión del miometrio, cérvix, anejos y ganglios; la RM solo aproxima.",
   [], trampa="La biopsia NUNCA va antes de la ecografía.")
c2(D, T, "CÁNCER DE ENDOMETRIO, tipos histológicos: ¿cuáles son NO AGRESIVOS y cuáles AGRESIVOS? Si el enunciado no dice el tipo, ¿cuál asumes?",
   "NO AGRESIVOS: ENDOMETRIOIDE G1 y G2 (60 %), ligados a ESTRÓGENOS e hiperplasia. AGRESIVOS: endometrioide G3, SEROSO, CÉLULAS CLARAS, CARCINOSARCOMA. SI NO LO DICE: endometrioide de BAJO GRADO.", [], img=["GC_T29_recuerda_endometrioide.png"])
c2(D, T + " fallada", "CÁNCER DE ENDOMETRIO, los 4 subtipos MOLECULARES: pronóstico de cada uno, cuál obliga a descartar LYNCH y cuál responde a la inmunoterapia. ¿Para qué sirve? (MIR 25, 63)",
   "POLE MUTADO: BUENO. NSMP: intermedio, el más FRECUENTE. MSI/MMRd: intermedio-malo → descartar LYNCH; responde a INMUNOTERAPIA. p53 MUTADO: MALO. SIRVE: decide la ADYUVANCIA de forma independiente.",
   ["POLE baja el estadio a IA; p53 con invasión del miometrio lo sube a IIC"], img=["GC_T29_tabla2_molecular_endometrio.png"], mnemo="POLE = POLo bueno; p53 = peor.")
c2(D, T, "CÁNCER DE ENDOMETRIO, estadio I (FIGO 2023): ¿qué define el IA, el IB y el IC?",
   "IA: endometrioide de bajo grado, miometrio < 50 %, ILV negativa. IB: no agresivo, miometrio ≥ 50 %. IC: tipo AGRESIVO limitado a un PÓLIPO o al endometrio.",
   ["IA1: solo endometrio o pólipo; IA2: miometrio < 50 %; IA3: útero y ovario"], img=["GC_T29_tabla1_FIGO2023_endometrio.png"])
c2(D, T, "CÁNCER DE ENDOMETRIO (FIGO 2023): ¿qué define el estadio II, el III y el IV?",
   "II: ESTROMA CERVICAL (IIA), ILV POSITIVA (IIB) o tipo AGRESIVO con invasión del miometrio (IIC). III: serosa o ANEJOS (IIIA), vagina o parametrios (IIIB), GANGLIOS (IIIC). IV: mucosa de VEJIGA o INTESTINO (IVA), metástasis (IVB-C).",
   ["IIIC1: ganglios pélvicos; IIIC2: paraaórticos"], img=["GC_T29_tabla1_FIGO2023_endometrio.png"])
c2(D, T, "CÁNCER DE ENDOMETRIO, TRATAMIENTO: endometrioide G1-2 IA-IB, estadio II, tipos agresivos y estadios III-IV. ¿Cuándo gestágenos?",
   "IA-IB G1-2 sin ILV: HISTERECTOMÍA TOTAL + DOBLE ANEXECTOMÍA + GANGLIO CENTINELA, SIN adyuvancia. II: + LINFADENECTOMÍA + BRAQUITERAPIA ± RT ± QT. AGRESIVOS: además OMENTECTOMÍA. III-IV: CITORREDUCCIÓN + RT + QT. GESTÁGENOS: IA1 con deseo de hijos, o inoperable.",
   ["Quimioterapia: platino + taxanos"])
c2(D, T, "CÁNCER DE ENDOMETRIO: ¿qué factores empeoran el PRONÓSTICO? ¿Las CÉLULAS TUMORALES AISLADAS en un ganglio cuentan como afectación ganglionar?",
   "EMPEORAN: > 60 AÑOS, estadio ≥ IB, NO ENDOMETRIOIDE, G3, invasión del MIOMETRIO, ILV y GANGLIOS. CÉLULAS TUMORALES AISLADAS: NO cuentan.", [], trampa="El MIR 2025 #63 las puso de distractor frente al perfil molecular.")
case(D, T + " caso fallada", "Caso (MIR 2019 #166, reescrita) · Mujer obesa de 68 años con un episodio de metrorragia. ¿Cuál es la prueba más EFICIENTE y precisa?",
   ["A) Ecografía transvaginal y toma de endometrio", "B) Ecografía abdominal completa", "C) Histeroscopia bajo sedación y biopsia según hallazgos", "D) Especuloscopia y citología cervical"],
   "A) ECOGRAFÍA TRANSVAGINAL + TOMA DE ENDOMETRIO (Cornier).",
   ["La palabra clave es EFICIENTE: barata, rápida y en consulta", "C) se descarta (la que marcaste): es el patrón oro, pero más cara e invasiva", "B) se descarta: ve mal el endometrio", "D) se descarta: estudia el cuello, no el endometrio"])
case(D, T + " caso fallada", "Caso (MIR 2025 #63, reescrita) · Cáncer de endometrio operado. ¿Qué característica condiciona de forma crucial e independiente la elección del tratamiento ADYUVANTE?",
   ["A) Tamaño tumoral", "B) Perfil molecular del tumor", "C) Células tumorales aisladas en los ganglios", "D) Presencia de metrorragia"],
   "B) PERFIL MOLECULAR: POLE, MSI, NSMP o p53.",
   ["C) se descarta (la que marcaste): las células aisladas NO cuentan como ganglio afectado", "A) se descarta: importa la invasión del miometrio, no el tamaño", "D) se descarta: es un síntoma"])
case(D, T + " caso", "Caso · Mujer de 42 años con cáncer de endometrio. Padre con cáncer de colon a los 45 años. La IHQ muestra falta de expresión de MLH1 y PMS2. ¿Qué hay que descartar?",
   ["A) Síndrome de Peutz-Jeghers", "B) Síndrome de Lynch", "C) Mutación de BRCA1", "D) Poliposis adenomatosa familiar"],
   "B) SÍNDROME DE LYNCH: fallan las proteínas REPARADORAS del ADN.",
   ["A) se descarta: pólipos hamartomatosos y manchas en los labios", "C) se descarta: mama y ovario", "D) se descarta: cientos de pólipos, gen APC"], recuerda="Lynch: MLH1, MSH2, MSH6, PMS2; colon + endometrio en gente joven.")
for k in (1, 2, 3):
    pass
save('/home/claude/mir-estudio/deudas/hechas_2026-12-18/cards_GC_T29.json'); print(len(cards))
