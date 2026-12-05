# -*- coding: utf-8 -*-
# OR T1 B7 (2 dic): tumores y traumatismos del oído medio + anatomía del facial. Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.OR)
P = "MIR::Otorrinolaringologia::(Top 01) T1 Oído::"
D = P + "B7 Tumores, traumatismos y nervio facial"
V = P + "B2b Valores normales (por grupos)"
T = "OR_T1 B7"
CAE = ("CAE", "conducto auditivo externo")
CAI = ("CAI", "conducto auditivo interno")
TCRM = ("TC / RM", "tomografía computarizada / resonancia magnética")
LCR = ("LCR", "líquido cefalorraquídeo")
ACU = "Hipoacusia de TRANSMISIÓN: Rinne − y Weber al oído enfermo. De PERCEPCIÓN: Rinne + y Weber al sano (B1-B2)."

c2(D, T, "Otosclerosis: ¿qué enfermedades sistémicas la IMITAN y por qué?",
   "Paget, osteítis fibrosa, osteogénesis imperfecta y enfermedades hereditarias ligadas al cromosoma X (MIR): también FIJAN LA PLATINA DEL ESTRIBO.",
   ["La platina fija no transmite la vibración a la ventana oval → hipoacusia de transmisión con tímpano normal, igual que la otosclerosis."],
   mnemo="«PO-OX»: Paget, Osteítis fibrosa, Osteogénesis imperfecta, ligadas al X.",
   recuerda="Otosclerosis = hueso nuevo en la ventana oval que fija el estribo; muesca de Carhart en 2000 Hz (B6).")
c2(D, T, "Timpanoesclerosis: qué es, causa y tipo de hipoacusia.",
   "SECUELA de otitis de REPETICIÓN: PLACAS DE CALCIO en el tímpano y alrededor de la cadena osicular → hipoacusia de TRANSMISIÓN importante.",
   ["La cadena de huesecillos se vuelve rígida y no vibra bien."], recuerda=ACU)
c2(D, T, "Glomus yugulotimpánico (MIR 13, 140): otros nombres, frecuencia, sexo, origen y si da metástasis.",
   "Tumor MÁS FRECUENTE del OÍDO MEDIO; BENIGNO; MUJERES 5:1; nace de las células PARAGANGLIONARES de la CRESTA NEURAL; NO da metástasis.",
   ["Sinónimos: tumor glómico, quemodectoma, paraganglioma.",
    "En el 10 % se asocia a tumores en otras localizaciones."],
   img=["OR_T1_fig28_glomus.jpg"])
c2(D, T, "Glomus TIMPÁNICO vs glomus YUGULAR: clínica de cada uno (pares del foramen yugular y su síntoma).",
   "TIMPÁNICO: hipoacusia de transmisión + ACÚFENO PULSÁTIL UNILATERAL + inestabilidad + parálisis facial. YUGULAR: síndrome del FORAMEN YUGULAR (IX, X, XI).",
   ["IX glosofaríngeo → alteraciones al TRAGAR · X vago → DISFONÍA · XI espinal → no ELEVA bien el HOMBRO.",
    "Si afecta además al XII (hipogloso): atrofia de media lengua, disartria; paladar desviado al lado SANO."],
   img=["OR_T1_fig28_glomus.jpg"], det="Mujer + acúfeno pulsátil unilateral + masa roja que late tras el tímpano = glomus.",
   mnemo="«Tragar-Hablar-Hombro» = IX-X-XI, en orden.")
c2(D, T, "Glomus yugulotimpánico: otoscopia, pruebas de imagen y tratamiento de elección.",
   "Otoscopia: masa ROJA y PULSÁTIL detrás del tímpano. Imagen: TC, RM y ANGIOGRAFÍA del golfo de la yugular. Tratamiento: EMBOLIZACIÓN y después EXÉRESIS quirúrgica.",
   ["Se emboliza antes para que no sangre (tumor muy vascular).",
    "RT en pacientes mayores o en resecciones incompletas."],
   pista="Masa roja pulsátil → NO biopsiar en consulta (dato general: sangra mucho); embolizar + cirugía.",
   img=["OR_T1_fig28_glomus.jpg"], siglas=[TCRM, ("RT", "radioterapia")])
c2(D, T, "Tumor MALIGNO más frecuente del oído medio en el adulto y en el niño. Clínica, diagnóstico, tratamiento y pronóstico del del adulto.",
   "Adulto: CARCINOMA EPIDERMOIDE. Niño: RABDOMIOSARCOMA.",
   ["Carcinoma: otalgia, OTORREA SANGUINOLENTA y FÉTIDA, hipoacusia de transmisión, parálisis facial, inestabilidad; masa en el oído medio.",
    "Biopsia + TC (extensión). Petrosectomía + RT. Pronóstico MALO."],
   siglas=[TCRM, ("RT", "radioterapia")])
c2(D, T, "Barotrauma: causa, otoscopia y tratamiento según afecte solo al oído medio o también al interno.",
   "Solo OÍDO MEDIO (taponamiento, otalgia, acúfenos): ANTIINFLAMATORIOS + VASOCONSTRICTORES. OÍDO INTERNO (hipoacusia neurosensorial/cofosis + vértigo): se AÑADEN CORTICOIDES + reposo + sintomático.",
   ["Causa: aumento de presión no compensado por la trompa de Eustaquio (buceo, avión).",
    "Otoscopia: desde tímpano enrojecido a HEMOTÍMPANO (sangre detrás del tímpano, se ve azul oscuro) o perforación."],
   img=["OR_T1_fig27_hemotimpano_barotrauma.jpg"],
   trampa="Si oye bien y no tiene vértigo, NO lleva corticoides: el corticoide es para cuando llega al oído interno.",
   siglas=[("Cofosis", "sordera total")])
c2(D, T, "Perforación timpánica TRAUMÁTICA: causas, clínica, tratamiento y qué hacer al mes y a los 3 meses.",
   "Tratamiento EXPECTANTE (MIR): el 90 % CIERRAN SOLAS. Evitar que entre agua (± antibiótico tópico). Al MES sin cerrar → REAVIVAR BORDES; a los 3 MESES → MIRINGOPLASTIA.",
   ["Causas: sobrepresión (bofetada, explosión, buceo, irrigación, cuerpos extraños).",
    "Clínica: otalgia, otorragia, hipoacusia de transmisión; perforación con restos hemáticos en el CAE."],
   recuerda="Perforación AGUDA = bordes irregulares; CRÓNICA (OMC simple) = bordes lisos (MIR 25, 55, B5).",
   siglas=[CAE, ("OMC", "otitis media crónica")])
c2(D, T, "Fracturas de peñasco: LONGITUDINAL vs TRANSVERSAL (frecuencia, oído afectado, tímpano, facial, vértigo y licuorrea).",
   "LONGITUDINAL (la MÁS FRECUENTE): oído MEDIO → TRANSMISIÓN (MIR); tímpano ROTO (otorragia) + ESCALÓN en CAE; facial RARA; sin vértigo; OTOLICUORREA. TRANSVERSAL (rara): oído INTERNO → PERCEPCIÓN; tímpano ÍNTEGRO con HEMOTÍMPANO; facial FRECUENTE; vértigo con nistagmo al lado SANO; RINOLICUORREA.",
   ["Mejor prueba: TC."],
   img=["OR_T1_tabla5_fracturas_penasco.png", "OR_T1_fig29_fractura_longitudinal.png", "OR_T1_fig30_fractura_transversal.png"],
   mnemo="«La TRANSversal TRAspasa al oído interno»: percepción, vértigo y facial, con el tímpano entero (azul).",
   det="TCE + otorragia + escalón en CAE + sordera de transmisión = longitudinal.",
   siglas=[CAE, ("TCE", "traumatismo craneoencefálico"), ("Licuorrea", "salida de LCR")])
c2(D, T, "Fractura OBLICUA de peñasco: ¿qué la caracteriza? ¿Y cómo se ven las fracturas de mastoides en la figura 31?",
   "En la OBLICUA la PARÁLISIS FACIAL aparece prácticamente SIEMPRE; puede dar cualquier síntoma de la longitudinal o de la transversal.",
   ["Fig. 31: A = trazo TRANSVERSAL que cruza el laberinto; B = trazo LONGITUDINAL a lo largo del hueso."],
   img=["OR_T1_fig31_fracturas_mastoides.png"])
c2(D, T, "Fracturas de peñasco: tratamiento de cada complicación (hipoacusia, cofosis bilateral, parálisis facial, desgarro y fístula de LCR).",
   "La mayoría NO precisa tratamiento. Parálisis facial COMPLETA e INMEDIATA → REVISIÓN QUIRÚRGICA; DIFERIDA o INCOMPLETA → CONSERVADOR (alta recuperación espontánea).",
   ["Transmisión persistente → revisar la cadena osicular. COFOSIS BILATERAL postraumática → buena indicación de IMPLANTE COCLEAR.",
    "Desgarro o comunicación con el exterior → profilaxis antibiótica. Fístula de LCR → reposo, drenaje de LCR y cirugía si no basta."],
   pista="«Completa + inmediata» = el nervio está cortado o pinzado por el hueso → quirófano.",
   siglas=[LCR, ("Cofosis", "sordera total")])
c2(D, T, "Nervio facial (VII): recorrido intraóseo, funciones y sus 2 raíces.",
   "Es el par con MAYOR RECORRIDO INTRAÓSEO (MIR 15, 202): en el temporal, del CAI al AGUJERO ESTILOMASTOIDEO.",
   ["Funciones: MOTOR de la cara (MIR), sensibilidad de la parte externa del CAE (ZONA DE RAMSAY HUNT), parasimpático salivar y lacrimonasal.",
    "Raíces: VII propio (motor + parasimpático salivar) + nervio INTERMEDIARIO DE WRISBERG (sensitivo + parasimpático lacrimonasal).",
    "3 porciones (laberíntica, timpánica, mastoidea) separadas por 2 codos; en el 1.º está el GANGLIO GENICULADO."],
   siglas=[CAE, CAI])
c2(D, T, "Ramas del facial dentro del peñasco, en orden: dónde salen y función de cada una. ¿Qué es la algiacusia?",
   "1) PETROSO SUPERFICIAL MAYOR (1.er codo) → LÁGRIMA. 2) ESTAPEDIAL (2.º codo) → músculo del estribo y REFLEJO ESTAPEDIAL. 3) CUERDA DEL TÍMPANO (3.ª porción) → GUSTO 2/3 anteriores de la lengua + saliva submaxilar y sublingual.",
   ["ALGIACUSIA: los ruidos fuertes DUELEN porque falta el reflejo estapedial (lesión del estapedial).",
    "Fig. 32: línea naranja → ojo (lágrima); línea negra → lengua (cuerda del tímpano); músculo del estribo en el 2.º codo."],
   img=["OR_T1_fig32_recorrido_facial.png"], mnemo="De arriba abajo: «LLORA, OYE, SABOREA».")
c2(D, T, "Porción EXTRACRANEAL del facial: qué rama da al salir y cómo se divide.",
   "Al salir por el agujero estilomastoideo da la RAMA DE RAMSAY HUNT (sensitiva del pabellón); luego atraviesa la PARÓTIDA y se divide en TEMPOROFACIAL (superior) y CERVICOFACIAL (inferior).",
   [], img=["OR_T1_fig32_recorrido_facial.png"])
c2(V, "OR_T1 B7 valores", "Números clave · GRUPO 11 · TUMORES y TRAUMAS DEL OÍDO MEDIO: sexo del glomus, % de tumores asociados, % de perforaciones que cierran solas y plazos de la perforación.",
   "Glomus mujeres 5:1; 10 % con tumores en otras localizaciones; perforación traumática: 90 % cierra sola, al MES reavivar bordes, a los 3 MESES miringoplastia.",
   ["Valores normales: audiometría 0-20 dB; tímpano gris perlado, translúcido, con triángulo luminoso."])

# ---- Casos (falladas con explicación paso a paso) ----
case(D, "OR_T1 B7 caso", "Caso (propia) · Buceador de 30 años: al salir del agua, taponamiento, otalgia y acúfeno derechos; OYE BIEN y NO tiene vértigo. Tímpano entero, azul oscuro. ¿Tratamiento?",
     ["A) Amoxicilina oral + miringotomía", "B) Antiinflamatorios + vasoconstrictores", "C) Corticoides sistémicos + reposo absoluto", "D) Miringoplastia urgente"],
     "B) Antiinflamatorios + vasoconstrictores (barotrauma solo de oído MEDIO).",
     ["Paso 1: buceo + taponamiento = barotrauma. Paso 2: tímpano azul = hemotímpano. Paso 3: oye bien y sin vértigo → el oído INTERNO está sano.",
     "C solo si llega al oído interno (sordera neurosensorial o vértigo). A: no es una OMA. D: no hay perforación."],
     fimg=["OR_T1_fig27_hemotimpano_barotrauma.jpg"])
case(D, "OR_T1 B7 caso", "Caso (propia, patrón MIR 13, 140) · Mujer de 45 años: oye su pulso en el oído izquierdo e hipoacusia (Rinne − OI, Weber al OI). Masa roja que late tras el tímpano. ¿Lo más correcto?",
     ["A) Colesteatoma: cirugía", "B) Glomus timpánico: TC y RM, embolización y cirugía", "C) OMA: amoxicilina", "D) Carcinoma epidermoide: biopsia en consulta"],
     "B) Glomus timpánico → TC/RM, embolización y exéresis.",
     ["Acúfeno PULSÁTIL + masa ROJA que late = glomus. Colesteatoma = escamas blancas y otorrea fétida. D: no se biopsia una masa vascular."],
     fimg=["OR_T1_fig28_glomus.jpg"], siglas=[("OI", "oído izquierdo"), TCRM, ("OMA", "otitis media aguda")])
case(D, "OR_T1 B7 caso", "Caso (propia) · Tras una caída: otorragia izquierda, ESCALÓN en el CAE, oye menos, sin vértigo. ¿Qué es CIERTO?",
     ["A) Es el tipo de fractura de peñasco menos frecuente", "B) Lo esperable es que tenga parálisis facial", "C) Rinne negativo en el OI y Weber hacia el OI", "D) Si pierde LCR, saldrá por la nariz"],
     "C) Fractura LONGITUDINAL → hipoacusia de TRANSMISIÓN: Rinne − y Weber al oído enfermo.",
     ["Otorragia + escalón + sin vértigo = longitudinal (oído medio).",
      "A falsa: la longitudinal es la MÁS frecuente. B: el facial es raro en la longitudinal. D: en la longitudinal la licuorrea es por el OÍDO."],
     recuerda=ACU, siglas=[CAE, LCR, ("OI", "oído izquierdo")])
case(D, "OR_T1 B7 caso", "Caso (propia) · Tras un TCE, parálisis facial COMPLETA desde el primer momento; la TC muestra fractura de peñasco. ¿Qué haces?",
     ["A) Corticoides y esperar, casi todas se recuperan", "B) Revisión quirúrgica del nervio facial", "C) Esperar 6 meses", "D) Toxina botulínica en el lado sano"],
     "B) Revisión quirúrgica.",
     ["COMPLETA + INMEDIATA = el hueso ha cortado o pinzado el nervio → cirugía.",
      "A es lo correcto solo si es DIFERIDA o INCOMPLETA (alta recuperación espontánea)."],
     siglas=[("TCE", "traumatismo craneoencefálico"), ("TC", "tomografía computarizada")])

save('cards_b7.json')
print(len(cards))
