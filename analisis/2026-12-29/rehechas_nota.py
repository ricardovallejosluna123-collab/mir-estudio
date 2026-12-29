# -*- coding: utf-8 -*-
"""Auditoría 29 dic: las 7 tarjetas con nota que necesitan rehacerse a mano. SOLO prepara: rehechas.json. No toca Anki."""
import sys,json,os,re;R='/home/claude/mir-estudio';sys.path[:0]=[R+'/herramientas','/home/claude']
from esquemas import *
from anotar import anotar
M=R+'/media/'
from PIL import Image
if '--dibuja' in sys.argv:
    for n in('CD_T11_fig6_eco_amiloidosis','CD_T13_fig2_CIA_eco'):
        i=Image.open(M+n+'.png').convert('RGB');i.resize((i.width*2,i.height*2),Image.LANCZOS).save('/tmp/'+n+'.png')
    k=2;P1=lambda x,y:(x*k,y*k)
    anotar('/tmp/CD_T11_fig6_eco_amiloidosis.png',M+'CD_T11_fig6_eco_amiloidosis_anotada.png',[(1,'#dc2626',P1(520,60),P1(400,215),'TABIQUE muy grueso, con puntitos brillantes'),(2,'#2563eb',P1(610,420),P1(420,370),'CAVIDAD del ventrículo izquierdo: pequeña'),(3,'#dc2626',P1(600,640),P1(420,500),'PARED POSTERIOR, también muy gruesa'),(4,'#16a34a',P1(90,680),P1(285,562),'Banda NEGRA fina = DERRAME pericárdico')])
    anotar('/tmp/CD_T13_fig2_CIA_eco.png',M+'CD_T13_fig2_CIA_eco_anotada.png',[(1,'#dc2626',P1(420,370),P1(338,255),'MOSAICO azul, rojo y amarillo = sangre con turbulencia'),(2,'#2563eb',P1(560,130),P1(400,232),'Línea blanca = TABIQUE entre las dos aurículas')])
    H=['','Dato llave','Diagnóstico','Tratamiento']
    tabla('DG_T30_resumen_a_adenoma','ADENOMA de colon',H,[['ADENOMA','**Velloso, > 1 cm, displasia de alto grado, ≥ 5 pólipos** = más riesgo','Colonoscopia + biopsia','**Polipectomía**. Si invade la SUBMUCOSA con mal pronóstico: colectomía']])
    tabla('DG_T30_resumen_b_PAF_Lynch','Los 2 HEREDITARIOS: PAF y LYNCH',H,[['PAF','Gen **APC**, **> 100 adenomas**, manchas en la retina','Colonoscopia desde los **10-15 años**','Cirugía antes de los **25**'],['LYNCH','Genes reparadores (**MMR**), colon **DERECHO**, **endometrio**','Buscar MSI en todo cáncer de colon → estudio genético','Colonoscopia desde los **20-25**, cada 1-2 años']])
    tabla('DG_T30_resumen_c_derecho_izquierdo','Cáncer de COLON: derecho o izquierdo',['','Cómo crece','Cómo avisa','Cirugía'],[['DERECHO','Hacia dentro (vegetante)','**ANEMIA** ferropénica, sin más síntomas','Hemicolectomía derecha'],['IZQUIERDO','Como un anillo (estenosante)','**RECTORRAGIA**, cambio del ritmo, **OBSTRUCCIÓN**','Hemicolectomía izquierda o sigmoidectomía']])
    dibuja()
import lib2;from lib2 import c2,case,cards
lib2.AUTO.update({"VI":"ventrículo izquierdo","ECG":"electrocardiograma","CCR":"cáncer colorrectal","TTR":"transtirretina, proteína que fabrica el hígado"})
X=[] # (nid|None, id de origen)
def r(o,nuevo=False): X.append((o,nuevo))
# 1 SIADH
c2('x','x',"Caso · Varón fumador con una masa pulmonar CENTRAL y confusión. Sodio 118 mEq/l (normal 135-145), osmolalidad del plasma BAJA y osmolalidad de la orina ALTA. ¿Qué tipo de tumor es y qué síndrome tiene?","CÁNCER MICROCÍTICO con SIADH: el tumor fabrica ADH y el cuerpo retiene AGUA.",
 ["1.º Fumador + masa CENTRAL → microcítico o epidermoide","2.º Sodio muy bajo + confusión → el cerebro se hincha de agua","3.º Sangre diluida pero orina CONCENTRADA → hay ADH de más: el riñón guarda agua cuando debería tirarla = SIADH","4.º El que fabrica ADH es el MICROCÍTICO. El EPIDERMOIDE fabrica PTHrp y da CALCIO alto","Tratamiento: restringir AGUA; con síntomas graves (confusión, convulsiones), suero salino HIPERTÓNICO al 3 %","No subir el sodio más de 8-10 mEq/l en 24 horas: daña el cerebro (mielinólisis)","Y tratar el tumor con quimioterapia"],pista="Sodio bajo + masa central = microcítico. Calcio alto + masa central = epidermoide.",siglas=[("SIADH","síndrome de secreción inadecuada de ADH"),("ADH","hormona antidiurética: ordena al riñón guardar agua"),("PTHrp","proteína parecida a la hormona que sube el calcio")]);r(1792168441512)
# 2 amiloidosis -> 3
c2('x','x',"AMILOIDOSIS CARDIACA de tipo AL: ¿qué 3 datos FUERA del corazón la delatan, y qué es la equimosis «en mapache»?","LENGUA GRANDE (macroglosia), OJOS «EN MAPACHE» y riñón con PROTEINURIA.",
 ["EN MAPACHE: moretones alrededor de los DOS ojos, como el antifaz del animal, sin haberse golpeado","Por qué: el amiloide se mete en los vasos pequeños y se rompen con nada (al toser o frotarse)","MACROGLOSIA: la lengua crece porque se llena de amiloide; se ven las marcas de los dientes","Riñón: proteinuria e insuficiencia renal","AL = cadenas ligeras, de las células plasmáticas (la familia del mieloma)"],pista="Lengua grande + ojos morados sin golpe = AL.",siglas=[("AL","amiloidosis de cadenas ligeras")]);r(1796265204899)
c2('x','x',"AMILOIDOSIS CARDIACA por TRANSTIRRETINA (TTR): ¿qué datos fuera del corazón la delatan?","SORDERA, TÚNEL DEL CARPO en las DOS manos, CANAL LUMBAR estrecho y rotura del BÍCEPS.",
 ["También depósitos en el vítreo (la gelatina del ojo)","Por qué: se deposita en tendones y ligamentos, y aprieta los nervios","Típico: varón mayor con disnea, operado hace años de los dos túneles del carpo"],pista="Hombre mayor, sordo y operado de las dos muñecas = transtirretina.");r(1796265204899,True)
c2('x','x',"AMILOIDOSIS CARDIACA: ¿qué 3 cosas ves en el ECOCARDIOGRAMA (imagen) y por qué el ECG «no cuadra»?","PAREDES GRUESAS + MOTEADO BRILLANTE + DERRAME pericárdico. El ECG tiene BAJO VOLTAJE.",
 ["Cómo leerla: [1] y [3] son las paredes, gruesas y con puntitos brillantes; [2] es la cavidad, pequeña; [4] es la banda negra del derrame","Por qué no cuadra: una pared gruesa de músculo da voltajes ALTOS; aquí está gruesa por el amiloide, que no conduce, y el voltaje es BAJO"],img=["CD_T11_fig6_eco_amiloidosis_anotada.png"],fimg=["CD_T11_fig6_eco_amiloidosis_sin_pie.png"],pista="Eco grueso + ECG pequeño = amiloidosis.");r(1796265204899,True)
# 3 cribado -> 2
c2('x','x',"CRIBADO del cáncer colorrectal en ESPAÑA (población general): ¿qué prueba, a qué edades, cada cuánto, y qué haces si sale positiva?","SANGRE OCULTA EN HECES, cada 2 AÑOS, de 50 a 75. POSITIVA → COLONOSCOPIA.",
 ["La colonoscopia cada 10 años sería la de elección si los recursos fueran ilimitados","De 76 a 85: individualizar. Más de 85: no","Más falsos positivos si toma AAS con clopidogrel, ticagrelor o prasugrel","Así lo preguntó el MIR 2024 #191: edad de inicio en población general = 50 años (adelantar a 45 aún no es norma)","Tu fallo (12 dic): faltó «cada 2 años» (bienal)"],img=["DG_T30_tabla4_screening.png"],siglas=[("TSOH","test de sangre oculta en heces"),("AAS","ácido acetilsalicílico")]);r(1797139829559)
c2('x','x',"CRIBADO del cáncer colorrectal: ¿cuáles son los 3 NIVELES DE RIESGO según la edad y los antecedentes, y qué toca en cada uno?","BAJO: < 50 sin antecedentes, nada. MEDIO: ≥ 50 sin antecedentes, cribado normal. ELEVADO: con antecedentes, vigilancia propia.",
 ["AF = antecedentes FAMILIARES (padre, hermano con cáncer de colon)","AP = antecedentes PERSONALES (haber tenido pólipos, cáncer de colon o enfermedad inflamatoria intestinal)"],siglas=[("AF","antecedentes familiares"),("AP","antecedentes personales")]);r(1797139829559,True)
# 4 cuadro 1/3
c2('x','x',"ADENOMA de colon, resumen: ¿qué 4 datos aumentan el riesgo de cáncer y cómo se trata?","VELLOSO, > 1 CM, DISPLASIA de alto grado, ≥ 5 PÓLIPOS. POLIPECTOMÍA.",
 ["Si el cáncer invade la SUBMUCOSA con datos de mal pronóstico → colectomía","Velloso de RECTO: moco rico en potasio → potasio BAJO + alcalosis metabólica"],img=["DG_T30_resumen_a_adenoma.png"],pista="Velloso = villano.");r(1797139829696)
c2('x','x',"PAF y LYNCH, resumen: ¿qué gen y qué dato delatan a cada uno, y desde qué edad se hace colonoscopia?","PAF: APC, > 100 ADENOMAS, desde los 10-15. LYNCH: genes MMR, colon DERECHO y ENDOMETRIO, desde los 20-25.",
 ["PAF: manchas en la retina (HCEPR); cirugía antes de los 25 años","LYNCH: colonoscopia cada 1-2 años; pocos pólipos, pero se malignizan rápido","A TODO cáncer de colon se le busca MSI o se le hace inmunohistoquímica; si sale alterada → estudio genético"],img=["DG_T30_resumen_b_PAF_Lynch.png"],pista="Cientos de pólipos = PAF. Colon + endometrio en la familia = Lynch.",siglas=[("PAF","poliposis adenomatosa familiar"),("APC","gen que frena la formación de pólipos"),("MMR","proteínas que reparan los errores del ADN"),("MSI","inestabilidad de microsatélites: la huella de que el MMR falla"),("HCEPR","hipertrofia congénita del epitelio pigmentario de la retina")]);r(1797139829696,True)
# 5 cuadro 2/3
c2('x','x',"CÁNCER DE COLON DERECHO e IZQUIERDO, resumen: ¿cómo crece y cómo avisa cada uno?","DERECHO: vegetante, ANEMIA. IZQUIERDO: en anillo, RECTORRAGIA y OBSTRUCCIÓN.",
 ["Por qué: el derecho es ancho y las heces van líquidas, así que sangra en silencio; el izquierdo es estrecho y las heces, duras: se atasca","DERECHO → hemicolectomía derecha","IZQUIERDO → hemicolectomía izquierda o sigmoidectomía; en el enema, imagen en «manzana mordida»","Siempre colonoscopia COMPLETA: puede haber otro tumor a la vez (sincrónico)"],img=["DG_T30_resumen_c_derecho_izquierdo.png"],pista="Anemia ferropénica sin causa en > 50 = colon derecho.");r(1797139829697)
c2('x','x',"CÁNCER DE RECTO, resumen: ¿cómo avisa, con qué se estadifica y cuándo lleva tratamiento ANTES de la cirugía?","TENESMO y heces FINAS. RESONANCIA pélvica + TC. T3-T4 o GANGLIOS: radio + quimio ANTES.",
 ["Tercio inferior: metastatiza a PULMÓN o hueso sin pasar por el hígado (sus venas van a la cava)","Cirugía según la altura: resección anterior, anterior baja o MILES (quita el ano)","Siempre se extirpa el MESORRECTO (la grasa con los ganglios)"],img=["DG_T30_fig7_algoritmo_recto.png"],siglas=[("TC","tomografía computarizada"),("tenesmo","ganas continuas de defecar aunque no quede nada")]);r(1797139829697,True)
# 6 CIA -> 2
c2('x','x',"CIA (comunicación entre las dos aurículas): ¿cómo distingues en el ECG el OSTIUM SECUNDUM del PRIMUM?","Los dos: bloqueo de rama DERECHA. SECUNDUM: eje DERECHO. PRIMUM: eje IZQUIERDO.",
 ["Rama derecha en los dos: el ventrículo derecho recibe sangre de más y se dilata","Eje IZQUIERDO en el primum: está pegado a las válvulas y daña el fascículo anterior izquierdo","MIR 2014 #25 y 2012 #134"],img=["CD_T13_mnemo_secundum_primum.png"],mnemo="secunDum → Derecho; prImum → Izquierdo.",siglas=[("CIA","comunicación interauricular")]);r(1797567127402)
c2('x','x',"CIA (comunicación entre las dos aurículas): ¿qué ves en la RADIOGRAFÍA, cuál es la prueba de elección (imagen) y qué muestra el CATETERISMO?","Rx: cavidades DERECHAS grandes y pulmón con mucha sangre. ECOCARDIOGRAMA. Cateterismo: SALTO DE OXÍGENO en la aurícula derecha.",
 ["Cómo leer la eco: [2] es el tabique; en [1] se interrumpe y pasa sangre con turbulencia (mosaico de colores)","Salto de oxígeno: a la aurícula derecha, que lleva sangre pobre, le entra sangre rica de la izquierda","Es significativa si Qp/Qs > 1,5 (normal 1)","Cateterismo: solo si hay dudas para intervenir"],img=["CD_T13_fig2_CIA_eco_anotada.png"],fimg=["CD_T13_fig2_CIA_eco_sin_pie.png"],siglas=[("CIA","comunicación interauricular"),("Qp/Qs","sangre que va al pulmón dividida entre la que va al cuerpo")]);r(1797567127402,True)
# 7 pericarditis urémica
case('x','x',"Caso (propia) · Mujer de 62 años en hemodiálisis crónica con dolor en el pecho que empeora al respirar, roce pericárdico y derrame moderado, sin taponamiento. ¿Medida más adecuada?",
 ["A) Pericardiectomía","B) Intensificar la diálisis","C) Anticoagulación","D) Antiinflamatorio a dosis altas durante 3 meses"],"B) PERICARDITIS URÉMICA: se trata limpiando la UREA, con más DIÁLISIS.",
 ["1.º Dolor al respirar + roce = PERICARDITIS","2.º Está en diálisis: la causa son las toxinas que el riñón no elimina","3.º Se trata la causa: más diálisis","Dato del manual: aparece hasta en un tercio de los urémicos crónicos o en hemodiálisis, y por sí sola ya es motivo para EMPEZAR diálisis","A) se descarta: quitar el pericardio es para la CONSTRICTIVA (crónica, con cicatriz)","C) se descarta: con el pericardio inflamado y derrame, puede sangrar dentro y taponar el corazón","D) se descarta: es lo de la pericarditis VIRAL; aquí no quita la causa y, con el riñón enfermo, aumenta el riesgo de sangrado"],pista="Roce + diálisis = más diálisis.");r(1794968580018)
from lib2 import cards as C
assert len(C)==len(X),(len(C),len(X))
out=[{'origen':o,'nueva':n,'frente':c[0],'dorso':c[1]} for (o,n),c in zip(X,C)]
for z in out:
    for i in re.findall(r'src="([^"]+)"',z['frente']+z['dorso']): assert os.path.exists(M+i),i
json.dump(out,open(R+'/analisis/2026-12-29/rehechas.json','w'),ensure_ascii=False,indent=0)
print(len(out),'tarjetas:',sum(not z['nueva'] for z in out),'rehechas +',sum(z['nueva'] for z in out),'nuevas')
