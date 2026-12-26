# -*- coding: utf-8 -*-
import sys,re,os; RAIZ='/home/claude/mir-estudio'; sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"ISRS":"inhibidores de la recaptación de serotonina","TOC":"trastorno obsesivo-compulsivo","GABA":"principal freno químico del cerebro","QRS":"en el ECG, la activación de los ventrículos","TSH":"tirotropina, estudia el tiroides"})
D="MIR::Psiquiatria::(Top 03) T4 Trastornos de ansiedad::B03 Benzodiacepinas y cuadro final";T="PQ_T4 B3";RS=" reserva suspender_claude"
case(D,T+" caso fallo repe","Caso (MIR 2023 #92, reescrita) · Mujer de 84 AÑOS con ansiedad intensa tras un ingreso. Decides dar una benzodiacepina pocos días. ¿Cuál es la mejor?",
 ["A) Diazepam","B) Clorazepato","C) Lorazepam","D) Fluracepam"],"C) LORAZEPAM: vida media CORTA y no la transforma el hígado.",
 ["VIDA MEDIA no es lo que dura el tratamiento: es lo que tarda el cuerpo en ELIMINAR el fármaco","Corta (6-20 horas): sale pronto. Larga (> 20 horas): se acumula día tras día → caídas y confusión","B) fue tu respuesta: el clorazepato es de vida LARGA; se usa en la abstinencia alcohólica","A) y D) se descartan: también son LARGAS","Seguras en ancianos y con el hígado enfermo: las «LOT» = Lorazepam, Oxazepam, Temazepam"],
 pista="ANCIANO o CIRRÓTICO + benzodiacepina → LORAZEPAM.")
case(D,T+" caso fallo","Caso (propia) · Hombre de 38 años que toma alprazolam desde hace 4 AÑOS. Lo DEJA DE GOLPE. A los 2 días tiene temblor, insomnio, sudor y una convulsión. ¿Qué haces?",
 ["A) Flumazenilo en vena y observación 24 horas","B) Benzodiacepina de vida media larga y bajada lenta","C) Haloperidol hasta que ceda la agitación","D) Fenitoína de por vida, sin más ansiolíticos"],"B) BENZODIACEPINA DE VIDA LARGA (diazepam) y bajarla despacio.",
 ["Paso 1: ¿le SOBRA o le FALTA el fármaco? Lo dejó de golpe → le FALTA → ABSTINENCIA","Paso 2: si le falta el freno, se lo DEVUELVES","A) fue tu respuesta (seguro): el flumazenilo QUITA el freno; es para cuando le sobra. Aquí daría más convulsiones","C) se descarta: el haloperidol facilita las convulsiones","D) se descarta: no trata la causa"],
 pista="Dormido y respira poco = le SOBRA → flumazenilo. Tiembla y convulsiona = le FALTA → benzodiacepina.")
case(D,T+" caso fallo repe","Caso (propia) · Mujer de 28 años que evita comer con compañeros porque teme PONERSE ROJA y que SE RÍAN. Sola en el metro o en un centro comercial está tranquila. ¿Qué tiene?",
 ["A) Fobia social","B) Agorafobia","C) Trastorno de pánico","D) Ansiedad generalizada"],"A) FOBIA SOCIAL: teme que la JUZGUEN.",
 ["La pregunta clave: ¿a qué le tiene miedo? A que se rían → fobia social","C) fue tu respuesta: en el pánico hay crisis de golpe e INESPERADAS y miedo a tener otra. Aquí no hay crisis","B) se descarta: en el metro está tranquila; el enunciado te la quita a propósito","D) se descarta: le preocupa UNA situación, no todo","Tratamiento: ISRS + terapia. Un acto suelto: propranolol"],
 pista="Se pone ROJA + miedo a que se rían → fobia social.")
case(D,T+" caso duda","Caso (propia) · Hombre de 52 años encontrado inconsciente. Tomó diazepam y AMITRIPTILINA. QRS de 140 ms (normal < 120) y ha CONVULSIONADO. ¿Qué fármaco debes EVITAR?",
 ["A) Bicarbonato sódico","B) Oxígeno","C) Carbón activado con la vía aérea protegida","D) Flumazenilo"],"D) FLUMAZENILO: tomó un TRICÍCLICO.",
 ["La clave es la amitriptilina (-TRIPTILINA = tricíclico): empuja hacia la convulsión, y el diazepam lo está frenando. Si quitas ese freno, convulsiona más","El QRS ANCHO confirma el tricíclico → su tratamiento es el BICARBONATO (por eso A no se evita)","La otra situación peligrosa: quien toma benzodiacepinas desde hace AÑOS. Aquí no lo dicen","Dato extra de Toxicología: no viene en el manual de Psiquiatría"],
 pista="Benzodiacepina + tricíclico, o QRS ancho → NO flumazenilo.")
c2(D,T+" no_sabia repe","Cuadro de ansiedad 1/4 · PÁNICO y AGORAFOBIA: ¿a qué se teme en cada uno, cuánto TIEMPO hace falta y cómo se tratan?","PÁNICO: a otra crisis, ≥ 1 MES. AGORAFOBIA: a no poder escapar, ≥ 6 meses.",
 ["Pánico: ISRS de fondo; benzodiacepina en la crisis","Agorafobia: ISRS y exposición","El pánico acaba a menudo en agorafobia"],img=["PQ_T4_par_panico_agorafobia.png"],mnemo="De Claude: casi todo el cuadro es de 6 meses. El único de 1 MES es el PÁNICO, porque tiene prisa.")
c2(D,T+" repe","Cuadro de ansiedad 2/4 · FOBIA ESPECÍFICA y FOBIA SOCIAL: ¿a qué se teme en cada una y cuál se trata SIN fármacos?","ESPECÍFICA: a UNA cosa → solo EXPOSICIÓN. SOCIAL: a que le JUZGUEN → ISRS + terapia.",
 ["Tiempo: ≥ 6 meses las dos (dato del DSM-5; el manual no lo da)","La de la SANGRE es la única que desmaya","Social, un acto suelto: propranolol"],img=["PQ_T4_par_fobias.png"],siglas=[("DSM-5","manual que clasifica las enfermedades psiquiátricas")])
c2(D,T+" no_sabia repe","Cuadro de ansiedad 3/4 · ANSIEDAD GENERALIZADA y TOC: ¿cuál es la pista de cada uno, cuánto TIEMPO y cómo se tratan?","GENERALIZADA: le preocupa TODO, ≥ 6 MESES. TOC: idea ABSURDA + ritual, más de 1 hora al día.",
 ["Generalizada: terapia e ISRS","TOC: ISRS a dosis ALTAS + exposición con prevención de respuesta","Antes de decir «generalizada»: si adelgaza comiendo más, con calor y temblor → HIPERTIROIDISMO → pide TSH","El 4/4 (estrés agudo < 1 mes y postraumático > 1 mes) está en el bloque 2"],img=["PQ_T4_par_generalizada_TOC.png"])
c2(D,T+RS,"BENZODIACEPINAS por duración: ¿cuáles son ultracortas, cortas y largas, y qué significa «vida media»?","ULTRACORTAS (< 6 h): midazolam, triazolam. CORTAS (6-20 h): alprazolam, lorazepam, oxazepam, temazepam. LARGAS (> 20 h): el resto.",
 ["Vida media: lo que tarda el cuerpo en eliminar el fármaco, no lo que dura el tratamiento","Largas: diazepam, clorazepato, clonazepam, fluracepam, bromacepam"],img=["PQ_T4_mnemo_benzodiacepinas.png","PQ_T4_tabla3_benzodiacepinas.png"],mnemo="Del manual: «se MIDen en un TRIs» y «AL LOROX con el TEMA».")
c2(D,T+RS,"Benzodiacepinas: ¿cómo actúan y cómo se absorben y eliminan?","Ayudan al GABA: abren el canal de CLORO y la neurona se calma.",
 ["5 efectos: ansiolítico, hipnótico, sedante, relajante muscular y anticonvulsivante","Aman la grasa: cruzan la placenta y pasan a la leche","Se gastan en el HÍGADO, menos lorazepam, oxazepam y temazepam","Intramuscular: solo midazolam y lorazepam se absorben bien"])
c2(D,T+RS,"¿Qué benzodiacepina eliges para: no poder dormirse, despertarse pronto, terrores nocturnos, abstinencia alcohólica, anestesia y crisis de pánico?","No se duerme: TRIAZOLAM. Se despierta pronto: LARGA. Terrores nocturnos: CLONAZEPAM. Alcohol: CLORAZEPATO. Anestesia: MIDAZOLAM. Pánico: DIAZEPAM o alprazolam.",
 ["Insomnio: máximo unas 3 SEMANAS","Clonazepam también: sonambulismo, piernas inquietas y ayuda en la manía","Convulsión: diazepam, lorazepam o midazolam","Contractura: diazepam o tetrazepam"])
c2(D,T+RS,"Benzodiacepinas: ¿cuál es el efecto adverso más frecuente, qué es la reacción paradójica, cuáles crean más dependencia y cuándo están contraindicadas?","Más frecuente: SOMNOLENCIA. Más dependencia: las CORTAS (alprazolam). Contraindicadas: MIASTENIA GRAVIS, GLAUCOMA de ángulo cerrado e INSUFICIENCIA RESPIRATORIA.",
 ["Reacción paradójica: se AGITA en vez de calmarse; en niños y ancianos","Amnesia anterógrada: no graba lo nuevo","Miastenia: ve doble y se cansa al masticar por anticuerpos contra el receptor de acetilcolina; la benzodiacepina relaja más el músculo","Embarazo: contraindicación relativa"])
c2(D,T+RS+" repe","Persona dormida que respira poco: ¿qué tomó y cuál es el antídoto según las pupilas y el QRS? (MIR 2010 #204)","Pupilas NORMALES: benzodiacepina → FLUMAZENILO. PUNTIFORMES: opiáceo → NALOXONA. QRS ANCHO: tricíclico → BICARBONATO.",
 ["Primero, siempre, la vía aérea","La benzodiacepina sola rara vez mata; con ALCOHOL u opiáceos, sí","Paracetamol → N-acetilcisteína. Organofosforados → atropina"],img=["PQ_T4_antidotos.png"])
c2(D,T+RS,"Otros ansiolíticos e hipnóticos: ¿para qué sirven las «ZZZ», el clometiazol, los betabloqueantes y los barbitúricos?","ZZZ (Zolpidem, Zopiclona, Zaleplón): solo DORMIR. CLOMETIAZOL: abstinencia ALCOHÓLICA. BETABLOQUEANTES: temblor de un acto. BARBITÚRICOS: epilepsia y anestesia.",
 ["Las ZZZ actúan en el mismo receptor y también dan dependencia","Clometiazol: dependencia y depresión respiratoria","Betabloqueantes: no en asmáticos"],img=["PQ_T4_mnemo_ZZZ.png"])
save(RAIZ+'/bloques/2026-12-27/cards_PQ_T4_B3.json')
print(len(cards),'activas',len([c for c in cards if 'reserva' not in c[2]]))
for f,b,t,d in cards:
    for i in re.findall('src="([^"]+)"',f+b): assert os.path.exists(RAIZ+'/media/'+i),i
