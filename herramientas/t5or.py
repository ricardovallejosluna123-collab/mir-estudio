# -*- coding: utf-8 -*-
# OR T5 express (4 dic): glándulas salivales y masas cervicales. Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.OR)
lib2.AUTO.update({"PAAF": "punción-aspiración con aguja fina", "RT": "radioterapia"})
D = "MIR::Otorrinolaringologia::(Top 06) T5 Glandulas salivales y masas cervicales::B1 Express"
T = "OR_T5 B1"
c2(D, T, "Parótida vs submaxilar: tipo de saliva, conducto, dónde desemboca e inervación.",
   "PARÓTIDA: saliva SEROSA; conducto de STENON frente al 2.º MOLAR SUPERIOR; secreción por el IX PAR (glosofaríngeo). SUBMAXILAR: saliva ESPESA (seromucosa); conducto de WHARTON junto al FRENILLO lingual; secreción por el VII PAR (cuerda del tímpano).", [])
c2(D, T, "SIALOLITIASIS: glándula más afectada y por qué, clínica, diagnóstico y tratamiento.",
   "90 % en la SUBMAXILAR (conducto LARGO que SUBE + saliva ESPESA y ALCALINA). CÓLICO al EMPEZAR A COMER: dolor e hinchazón que ceden en minutos u horas. Diagnóstico CLÍNICO (sialografía CONTRAINDICADA en fase aguda). Tratamiento: HIDRATACIÓN, sialogogos, antibiótico si se infecta; si se repite, quitar el cálculo o la glándula.",
   ["💡 Al comer la glándula fabrica saliva de golpe, pero el cálculo tapa la salida → se hincha contra el tapón.", "RÁNULA: quiste de la SUBLINGUAL en el suelo de la boca."],
   det="Dolor + hinchazón DEBAJO de la mandíbula al comer = cálculo en la SUBMAXILAR.")
c2(D, T, "Síndrome de FREY: cuándo aparece, clínica, por qué ocurre y tratamiento.",
   "Tras una PAROTIDECTOMÍA: al COMER, la piel preauricular SUDA, se pone ROJA y duele (MIR 18, 126). Tratamiento: TOXINA BOTULÍNICA en la piel.",
   ["💡 Las fibras parasimpáticas que mandaban «fabrica saliva» se regeneran mal y llegan a las GLÁNDULAS DEL SUDOR → al comer, suda. La toxina bloquea la acetilcolina."],
   trampa="No es recidiva tumoral ni infección: no reoperar ni dar antibiótico.")
c2(D, T, "Síndromes oculosalivales: Sjögren, Mikulicz y Heerfordt.",
   "SJÖGREN: boca y ojos SECOS + glándulas hinchadas BILATERALES. MIKULICZ: hinchazón bilateral de glándulas salivales y LAGRIMALES («facies de hurón»), idiopático o con LINFOMA B. HEERFORDT (sarcoidosis): FIEBRE + UVEÍTIS + PAROTIDITIS + PARÁLISIS FACIAL.", [])
c2(D, T, "Tumores salivales: regla del tamaño y signo de malignidad. ¿Por qué?",
   "CUANTO MÁS PEQUEÑA la glándula, MÁS probable que el tumor sea MALIGNO. Signo clave: PARÁLISIS FACIAL (también invasión de piel o ganglios).",
   ["💡 Regla: la parótida es grande y casi todos sus tumores son adenomas pleomorfos; en las glándulas pequeñas los benignos son raros → más proporción de malignos.",
    "💡 El nervio FACIAL ATRAVIESA la parótida: el benigno lo EMPUJA (con cápsula), el maligno lo INVADE → parótida + parálisis facial = maligno."],
   img=["OR_T5_recuerda_glandula_pequena.png"])
c2(D, T, "Tumores salivales BENIGNOS: adenoma pleomorfo y Warthin (paciente, glándula, datos y tratamiento).",
   "ADENOMA PLEOMORFO (tumor mixto): el MÁS FRECUENTE de todos (80 %), MUJER, en la PARÓTIDA (MIR 20, 54), indoloro, crecimiento lento → PAROTIDECTOMÍA SUPERFICIAL; se maligniza un 3 %. WARTHIN: ANCIANO (fumador), parótida, BILATERAL en el 15 %, NO se maligniza.",
   [], img=["OR_T5_fig1_adenoma_pleomorfo.png"])
c2(D, T, "Tumores salivales MALIGNOS: el más frecuente de la parótida, el de la submaxilar y glándulas menores, y el dato típico de cada uno.",
   "MUCOEPIDERMOIDE: el maligno más frecuente de la PARÓTIDA (y del total). ADENOIDE QUÍSTICO (cilindroma): el maligno más frecuente de la SUBMAXILAR y de las glándulas MENORES (sobre todo el PALADAR); crece por los NERVIOS → PARÁLISIS FACIAL (MIR 24, 55; MIR 26, 81); metástasis en PULMÓN. EPIDERMOIDE: raro, agresivo, parálisis facial precoz.",
   [], mnemo="«Adenoide quístico: se Arrastra por los nervios y vive en las glándulas pequeñas».",
   trampa="«Tumor MÁS frecuente» = adenoma pleomorfo (benigno); «MALIGNO más frecuente» = mucoepidermoide. Lee bien si preguntan por todos o solo los malignos.")
c2(D, T, "Tumores salivales: diagnóstico y tratamiento (benigno vs maligno, y cuándo radioterapia).",
   "Diagnóstico: PAAF + ecografía o TC. BENIGNO de parótida: parotidectomía SUPERFICIAL. MALIGNO: quitar TODA la glándula (± vaciamiento si hay ganglios) + RT DESPUÉS si es de ALTO GRADO, tiene GANGLIOS o BORDES afectados (MIR 22, 157).", [])
c2(D, T, "QUISTE TIROGLOSO: localización, signo típico, prueba antes de operar y cirugía. ¿Por qué sube al tragar?",
   "Lesión congénita MÁS FRECUENTE del cuello; LÍNEA MEDIA entre hioides y tiroides; SUBE AL TRAGAR y al SACAR LA LENGUA. Antes de operar: GAMMAGRAFÍA (puede ser el único tiroides). Se quita con el CENTRO DEL HIOIDES (si no, recidiva = operación de Sistrunk).",
   ["💡 El tiroides nace en la base de la lengua y baja dejando un conducto que atraviesa el hioides; el quiste queda unido a lengua e hioides."],
   img=["OR_T5_fig2_quiste_tirogloso.png"])
c2(D, T, "Masas cervicales LATERALES: quiste branquial y paraganglioma carotídeo.",
   "QUISTE BRANQUIAL: lateral, casi siempre del 2.º ARCO (delante del esternocleidomastoideo) → cirugía. PARAGANGLIOMA CAROTÍDEO: masa PULSÁTIL que se mueve a los LADOS pero NO arriba y abajo.",
   [], img=["OR_T5_fig3_quiste_branquial_RM.png"])
c2(D, T, "Adulto con GANGLIO cervical DURO, fijo e indoloro sin tumor visible: pasos.",
   "Pensar en METÁSTASIS → PAAF (NUNCA biopsia abierta del ganglio: disemina el tumor). Si es maligno y no se ve el origen: PANENDOSCOPIA con biopsias de CAVUM, AMÍGDALA, BASE DE LA LENGUA y SENO PIRIFORME (el 95 % viene de cabeza y cuello). Tratamiento: vaciamiento + radioterapia.", [])
case(D, T + " caso", "Caso (MIR 2020 #54, reescrita) · Sobre los tumores de las glándulas salivales:",
     ["A) El adenoide quístico es el más frecuente y asienta en la parótida", "B) El adenoide quístico es el más frecuente y asienta en la submaxilar", "C) El ADENOMA PLEOMORFO es el más frecuente y asienta en la PARÓTIDA", "D) El adenoma pleomorfo es el más frecuente y asienta en la submaxilar"],
     "C) ADENOMA PLEOMORFO en la PARÓTIDA.",
     ["Paso a paso: «el tumor MÁS frecuente» incluye benignos y malignos → el ADENOMA PLEOMORFO (80 %). La glándula más afectada es la PARÓTIDA.",
      "A y B: el adenoide quístico es MALIGNO; es el maligno más frecuente de la submaxilar y de las glándulas menores, no el tumor más frecuente en general. D: glándula equivocada."])
case(D, T + " caso", "Caso (MIR 2024 #55, reescrita) · El carcinoma adenoide quístico:",
     ["A) Es el maligno más frecuente de las glándulas salivales", "B) Nunca afecta a las glándulas menores del paladar", "C) Puede dar PARÁLISIS FACIAL por su NEUROTROPISMO", "D) Se trata con radioterapia como primera opción"],
     "C) PARÁLISIS FACIAL por neurotropismo.",
     ["Crece siguiendo los nervios (invasión perineural). A: el maligno más frecuente es el mucoepidermoide. B: el paladar es su localización típica en glándulas menores. D: el tratamiento es CIRUGÍA (± RT después)."])
case(D, T + " caso", "Caso (MIR 2018 #126, reescrita) · Hombre de 47 años operado hace 6 meses de un adenoma pleomorfo parotídeo (parotidectomía). Al masticar tiene dolor, SUDOR y enrojecimiento preauricular. ¿Tratamiento de elección?",
     ["A) Parotidectomía total por sospecha de recidiva", "B) Pregabalina", "C) TOXINA BOTULÍNICA intradérmica", "D) Antibiótico de amplio espectro"],
     "C) TOXINA BOTULÍNICA (síndrome de Frey).",
     ["Operado de parótida + sudor al comer = Frey (reinervación errónea hacia glándulas sudoríparas). La toxina bloquea la acetilcolina."])
save('cards_t5or.json')
print(len(cards))
