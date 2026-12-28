# -*- coding: utf-8 -*-
import sys,re,os; RAIZ='/home/claude/mir-estudio'; sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
from anotar import anotar
from PIL import Image
M=RAIZ+'/media/'
i=Image.open(M+'GC_T30_MIR2021_15_TC.png').convert('RGB')
if i.width>2000: i.crop((560,0,1568,1248)).save(M+'GC_T30_MIR2021_15_TC.png')
anotar(M+'GC_T30_MIR2021_15_TC.png',M+'GC_T30_MIR2021_15_TC_anotada.png',[(1,'#dc2626',(690,770),(560,720),'MASA redonda en la pelvis, gris oscuro como la GRASA de la piel'),(2,'#2563eb',(230,560),(355,650),'CALCIO en la pared, blanco como el hueso (un «diente»)'),(3,'#16a34a',(120,880),(432,768),'Dentro, una bolita: suele ser PELO y sebo')])
lib2.AUTO.update({"ETG":"enfermedad trofoblástica gestacional","NTG":"neoplasia trofoblástica gestacional","hCG":"hormona del embarazo","TSH":"hormona que estimula el tiroides","FSH":"hormona foliculoestimulante","LH":"hormona luteinizante","AFP":"alfafetoproteína","CA 125":"marcador en sangre de los tumores epiteliales de ovario","CA 19.9":"marcador en sangre, más típico del mucinoso","CEA":"antígeno carcinoembrionario, más típico del mucinoso","HE4":"marcador en sangre, más típico del seroso","STIC":"carcinoma seroso intraepitelial de la trompa","TC":"tomografía computarizada","BRCA":"gen que, mutado, da cáncer de mama y ovario hereditario","THS":"terapia hormonal sustitutiva"})
G="MIR::Ginecologia::";RS=" reserva suspender_claude"
D=G+"(Top 04) T5 Hemorragias del primer trimestre::B3 Mola hidatiforme";T="GC_T5 B3 deuda"
c2(D,T+" fallo","Mola con QUISTES grandes en los dos ovarios (tecaluteínicos): ¿por qué salen y qué haces con ellos?","Salen por la hCG altísima, que actúa como FSH y LH. NADA: DESAPARECEN SOLOS al vaciar el útero.",
 ["Es lo que fallaste el 22 de noviembre","La causa es la mola: al quitarla baja la hCG y los quistes se deshacen solos","NO se operan, salvo complicación (por ejemplo, una torsión)"],
 pista="Mola + ovarios enormes → trata la MOLA, no los ovarios.")
c2(D,T+" fallo repe","¿Por qué una MOLA puede dar HIPERTIROIDISMO, y qué otros 4 datos clínicos la hacen sospechar?","Porque la hCG se PARECE a la TSH y estimula el tiroides.",
 ["Hemorragia INDOLORA en «pellejos de uva» (42 %)","Útero MAYOR que la amenorrea (25 %)","Hiperémesis (13 %) y anemia (13 %)","PREECLAMPSIA en el PRIMER trimestre (1-3 %)","Hipertiroidismo en la analítica 15 %; con síntomas, solo 2 %","Dato de la profesora: tener una enfermedad del tiroides NO favorece la mola"],
 mnemo="De Claude: en la mola todo es A LO GRANDE: hCG, útero, ovarios y vómitos.",pista="Preeclampsia ANTES de la semana 20 → piensa en una MOLA.")
c2(D,T+" fallo repe","Mola COMPLETA y PARCIAL: ¿cuál es más FRECUENTE, cuál tiene EMBRIÓN y cuál maligniza más?","PARCIAL: más FRECUENTE y con EMBRIÓN, que muere pronto. COMPLETA: SIN embrión y MALIGNIZA más.",
 ["La completa tampoco tiene vasos en las vellosidades","Las molas son la forma más frecuente de ETG; de ellas, la parcial es la primera","Dato de la profesora: si ves FETO, es parcial; si no, decide el CARIOTIPO"],img=["GC_T5_fig4_clasificacion_ETG.png"],
 trampa="«La completa es la más frecuente» → falso: es la más PELIGROSA.")
c2(D,T+" duda repe","¿Qué CARIOTIPO tienen la mola completa y la parcial, y cómo se forman? (MIR 2013 #156)","COMPLETA: 46 XX, TODO paterno. PARCIAL: TRIPLOIDE, 69.",
 ["Completa: óvulo VACÍO + 1 espermatozoide 23X que se DUPLICA (a veces, 2 espermatozoides)","Parcial: óvulo NORMAL + 2 espermatozoides (69 XXX, XXY o XYY); o un gameto con dotación doble","Por qué la completa no tiene embrión: falta todo el material de la madre"],
 mnemo="De Claude: COMPLETA = COMPLETAmente del padre. PARCIAL = participan los dos, y sobra uno (69).")
c2(D,T+" fallo repe","MOLA hidatiforme: ¿cuál es el tratamiento de ELECCIÓN, cuál es la alternativa y qué NO se da de entrada?","LEGRADO POR ASPIRACIÓN. Alternativa: HISTERECTOMÍA si > 40 años y sin deseo de hijos. NO se da quimioterapia.",
 ["Te faltaron la histerectomía y que NO lleva quimioterapia","Por qué aspirar y no raspar: esas células se diseminan con facilidad","Antes: hormonas tiroideas y RADIOGRAFÍA DE TÓRAX (el pulmón es el sitio más frecuente de metástasis)","Quimioterapia (metotrexato): solo si después aparece una NTG"],img=["GC_T5_mnemo_tto_mola.png"],
 mnemo="Del manual: «MOLo porque soy aLEGRe y cuento cHISTEs» → LEGRado e HISTErectomía.")
c2(D,T+" imagen repe","¿Qué ves en esta ecografía de una embarazada de 10 semanas con sangrado y la hCG muy alta?","Imagen en COPOS DE NIEVE (o tormenta de nieve): MOLA hidatiforme.",
 ["Muchas vesículas negras de distinto tamaño, SIN saco ni embrión","Las vesículas son vellosidades llenas de agua (degeneración hidrópica)","Otros nombres: racimo de uvas; la profesora lo llama también «panal de abeja»","Suele haber hCG > 100.000 y quistes en los dos ovarios"],fimg=["GC_T5_eco_MIR2020_9_sinpie.png"],img=["GC_T5_eco_MIR2020_9_anotada.png"])
c2(D,T+" repe","Tras evacuar una MOLA: ¿cómo es el SEGUIMIENTO y por qué hay que poner ANTICONCEPCIÓN? (MIR 2017 #233 y MIR 2016 #158)","hCG SEMANAL hasta 3 negativas seguidas; después MENSUAL: 6 meses la PARCIAL y 12 la COMPLETA.",
 ["Anticoncepción: un embarazo nuevo sube la hCG y ya no sabrías si es la mola","Si sigue negativa, está curada y puede quedarse embarazada","Si la hCG se queda en MESETA 3 semanas o SUBE 2 → NTG: ver el subdeck B4"],
 mnemo="De Claude: PARCIAL = la mitad del año (6). COMPLETA = el año COMPLETO (12).")
c2(D,T+RS,"¿Qué es la enfermedad trofoblástica gestacional, qué la favorece y cómo EVOLUCIONA la mola?","HIPERPLASIA del trofoblasto + hCG muy alta. El 80 % cura; el 15 % pasa a tumor NO metastásico y el 5 % a METASTÁSICO.",
 ["Factores: edad < 15 o > 40 años, abortos previos y una mola previa","Frecuencia: 1 de cada 1.200-1.500 embarazos","Cura más del 90 %, incluso con metástasis, si se maneja bien","En la mola, además: edema de las vellosidades (degeneración hidrópica)"],img=["GC_T5_fig5_mola_copos_nieve.png"])
c2(D,T+RS+" repe","DETECCIÓN RÁPIDA · Embarazada de 9 semanas con vómitos intensos, útero como de 14 semanas y sangrado sin dolor. ¿Qué es, qué ves y qué haces?","MOLA. Ecografía en COPOS DE NIEVE + hCG > 100.000. LEGRADO POR ASPIRACIÓN.",
 ["Amenaza de aborto: hay embrión con latido y el útero es normal","Ectópico: hay DOLOR, el útero está vacío y es pequeño","Gestación gemelar: también útero grande y vómitos, pero con dos embriones"],img=["GC_T5_tabla2_hemorragias_1T.png"])
# ===== OVARIO
D=G+"(Top 06) T30 Cancer de ovario::B1 Factores de riesgo y tipos";T="GC_T30 B1 deuda"
c2(D,T+" fallo repe","CÁNCER DE OVARIO: ¿cuál es el más FRECUENTE, de qué grupo es y DÓNDE nace casi siempre? (MIR 2024 #197)","CARCINOMA SEROSO (cistoadenocarcinoma), del grupo EPITELIAL. Nace en las FIMBRIAS de la TROMPA.",
 ["Tu fallo de noviembre: coriocarcinoma, que es germinal y muy RARO","Epiteliales: 75 % de todos los tumores de ovario y 90 % de los malignos","Alto grado: viene de una lesión de la trompa llamada STIC. Bajo grado: de la endosalpingiosis","Suele ser BILATERAL y maligniza 3 veces más que el mucinoso","Por eso quitar las trompas (salpingectomía) ayuda a prevenirlo; con BRCA mutado se quitan trompas Y ovarios"],img=["GC_T30_fig1_seroso.png"],
 pista="«Seroso de alto grado» → FIMBRIAS de la trompa.")
c2(D,T+" fallo repe","Tumores GERMINALES del ovario: ¿cuál es el más FRECUENTE y cuál el MALIGNO más frecuente? (MIR 2010 #163)","El más frecuente: TERATOMA QUÍSTICO BENIGNO. El maligno: DISGERMINOMA.",
 ["Tu fallo: dijiste seno endodérmico como el maligno más frecuente","Disgerminoma: mujer JOVEN; es el equivalente del seminoma; RADIOSENSIBLE","Se opera; la quimioterapia va sustituyendo a la radioterapia porque conserva la fertilidad","Los germinales son el 75 % de los tumores de ovario en menores de 20 años"],
 mnemo="De la profesora: «DISGERMIMORRIS» → el disgerminoma aparece en el síndrome de MORRIS (testículos dentro del abdomen).")
c2(D,T+" fallo","¿En qué 3 tumores aparecen los CUERPOS DE PSAMOMA y qué son?","PAPILAR de tiroides, SEROSO de ovario y MENINGIOMA. Son bolitas de CALCIO en capas.",
 ["La dejaste en blanco en noviembre","En el seroso de ovario son signo de BUEN pronóstico"],
 mnemo="Del manual: PSaMoma → Papilar de tiroides, Seroso de ovario, Meningioma.")
c2(D,T+" fallo repe","CÁNCER DE OVARIO: ¿qué lo FAVORECE y qué PROTEGE? (MIR 2015 #158)","Favorece OVULAR MUCHO y la genética. Protege TODO lo que deja de ovular.",
 ["Por qué: cada ovulación deja una cicatriz en el ovario (teoría de la ovulación incesante)","Favorecen: no tener hijos, BRCA 1 y 2, síndrome de Lynch II (colon + endometrio + ovario), asbesto y talco","Protegen: varios hijos, lactancia, ANTICONCEPTIVOS ORALES, ligadura de trompas, histerectomía y quitar los ovarios","Edad de máxima frecuencia: 65-80 años. Es el cáncer ginecológico que más MATA"],
 trampa="«Los anticonceptivos orales aumentan el cáncer de ovario» → falso: PROTEGEN.")
c2(D,T+" duda repe","Tumor de ovario y MARCADOR en sangre: ¿cuál sube en los EPITELIALES, en el SENO ENDODÉRMICO y en el CORIOCARCINOMA?","EPITELIALES: CA 125. SENO ENDODÉRMICO: AFP. CORIOCARCINOMA: hCG.",
 ["Seroso: además HE4. Mucinoso: además CA 19.9 y CEA (dato de la profesora)","Carcinoma embrionario: AFP y hCG","Seno endodérmico: muy maligno; al microscopio, cuerpos de SCHILLER-DUVAL, que parecen glomérulos","Mujer JOVEN con masa de ovario → pide siempre AFP y hCG"],
 pista="Schiller-Duval + AFP alta → SENO ENDODÉRMICO.")
case(D,T+" caso imagen sorpresa","Caso (MIR 2021 #15, reescrita, con imagen) · Mujer de 51 años con dolor continuo en el hipogastrio y la fosa ilíaca derecha desde hace 20 días. PCR 6 mg/l (normal 0-5). La ecografía es dudosa y se hace esta TC. ¿Cuál es el diagnóstico?",
 ["A) Absceso pélvico por una apendicitis","B) Cálculo en el uréter derecho con urinoma","C) Tumor desmoide del mesenterio","D) Teratoma maduro de ovario"],"D) TERATOMA MADURO (quístico benigno).",
 ["Paso 1: mira el COLOR de la masa: es igual que la GRASA de debajo de la piel","Paso 2: en la pared hay CALCIO, blanco como el hueso (a veces un diente)","Paso 3: grasa + calcio en una masa de ovario = teratoma. Nace de 2-3 capas del embrión: piel, pelo, dientes","A) se descarta: el pus es más gris que la grasa, y habría fiebre y PCR muy alta","B) se descarta: la orina se ve gris como el agua, no como la grasa","C) se descarta: es un tumor sólido, sin grasa ni dientes"],fimg=["GC_T30_MIR2021_15_TC.png"],img=["GC_T30_MIR2021_15_TC_anotada.png"],
 pista="GRASA + DIENTE en el ovario → TERATOMA.",siglas=[("PCR","proteína C reactiva, sube con la inflamación")])
c2(D,T+" repe","Tumor de los CORDONES SEXUALES: ¿qué hormona fabrica el de la GRANULOSA, qué signos da y qué hay que mirar además del ovario?","ESTRÓGENOS. Pubertad precoz o sangrado. Hay que biopsiar el ENDOMETRIO.",
 ["Por qué: tanto estrógeno hace crecer el endometrio (hiperplasia) y puede dar cáncer","Al microscopio: cuerpos de CALL-EXNER (rosetas)","Teca: benigno; estrógenos y andrógenos según el manual (la profesora destaca los andrógenos)","Androblastoma (Sertoli-Leydig): ANDRÓGENOS → vello, voz grave, clítoris grande"],
 pista="Niña con pubertad precoz + masa de ovario → GRANULOSA.")
# reserva
c2(D,T+RS,"Síndrome de MEIGS y tumor de KRUKENBERG: ¿qué es cada uno?","MEIGS: FIBROMA de ovario + ASCITIS + líquido en la PLEURA. KRUKENBERG: METÁSTASIS digestiva en los DOS ovarios.",
 ["Meigs: el tumor es BENIGNO; aparece en el 1 % de los fibromas (ascitis sola, en el 40 %)","Krukenberg: células en ANILLO DE SELLO; suele venir del estómago","Las metástasis son el 10 % de los tumores de ovario"],
 trampa="Ascitis + derrame pleural NO siempre es cáncer avanzado: el Meigs es benigno.")
c2(D,T+RS,"Tumor MUCINOSO de ovario: ¿cómo es y qué pasa si se ROMPE?","Quiste GRANDE con muchas cámaras, de UN solo lado y casi siempre BENIGNO. Si se rompe: PSEUDOMIXOMA PERITONEAL.",
 ["Pseudomixoma: la barriga se llena de moco con implantes","Frente al seroso: contenido espeso (moco) en vez de líquido, y maligniza 3 veces menos","Es el 25 % de los epiteliales"],img=["GC_T30_fig2_mucinoso.png"])
c2(D,T+RS+" repe","Mujer con ENDOMETRIOSIS: ¿qué 2 tumores de ovario se le asocian y qué tratamiento tienen prohibido?","CÉLULAS CLARAS (el maligno más frecuente con endometriosis) y ENDOMETRIOIDE. Prohibida la TERAPIA HORMONAL SUSTITUTIVA.",
 ["Por qué: dependen de los estrógenos","El endometrioide va con un cáncer de ENDOMETRIO a la vez en el 30 % de los casos","Células claras: 5 % de los epiteliales"])
c2(D,T+RS,"¿Qué tienen de particular el tumor de BRENNER, los BORDERLINE, el TERATOMA INMADURO, el ESTRUMA y el GONADOBLASTOMA?","BRENNER: parece VEJIGA. BORDERLINE: a medio camino. INMADURO: MALIGNO. ESTRUMA: hormona TIROIDEA. GONADOBLASTOMA: cromosoma Y.",
 ["Brenner: menos del 1 %, casi siempre benigno, epitelio como el urotelio","Borderline: serosos o mucinosos, entre benigno y maligno","Teratoma inmaduro (MIR 2016 #31): tejidos embrionarios, sobre todo neural y cartílago","Estruma: teratoma que fabrica T3 y T4 → hipertiroidismo","Gonadoblastoma: gónadas mal formadas con cromosoma Y (síndrome de Swyer)"])
save(RAIZ+'/deudas/cards_GC_T5B3_T30B1.json')
print(len(cards),'activas',len([c for c in cards if 'reserva' not in c[2]]),{d:len([c for c in cards if c[3]==d]) for d in {c[3] for c in cards}})
for c in cards:
    for i in re.findall('src="([^"]+)"',c[0]+c[1]):
        if not os.path.exists(M+i): print('FALTA',i)
