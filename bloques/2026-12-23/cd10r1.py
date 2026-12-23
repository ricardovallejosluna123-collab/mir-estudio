# -*- coding: utf-8 -*-
# CD T10 Repaso: ITB (nid 1791907153090), Fontaine, Leriche, mesentérica crónica, poplíteo, AAA, Stanford y tratamiento YA tienen tarjeta. Aquí solo fallos, dudas, imágenes y lo nuevo.
import sys; RAIZ='/home/claude/mir-estudio'; sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"FA":"fibrilación auricular","TC":"tomografía computarizada","TEVAR":"endoprótesis por catéter en la aorta torácica","EVAR":"endoprótesis por catéter en la aorta abdominal","TAVI":"prótesis aórtica por catéter","AAA":"aneurisma de aorta abdominal"})
D="MIR::Cardiologia::(Top 03) T10 Enfermedades de la aorta y patologia arterial";T="CD_T10 R1";RS=" reserva suspender_claude"
case(D,T+" caso fallo repe","Caso (MIR 2022 #130, reescrita) · Mujer de 83 años con FA sin anticoagulante. Desde hace 5 HORAS, dolor brusco y frialdad en el pie derecho. MUEVE LOS DEDOS CON DIFICULTAD y NOTA MENOS el tacto. Hay pulso femoral, pero no poplíteo ni distales. ¿Qué haces?",
 ["A) Prostaglandinas intravenosas","B) Heparina y embolectomía urgente con Fogarty","C) Amputación, porque han pasado demasiadas horas","D) Calor local e índice tobillo-brazo en consulta"],"B) HEPARINA + EMBOLECTOMÍA URGENTE CON FOGARTY.",
 ["Paso a paso: FA + dolor brusco, sin claudicación previa = EMBOLIA → ¿la pierna vive? Mueve algo y siente algo = SÍ, pero en peligro → sacar el émbolo YA","C) fue tu respuesta, y seguro: no decide el reloj, decide la EXPLORACIÓN. Se amputa con parálisis RÍGIDA + anestesia TOTAL","A) se descarta: es para la isquemia CRÓNICA sin otra opción","D) se descarta: el calor empeora la isquemia, y esto es una urgencia"],
 pista="«Con dificultad» y «nota menos» = todavía vive → FOGARTY.")
c2(D,T+" fallo","Isquemia AGUDA de una pierna: ¿qué 2 cosas exploras para saber si se puede salvar, y qué haces en cada grado?","MOVILIDAD y SENSIBILIDAD.",
 ["Mueve y siente normal: viable → heparina y estudio; hay tiempo","Mueve o siente MENOS: viable, en peligro → revascularizar URGENTE (Fogarty si es embolia)","Parálisis RÍGIDA + anestesia TOTAL: no viable → AMPUTAR (MIR 2020 #126)","¿Por qué no abrir la arteria si ya está muerta? Al volver la sangre salen potasio, ácido y mioglobina: arritmias y fallo renal"],
 mnemo="Las barras de vida de un videojuego: verde, estudias; amarilla, corres a salvarla; a CERO, ya no se revive.")
case(D,T+" caso fallo","Caso (MIR 2021 #133, reescrita) · Mujer de 66 años con enfermedad arterial en las piernas. Ha perdido 9 KG porque le duele el abdomen AL COMER y evita hacerlo. TC: ESTENOSIS grave del tronco celíaco y de la mesentérica superior. ¿Tratamiento de elección?",
 ["A) Embolectomía con sonda de Fogarty","B) Anticoagulación indefinida","C) Angioplastia con stent","D) Resección intestinal"],"C) ANGIOPLASTIA CON STENT.",
 ["Paso a paso: dolor tras comer + miedo a comer + adelgaza = angina mesentérica, CRÓNICA → la causa es una PLACA que estrecha → se abre con balón y stent","A) fue tu respuesta: Fogarty arrastra un ÉMBOLO suelto. Una placa está pegada a la pared y no sale","B) se descarta: no abre la arteria","D) se descarta: solo si el intestino está necrosado"],
 pista="La TC dice «estenosis» → stent. Si dijera «émbolo» en una FA → Fogarty.")
c2(D,T+" fallo repe","Sonda de FOGARTY: ¿qué es, cuándo SÍ y cuándo NO?","Un catéter con BALÓN que ARRASTRA un ÉMBOLO.",
 ["SÍ, en la pierna: FA + frialdad brusca + pierna viable (MIR 2022 #130)","SÍ, en el intestino: FA + dolor brusco y muy intenso con abdomen blando, sin necrosis = émbolo en la mesentérica","NO: estenosis por placa (claudicación, angina mesentérica) → stent o bypass","NO: pierna con parálisis rígida y anestesia total → amputación"],
 det="Brusco + FA → émbolo → FOGARTY. De meses + aterosclerosis → placa → STENT.")
case(D,T+" caso imagen fallo","Caso (MIR 2024 #11, reescrita, con imagen) · Hombre de 54 años con dolor desgarrador en el centro del pecho. 188/108 mmHg. ECG normal. Mira DENTRO de la aorta en su TC. ¿Diagnóstico y tratamiento?",
 ["A) Aneurisma sin disección; control en 6 meses","B) Disección tipo A; labetalol y cirugía inmediata","C) Disección tipo B; labetalol y vigilancia","D) Embolia de pulmón; heparina"],"B) DISECCIÓN TIPO A: labetalol y CIRUGÍA INMEDIATA.",
 ["Dónde mirar: 1) la aorta es el vaso blanco MÁS GRANDE; 2) debe ser blanca y uniforme; 3) aquí la cruza una LÍNEA OSCURA = la íntima despegada, con contraste a los dos lados = DOBLE LUZ","En el Entrenamiento marcaste «hueco pegado a la pared» y «aneurisma sin disección»: en ese caso NO habría una línea que la cruza","C) se descarta: está en el CAYADO, y eso cuenta como A","D) se descarta: el defecto estaría en las arterias pulmonares"],
 fimg=["CD_T10_MIR2024_11_TC.png"],img=["CD_T10_MIR2024_11_TC_zoom_anotada.png"],pista="Línea que parte la aorta en dos = DISECCIÓN.",siglas=[("ECG","electrocardiograma")])
case(D,T+" caso imagen duda","Caso (MIR 2021 #13, reescrita, con imagen) · Mujer de 51 años, hipertensa, con dolor súbito entre las escápulas. TC de perfil. El dolor cede con el tratamiento médico y no hay isquemia de ningún órgano. ¿Qué haces?",
 ["A) Labetalol y vigilancia con TC","B) Cirugía inmediata de la aorta ascendente","C) Heparina intravenosa","D) Fibrinólisis"],"A) LABETALOL Y VIGILANCIA: disección tipo B NO complicada.",
 ["Dónde mirar: 1) la aorta es el bastón blanco; 2) la línea empieza DESPUÉS de los vasos del cuello y baja; 3) la ascendente está limpia → tipo B","B) se descarta: la cirugía inmediata es para la A","C) y D) se descartan: PROHIBIDAS en una disección","¿Cuándo TEVAR? Si se complica: el dolor sigue, falla un órgano por falta de sangre, se rompe o crece"],
 fimg=["CD_T10_MIR2021_13_TC.png"],img=["CD_T10_MIR2021_13_TC_anotada.png"],pista="¿La línea toca lo que SUBE o la CURVA? Sí = A. No = B.")
case(D,T+" caso duda","Caso (MIR 2025 #108, reescrita) · Hombre de 56 años con válvula aórtica bicúspide y disnea. Área 0,8 cm² (grave < 1), gradiente medio 46 mmHg (grave ≥ 40) y raíz aórtica de 58 mm. ¿Qué le recomiendas?",
 ["A) Prótesis por catéter (TAVI)","B) Valvuloplastia con balón","C) Cambiar la válvula y la raíz aórtica con cirugía","D) Cambiar solo la válvula"],"C) CAMBIAR LA VÁLVULA Y LA RAÍZ, con cirugía.",
 ["Paso a paso: 1) estenosis grave con síntomas → cambiar la válvula; 2) ¿la aorta también? Si ya abres por la válvula, basta con ≥ 45 mm. Tiene 58 → SÍ","A) y B) se descartan: no arreglan la raíz","D) se descarta: dejas un aneurisma de 58 mm, que ya se opera por sí solo (≥ 55)"],
 pista="55 – 50 – 45: 55 mm general, 50 en Marfan, 45 si ya operas la válvula aórtica.")
case(D,T+RS+" caso imagen","Caso (MIR 2020 #12, reescrita, con imagen) · Hombre de 74 años que se desmaya. 80/45 mmHg y dolor que va a la zona lumbar. Mira su TC. ¿Qué haces?",
 ["A) Antibiótico y drenaje de un absceso del psoas","B) Resonancia para caracterizar una masa","C) Ecografía abdominal para confirmar","D) Reparación urgente del aneurisma, abierta o endovascular"],"D) REPARACIÓN URGENTE: aneurisma de aorta abdominal ROTO.",
 ["Dónde mirar: delante de la vértebra, la aorta muy dilatada; a su lado, una MASA GRIS enorme que no existe en el otro lado = sangre en el retroperitoneo","A) se descarta: no hay fiebre y la aorta está dilatada","B) y C) se descartan: retrasan, y está en SHOCK"],
 fimg=["CD_T10_MIR2020_12_TC.png"],img=["CD_T10_MIR2020_12_TC_anotada.png"],pista="Mayor + síncope + dolor lumbar + hipotenso → AAA ROTO.")
c2(D,T+RS,"HEMATOMA INTRAMURAL de la aorta: ¿qué se ve en la TC SIN contraste y cómo lo separas de una disección? (MIR 2019 #10)","Una SEMILUNA BLANCA (hiperdensa) en la pared de la aorta.",
 ["¿Por qué blanca? La sangre coagulada es más densa que la que circula","Hematoma intramural: sin desgarro de la íntima → UNA sola luz","Disección: línea que cruza la aorta y DOS luces","Tratamiento: igual que la disección (A = cirugía; B = médico)"])
c2(D,T+RS,"Angio-TC de las piernas: ¿en qué orden se ramifica la arteria y cómo sabes cuál está tapada? (MIR 2019 #2)","FEMORAL → POPLÍTEA (detrás de la rodilla) → TIBIAL ANTERIOR, TIBIAL POSTERIOR y PERONEA.",
 ["Tapada = la que DEJA DE VERSE: no le llega contraste","¿Cuál es la pierna derecha en la imagen? La del lado del HÍGADO","En aquel caso la poplítea derecha se veía: era la única respuesta NO afectada"])
c2(D,T+RS,"Pierna fría de golpe: ¿qué datos dicen EMBOLIA y cuáles TROMBOSIS? (MIR 2026 #82)","EMBOLIA: corazón que lanza (FA) y pierna antes SANA. TROMBOSIS: CLAUDICABA antes.",
 ["Embolia: dolor brusquísimo, otros pulsos normales, STOP brusco del contraste y POCAS colaterales","Trombosis: menos brusca, pulsos débiles en otras arterias y MUCHAS colaterales, porque tuvo años para crearlas","Tratamiento de entrada en las dos: HEPARINA"],img=["CD_T10_tabla2_embolia_trombosis.png"],det="FA + frialdad brusca → embolia. Fumador que claudicaba + frialdad → trombosis.")
save(RAIZ+'/bloques/2026-12-23/cards_CD_T10_R1.json')
a=[c for c in cards if 'reserva' not in c[2]];print(len(cards),'activas',len(a))
