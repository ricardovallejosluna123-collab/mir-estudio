# -*- coding: utf-8 -*-
# CD T6 Repaso 1: el mazo T6 ya tiene unas 150 tarjetas (FA, CHA2DS2-VA, frenar, revertir, flúter…). Aquí solo el fallo, las dudas, lo que preguntó y los ECG.
import sys; RAIZ='/home/claude/mir-estudio'; sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"FA":"fibrilación auricular","ECG":"electrocardiograma","IC":"insuficiencia cardiaca","FEVI":"fracción de eyección del ventrículo izquierdo","lpm":"latidos por minuto","TV":"taquicardia ventricular","INR":"control del acenocumarol en sangre","CHA₂DS₂-VA":"puntos de riesgo de embolia en la FA"})
D="MIR::Cardiologia::(Top 04) T6 Taquicardias";T="CD_T6 R1";RS=" reserva suspender_claude"
case(D,T+" caso fallo","Caso (MIR 2021 #57, reescrita) · Hombre de 58 años con FA y una PRÓTESIS MITRAL MECÁNICA. Pide un anticoagulante «sin controles». ¿Qué le dices?",
 ["A) Puede tomar dabigatrán","B) Tiene que seguir con acenocumarol","C) Puede tomar apixabán a dosis bajas","D) Basta con clopidogrel"],"B) SEGUIR CON ACENOCUMAROL.",
 ["Paso a paso: antes de elegir anticoagulante en una FA, mira la VÁLVULA MITRAL → prótesis mecánica = directos PROHIBIDOS → acenocumarol con controles de INR","C) fue tu respuesta: el apixabán es un directo. Bajar la dosis no lo arregla: protege aún menos","A) se descarta: con dabigatrán en prótesis mecánicas hubo más trombos y más sangrados","D) se descarta: un antiagregante no evita estas embolias"],
 pista="«Mecánica» en el enunciado → ACENOCUMAROL, pida lo que pida el paciente.")
c2(D,T+" fallo repe","FA que necesita anticoagulante: ¿cuándo DIRECTO y cuándo ACENOCUMAROL?","DIRECTO casi siempre. ACENOCUMAROL en DOS casos: prótesis MECÁNICA y estenosis MITRAL moderada-grave.",
 ["Sí pueden llevar directo: insuficiencia mitral, estenosis aórtica y prótesis BIOLÓGICA (pasados unos 3 meses)","Directos: apixabán, rivaroxabán, edoxabán y dabigatrán; no necesitan controles de INR","Ni el ácido acetilsalicílico ni el clopidogrel los sustituyen"],
 mnemo="Las dos M: Mecánica y Mitral (estrecha) → el Mayor de la familia, el acenocumarol.")
case(D,T+" caso imagen duda","Caso (MIR 2026 #11, reescrita, con imagen) · Hombre de 63 años con palpitaciones desde hace 3 horas, estable. Mira la línea ENTRE los QRS en II, III y aVF. ¿Qué afirmación es correcta?",
 ["A) Es una FA; ablación de las venas pulmonares","B) Es una taquicardia intranodal; se cura con adenosina","C) Es una taquicardia ventricular; desfibrilador","D) Es un flúter común; ablación del istmo cavotricuspídeo"],"D) FLÚTER COMÚN → ablación del ISTMO CAVOTRICUSPÍDEO.",
 ["Dónde mirar: entre los QRS la línea nunca queda plana, hace DIENTES DE SIERRA","La trampa: las distancias cambian un poco porque el nodo deja pasar a ratos 1 de 2 y a ratos 1 de 3. Es «regularmente irregular»; la FA es irregular SIN orden","A) se descarta: hay ondas F organizadas","B) se descarta: sería regular y sin sierra · C) se descarta: el QRS es estrecho"],
 fimg=["CD_T6_MIR2026_11_ECG.png"],img=["CD_T6_MIR2026_11_ECG_anotada.png"],pista="Sierra en II, III y aVF = FLÚTER, aunque no sea del todo regular.")
c2(D,T+" pregunta_suya","Flúter auricular COMÚN (o típico): ¿es lo mismo que «flúter auricular»? ¿Qué lo diferencia del NO común?","Es su forma MÁS FRECUENTE: el circuito gira alrededor de la válvula TRICÚSPIDE y pasa por el ISTMO CAVOTRICUSPÍDEO.",
 ["Común o típico: sierra en II, III y aVF → ablación del istmo, cura > 90 %","No común o atípico: el circuito está en OTRO sitio (p. ej. una cicatriz de cirugía o de una ablación) → hay que buscarlo; la ablación del istmo no lo cura","Si el examen dice solo «flúter», piensa en el COMÚN"],
 mnemo="Pac-Man siempre en el mismo pasillo: cierras el pasillo (istmo) y se acabó la vuelta.")
case(D,T+" caso imagen","Caso (MIR 2021 #22, reescrita, con imagen) · Mujer de 60 años con mareo y sudor desde hace media hora. 128/76 mmHg, saturación 97 % (normal ≥ 95). Mira las distancias entre los QRS. ¿Qué ritmo es?",
 ["A) Taquicardia sinusal","B) Fibrilación auricular","C) Flúter auricular 2:1","D) Taquicardia ventricular"],"B) FIBRILACIÓN AURICULAR.",
 ["Los 3 datos: IRREGULAR + sin ondas P + QRS estrecho","Ojo: el primer dato es IRREGULAR, no «inestable». INESTABLE es el paciente (hipotenso, obnubilado, dolor, edema de pulmón), no el ECG","A) y C) se descartan: serían regulares · D) se descarta: el QRS sería ancho"],
 fimg=["CD_T6_MIR2021_22_ECG.png"],img=["CD_T6_MIR2021_22_ECG_anotada.png"],pista="Marca dos QRS en un papel y muévelo: si nunca coincide = FA.")
case(D,T+" caso duda","Caso (propia) · Mujer de 77 años, hipertensa y diabética, con FA PAROXÍSTICA: 2 episodios de pocas horas. Ahora está en ritmo sinusal. ¿Qué reduce su riesgo de ictus?",
 ["A) Ninguno, porque está en ritmo sinusal","B) Ácido acetilsalicílico","C) Apixabán indefinido","D) Flecainida"],"C) APIXABÁN INDEFINIDO.",
 ["Paso a paso: se cuentan los PUNTOS, no los episodios → edad ≥ 75: 2 · hipertensión: 1 · diabetes: 1 = 4 puntos → ≥ 2 = anticoagular","A) se descarta: la paroxística emboliza igual","B) se descarta: no protege en la FA","D) se descarta: evita recaídas, no ictus"],
 pista="Paroxística, persistente o permanente: da igual. Manda el CHA₂DS₂-VA.")
case(D,T+" caso duda","Caso (propia) · Mujer de 72 años, hipertensa, con ablación con éxito de un FLÚTER común. Un mes después sigue en ritmo sinusal. ¿Qué haces con el anticoagulante?",
 ["A) Retirarlo: el flúter está curado","B) Cambiarlo por ácido acetilsalicílico","C) Mantenerlo: muchos tienen FA después y ella tiene 2 puntos","D) Mantenerlo solo 4 semanas más"],"C) MANTENERLO.",
 ["Paso a paso: 65-74 años: 1 · hipertensión: 1 = 2 puntos → anticoagular","¿Por qué, si está curado? Entre un 30 y un 50 % tendrá una FA después: la aurícula sigue enferma","D) se descarta: las 4 semanas son lo MÍNIMO tras volver a ritmo sinusal; con ≥ 2 puntos es para siempre","B) se descarta: no protege"])
case(D,T+RS+" caso imagen","Caso (MIR 2025 #13, reescrita, con imagen) · Hombre de 75 años, hipertenso y con un accidente isquémico transitorio previo. Palpitaciones desde hace 1 hora. 180/109 mmHg, 126 lpm, tonos RÍTMICOS. ¿Qué ritmo es?",
 ["A) Fibrilación auricular","B) Flúter auricular","C) Infarto agudo de miocardio","D) Taquicardia ventricular"],"B) FLÚTER AURICULAR.",
 ["Dónde mirar: II, III y aVF, dientes de sierra; pasa 1 de cada 2","A) se descarta: los tonos son rítmicos y las distancias iguales","No siempre va a 150: aquí va a 126. Manda la sierra, no el número","Anticoagular: ≥ 75 años (2) + hipertensión (1) + accidente isquémico (2) = 5 puntos"],
 fimg=["CD_T6_MIR2025_13_ECG_miembros.png"],img=["CD_T6_MIR2025_13_ECG_miembros_anotada.png"])
c2(D,T+RS,"Ecografía TRANSESOFÁGICA: ¿qué cavidad del corazón queda pegada al esófago y para qué sirve eso en la FA? (MIR 2024 #30)","La AURÍCULA IZQUIERDA: es la más posterior.",
 ["En la FA los trombos se forman en la OREJUELA izquierda, y desde el esófago se ven muy bien","FA de ≥ 24 horas o sin saber cuándo empezó: transesofágica SIN trombos → se puede cardiovertir sin esperar 3 semanas","Después, 4 semanas de anticoagulante como mínimo","Por eso una aurícula izquierda muy grande puede dar disfagia"])
case(D,T+RS+" caso","Caso (MIR 2024 #118, reescrita) · Hombre de 67 años con un infarto antiguo. Taquicardia de QRS ancho a 180 lpm, 72/40 mmHg y SOMNOLIENTO. ¿Qué haces?",
 ["A) Cardioversión eléctrica urgente","B) Amiodarona intravenosa en 20 minutos","C) Adenosina para aclarar el diagnóstico","D) Procainamida intravenosa"],"A) CARDIOVERSIÓN ELÉCTRICA URGENTE.",
 ["Primera pregunta siempre: ¿está INESTABLE? Hipotenso y somnoliento = SÍ → electricidad, sin pensar en más","B) y D) se descartan: son para el ESTABLE","C) se descarta: en la TV no hace nada y retrasa","Si no tuviera pulso: DESFIBRILAR"])
save(RAIZ+'/bloques/2026-12-23/cards_CD_T6_R1.json')
print(len(cards),'activas',len([c for c in cards if 'reserva' not in c[2]]))
