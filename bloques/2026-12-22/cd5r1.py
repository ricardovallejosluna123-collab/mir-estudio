# -*- coding: utf-8 -*-
# CD T5 Repaso 1: el mazo T5 ya tiene >120 tarjetas (clasificación FEVI 2026, izq/dcha, Framingham, péptidos…): solo fallos, dudas y lo nuevo del Libro Gordo.
import sys; RAIZ='/home/claude/mir-estudio'; sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"IC":"insuficiencia cardiaca","FEVI":"fracción de eyección del ventrículo izquierdo","NT-proBNP":"péptido que el corazón suelta cuando se estira","ECG":"electrocardiograma","EPOC":"enfermedad pulmonar obstructiva crónica"})
D="MIR::Cardiologia::(Top 02) T5 Insuficiencia cardiaca";T="CD_T5 R1";RS=" reserva suspender_claude"
case(D,T+" caso fallo repe","Pregunta (MIR 2021 #128, reescrita) · ¿Qué dato es característico de la insuficiencia cardiaca con FEVI PRESERVADA (≥ 50 %)?",
 ["A) Predomina en hombres jóvenes","B) La fibrilación auricular se tolera bien","C) La mortalidad al año es menor del 5 %","D) Se asocia sobre todo a hipertensión"],"D) SE ASOCIA SOBRE TODO A HIPERTENSIÓN.",
 ["Paso a paso: años de tensión alta → el ventrículo se hace GRUESO → no se relaja → IC con FEVI normal","C) fue tu respuesta y es la trampa: «FEVI normal» suena a leve, pero el pronóstico es MALO, parecido al de la reducida","A) se descarta: es la MUJER MAYOR hipertensa","B) se descarta: la tolera MUY MAL, porque necesita la contracción de la aurícula para llenarse"],
 pista="FEVI preservada = el corazón de Hulk: fuerte y grueso, pero rígido.",img=["CD_T5_reducida_vs_preservada.png"])
case(D,T+" caso fallo repe","Caso (MIR 2019 #69, reescrita) · Mujer de 81 años con obesidad, hipertensión y enfermedad renal crónica. Disnea de reposo, 180/100 mmHg, saturación 87 % (normal ≥ 95), arritmia a 110 lpm, crepitantes hasta campos medios y edemas. ¿Qué afirmación es INCORRECTA?",
 ["A) Necesita oxígeno, furosemida y nitroglicerina","B) Hay que vigilar la función renal, porque marca el pronóstico","C) Una apnea del sueño podría estar agravando el cuadro","D) Por la obesidad, lo esperable es un NT-proBNP normal"],"D) ES LA INCORRECTA: el NT-proBNP estará ALTO.",
 ["Paso a paso: disnea de reposo + crepitantes + tensión alta = edema agudo de pulmón → corazón muy estirado → péptidos ALTOS","La obesidad los baja «un poco», pero no los normaliza. Además es mayor, tiene arritmia y falla el riñón: todo eso los SUBE","C) fue tu respuesta y es CIERTA: obesidad + hipertensión → apnea del sueño, que sube la tensión y sobrecarga el corazón","A) y B) también son ciertas"],
 pista="Edema agudo de pulmón = péptidos altos, aunque sea obeso.")
case(D,T+" caso fallo","Caso (propia) · Mujer de 35 años con palpitaciones, calor, disnea de esfuerzo y pérdida de peso. Piel caliente, 124 lpm, pulso saltón y edemas. FEVI 68 % (normal ≥ 50) y gasto cardiaco muy AUMENTADO. ¿Causa más probable?",
 ["A) Hipertiroidismo","B) Miocardiopatía dilatada","C) Estenosis aórtica","D) Pericarditis constrictiva"],"A) HIPERTIROIDISMO: IC de GASTO ALTO.",
 ["Paso a paso: gasto MUY ALTO + piel CALIENTE → solo valen causas de gasto alto → pierde peso y tiene calor = tiroides","C) fue tu respuesta; se descarta: la válvula cerrada da gasto BAJO y pulso PEQUEÑO y lento, no saltón","B) se descarta: tendría la FEVI baja","D) se descarta: el corazón no se llena y el gasto es BAJO"],
 pista="IC + piel caliente + pulso saltón → gasto alto. 🧠 «BERI-BERI, gasto VERY-VERY alto»; también anemia, fístulas, sepsis y embarazo.")
case(D,T+" caso duda","Caso (propia) · Hombre de 66 años con EPOC, disnea progresiva de 3 meses y edemas leves. Sin ortopnea ni yugulares ingurgitadas. ECG normal y NT-proBNP 70 pg/ml (corte < 125). ¿Qué haces?",
 ["A) Diagnosticar una IC con FEVI preservada","B) Empezar furosemida y revisarlo en un mes","C) Pedir una coronariografía preferente","D) Buscar otra causa de la disnea"],"D) BUSCAR OTRA CAUSA: con ECG y péptidos normales, la IC queda casi descartada.",
 ["El péptido sirve sobre todo para DESCARTAR","C) se descarta: no hay dolor ni datos de isquemia","A) se descarta: necesita péptidos altos o datos en el eco","B) se descarta: trataría algo no demostrado","Excepción: si la sospecha clínica es MUY alta, se hace el ecocardiograma aunque el péptido sea normal"],img=["CD_T5_fig5_algoritmo_diagnostico.png"])
case(D,T+" caso fallo","Caso (propia, con imagen) · Hombre de 74 años con un infarto previo que se despierta de madrugada ahogándose, con esputo rosado y crepitantes en todo el tórax. Mira la radiografía. ¿Qué signo ves y cuál es el diagnóstico?",
 ["A) Joroba de Hampton: infarto pulmonar","B) Alas de mariposa: edema agudo de pulmón","C) Panal: fibrosis pulmonar","D) Broncograma en un lóbulo: neumonía"],"B) ALAS DE MARIPOSA: edema agudo de pulmón.",
 ["Dónde mirar: 1) ¿un lado o los DOS? Los dos, alrededor de los hilios 2) ¿el corazón? GRANDE 3) la historia: de golpe y con un infarto previo","A) se descarta: es una mancha pequeña pegada a la pleura","C) se descarta: son quistes pegados a la pleura, y va lento","D) se descarta: un solo lado y con fiebre"],
 fimg=["CD_T5_fig4_EAP.png"],img=["CD_T5_fig4_EAP_anotada.png"],pista="Dos lados + corazón grande = LÍQUIDO. Un lado + fiebre = NEUMONÍA.")
case(D,T+" caso duda","Caso (MIR 2025 #99, reescrita) · Mujer de 66 años asintomática. ECG con bloqueo completo de rama IZQUIERDA, QRS 150 ms (normal < 120). ¿Qué implica SIEMPRE?",
 ["A) Isquemia aguda","B) Contracción asíncrona de los ventrículos","C) Miocardiopatía dilatada","D) Disociación entre aurículas y ventrículos"],"B) ASINCRONÍA: un ventrículo se contrae antes que el otro.",
 ["Es la base del RESINCRONIZADOR","A) se descarta: solo si es nuevo y hay dolor","C) se descarta: puede haberla, pero no siempre","D) se descarta: eso es el bloqueo auriculoventricular completo"])
c2(D,T+" duda","Insuficiencia cardiaca: ¿la VASOPRESINA (hormona antidiurética) está activada o inhibida, y qué provoca?",
 "ACTIVADA: retiene AGUA y baja el sodio de la sangre.",["Es la trampa del MIR 2018 #70: «inhibición de la vasopresina» es FALSO","Las otras adaptaciones: simpático, renina-angiotensina-aldosterona e hipertrofia"])
c2(D,T+RS,"Síndrome CARDIORRENAL: ¿por qué es falso que «se observa galope S1-S2»? (MIR 2022 #194)","El galope es un TERCER ruido (S3), a veces con S4. S1 y S2 son los ruidos NORMALES.",["Sí es cierto: causa multifactorial, empeora el pronóstico y la anemia agrava los síntomas"],img=["CD_T5_tabla2_cardiorrenal.png"])
c2(D,T+RS,"IC controlada por telemedicina: ¿qué dato obliga a citar al paciente? (MIR 2025 #183)","SUBIR DE PESO: + 2 kg en pocos días = está reteniendo líquido.",["Pequeños cambios de tensión, glucemia o pulso no obligan"])
save('/home/claude/mir-estudio/bloques/2026-12-22/cards_CD_T5_R1.json')
print(len(cards),'activas',len([c for c in cards if 'reserva' not in c[2]]))
