# -*- coding: utf-8 -*-
# CD T13 B4 (2 dic): Fallot, truncus, DVPAT, Ebstein. Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.CD)
D = "MIR::Cardiologia::(Top 09) T13 Cardiopatias congenitas::B4 Fallot, truncus, DVPAT y Ebstein"
T = "CD_T13 B4"
VV = ("VD / VI", "ventrículo derecho / izquierdo")
RX = "CD_T13_fig10_Rx_zueco_huevo_munieco.jpg"

c2(D, T, "Tetralogía de Fallot: frecuencia, edad de inicio y sus 4 componentes (¿cuál marca el pronóstico?).",
   "CARDIOPATÍA CIANÓTICA MÁS FRECUENTE; asintomática al nacer, debuta en la LACTANCIA. 1) ESTENOSIS PULMONAR INFUNDIBULAR (marca el PRONÓSTICO) (MIR) 2) HIPERTROFIA del VD 3) CIV 4) CABALGAMIENTO AÓRTICO.",
   [], img=["CD_T13_fig8_Fallot.png"], mnemo="«E-H-C-A»: Estrecha la salida, Hipertrofia el VD, Comunica los ventrículos, la Aorta cabalga.",
   recuerda="La TGV da cianosis DESDE EL NACIMIENTO; el Fallot, en la LACTANCIA (B3).", siglas=[VV, ("CIV", "comunicación interventricular")])
c2(D, T, "Fallot: fisiopatología de la cianosis y por qué empeora con el llanto, el esfuerzo o la deshidratación.",
   "Obstrucción del TSVD → HIPERTROFIA del VD → cuando la presión del VD supera la del VI → shunt D→I por la CIV → CIANOSIS. Empeora con lo que CIERRA el infundíbulo (LLANTO, ESFUERZO) o BAJA LA PRECARGA (DESHIDRATACIÓN).",
   ["Sin corregir: cianosis crónica, acropaquias y trombosis por policitemia."],
   siglas=[("TSVD", "tracto de salida del ventrículo derecho"), VV, ("D→I", "de derecha a izquierda")])
c2(D, T, "Fallot: soplo (cómo cambia con la gravedad y en las crisis), Rx de tórax y ECG.",
   "Soplo sistólico de estenosis pulmonar MÁS FLOJO cuanto MÁS GRAVE (MIR); DISMINUYE en las crisis. Rx: HIPOAFLUJO pulmonar + corazón en ZUECO con «HACHAZO PULMONAR» (MIR). ECG: sobrecarga derecha, eje a la derecha.",
   ["Zueco: corazón pequeño, punta redonda y levantada, hundimiento donde sale la pulmonar. Diagnóstico de elección: ecocardiograma."],
   img=[RX], trampa="En el Fallot hay HIPOaflujo pulmonar (no hiperaflujo).", siglas=[("Rx / ECG", "radiografía / electrocardiograma")])
c2(D, T, "Fallot: tratamiento de la CRISIS DE CIANOSIS (en orden), qué es la fístula de Blalock-Taussig y cuándo se hace la cirugía definitiva.",
   "1) CALMAR al niño 2) CUCLILLAS / GENUPECTORAL (↑ precarga y resistencias → ↓ shunt D→I) 3) OXÍGENO (vasodilata el pulmón) 4) BETABLOQUEANTES y MORFINA (relajan el infundíbulo) 5) Si no responde: FÍSTULA DE BLALOCK-TAUSSIG (SUBCLAVIA DERECHA → PULMONAR DERECHA).",
   ["Definitiva: cierre de la CIV con parche + ampliación de la salida pulmonar, programada a los 4-6 MESES (antes si es grave)."],
   siglas=[("D→I", "de derecha a izquierda"), ("CIV", "comunicación interventricular")])
c2(D, T, "Truncus arterioso: qué es, clínica, plazo de cirugía y síndrome asociado.",
   "UNA SOLA ARTERIA sobre una CIV que da la aorta (con coronarias) y la pulmonar. ICC por HIPERAFLUJO pulmonar (al bajar la presión pulmonar tras nacer). CIRUGÍA ANTES DEL MES. A veces con DI GEORGE (sin timo ni paratiroides).",
   [], siglas=[("CIV", "comunicación interventricular"), ("ICC", "insuficiencia cardiaca congestiva")])
c2(D, T, "DVPAT (drenaje venoso pulmonar anómalo total): qué es, forma más frecuente, Rx, qué necesita para vivir, formas y tratamiento.",
   "Las VENAS PULMONARES drenan al lado DERECHO y la sangre vuelve al pulmón (MIR). Más frecuente: SUPRACARDIACA (a la VCS) → Rx en «8» o «MUÑECO DE NIEVE». Necesita una CIA. OBSTRUIDA = hipoxemia grave → URGENCIA QUIRÚRGICA; NO obstruida = ICC por sobrecarga derecha.",
   ["También puede drenar a la AD o a la cava inferior (infradiafragmática). Tratamiento: cirugía."],
   img=[RX], det="RN con ICC + Rx en «muñeco de nieve» = DVPAT supracardiaco.",
   siglas=[("VCS / AD", "vena cava superior / aurícula derecha"), ("CIA", "comunicación interauricular"), ("ICC", "insuficiencia cardiaca congestiva")])
c2(D, T, "Anomalía de Ebstein: qué la define, cómo quedan VD y AD, asociaciones, clínica, pronóstico, ECG y tratamiento.",
   "Implantación BAJA de la TRICÚSPIDE (sobre todo el VELO SEPTAL) → VD PEQUEÑO y AD GIGANTE. Casi siempre INSUFICIENCIA TRICÚSPIDE; suele asociar CIA y vías accesorias (WPW). IC derecha con hipoaflujo pulmonar (+ cianosis si CIA); pronóstico = hipoplasia del VD.",
   ["ECG: ONDAS P ALTAS Y PICUDAS (AD grande) ± ONDAS DELTA (WPW). Rx: cardiomegalia por la AD.",
    "Tratamiento: reparar/sustituir la tricúspide + reconstruir el VD ± ablación; si el VD es muy hipoplásico: Blalock-Taussig y luego Glenn + Fontan."],
   img=["CD_T13_fig9_ECG_Ebstein_WPW.jpg"], mnemo="«Ebstein = tricúspide en el sótano»: VD pequeño, AD enorme, P picudas y WPW.",
   siglas=[VV, ("AD", "aurícula derecha"), ("CIA", "comunicación interauricular"), ("WPW", "Wolff-Parkinson-White")])
c2(D, T, "Rx de tórax típicas de las cardiopatías congénitas (fig. 10): zueco, huevo y muñeco de nieve.",
   "ZUECO = FALLOT (hipoaflujo). HUEVO colgado de un hilo = TGV (plétora). MUÑECO DE NIEVE / «8» = DVPAT supracardiaco.",
   [], img=[RX], siglas=[("TGV", "transposición de grandes vasos"), ("DVPAT", "drenaje venoso pulmonar anómalo total")])
case(D, "CD_T13 B4 caso", "Caso (MIR 2022 #90, reescrita) · Tetralogía de Fallot. Señala la INCORRECTA:",
     ["A) En la prueba de hiperoxia con O₂ al 100 % la saturación apenas sube", "B) Es típico el hiperaflujo sanguíneo pulmonar", "C) Ante la sospecha debe darse pronto PGE1", "D) La silueta tiene la típica forma de bota (zueco)"],
     "B) Falsa: el Fallot tiene HIPOAFLUJO pulmonar (la estenosis infundibular deja pasar poca sangre al pulmón).",
     ["A verdadera: en la cianosis de causa CARDIACA, el O₂ al 100 % apenas sube la saturación (la sangre se salta el pulmón por el shunt); si la causa fuera PULMONAR, sí subiría.",
      "C verdadera: la PGE1 mantiene el ductus abierto y lleva sangre al pulmón en las cianóticas graves, como puente a la cirugía. D verdadera: zueco."],
     img=[RX], siglas=[("PGE1", "prostaglandina E1")])

save('cards_t13b4.json')
print(len(cards))
