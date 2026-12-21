# -*- coding: utf-8 -*-
# CD T4 Repaso 1 (21 dic, corregido 18:33): casos 6/8 (fallos 13 y 14), teóricas 4/6 completas (5 mal; 4 y 6 incompletas).
# Repaso de un tema que ya tiene muchas tarjetas: solo lo fallado (4 activas) + «sorpresas» del Libro Gordo en reserva.
import sys,os; RAIZ=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"SCC":"síndrome coronario crónico","SCA":"síndrome coronario agudo","AAS":"ácido acetilsalicílico","AIT":"accidente isquémico transitorio","FEVI":"fracción de eyección del ventrículo izquierdo (normal ≥ 50 %)","IECA":"inhibidores de la enzima convertidora de angiotensina","ECG":"electrocardiograma"})
D="MIR::Cardiologia::(Top 01) T4 Cardiopatia isquemica::Repaso 1 Angina SCC revascularizacion y prevencion"
T="CD_T4 R1"; R=T+" reserva"
case(D,T+" caso fallada","Caso (propia) · Hombre de 44 años, fumador, con opresión torácica de 10 minutos siempre entre las 4 y las 6 de la MADRUGADA. Hace deporte SIN síntomas. En un episodio, el ECG muestra elevación del ST inferior que se NORMALIZA con nitroglicerina. Coronarias NORMALES. ¿Qué tratamiento crónico eliges?",
 ["A) Bisoprolol","B) Prasugrel durante 12 meses","C) Ivabradina","D) Amlodipino o diltiazem"],
 "D) CALCIOANTAGONISTA: es una angina VASOESPÁSTICA.",
 ["Paso a paso: reposo + madrugada + ST que sube y vuelve + coronarias normales = ESPASMO, no placa","Por qué calcioantagonista: relaja el músculo liso de la coronaria y evita el espasmo","A) se descarta: el betabloqueante deja actuar a los receptores alfa y EMPEORA el espasmo","B) se descarta (tu respuesta): el prasugrel es para el SCA, cuando se ROMPE una placa; aquí no hay placa","C) se descarta: solo frena el corazón, no evita el espasmo; y con diltiazem está contraindicada"],
 pista="Reposo + madrugada + coronarias normales → calcio SÍ, beta NO.")
case(D,T+" caso fallada repe","Caso (MIR 2018 #227, reescrita) · Tras un infarto con FEVI del 35 %, ¿cuál de estas medidas NO ha demostrado mejorar el pronóstico?",
 ["A) Betabloqueantes","B) IECA","C) Calcioantagonistas","D) Ejercicio físico dentro de un programa de rehabilitación"],
 "C) CALCIOANTAGONISTAS: alivian la angina, pero no alargan la vida.",
 ["A) y B) sí: con FEVI ≤ 40 % el betabloqueante y el IECA reducen la mortalidad","D) se descarta (tu respuesta): la rehabilitación cardiaca SÍ mejora el pronóstico","Trampa del MIR: preguntar qué mejora la SUPERVIVENCIA y poner un fármaco que solo mejora los SÍNTOMAS"],
 pista="Para vivir MÁS: AAS, estatina (e IECA o betabloqueante si toca). Para vivir MEJOR: calcioantagonistas y nitratos.")
c2(D,T+" repe","SCC (síndrome coronario crónico) SIN otras enfermedades: ¿qué 2 fármacos mejoran la SUPERVIVENCIA?",
 "AAS (o clopidogrel) + ESTATINA.",
 ["IECA: solo si además hay hipertensión, diabetes, enfermedad renal o FEVI baja (tú lo pusiste para todos)","iSGLT2 y aGLP1: si hay diabetes","Síntomas, NO supervivencia: nitroglicerina en la crisis; betabloqueantes o calcioantagonistas de base"],
 siglas=[("iSGLT2","inhibidores del cotransportador de sodio y glucosa tipo 2"),("aGLP1","agonistas del receptor de GLP-1")])
c2(D,T+" fallada","Paciente con SCA (síndrome coronario agudo) SIN contraindicaciones: ¿qué segundo antiagregante eliges, junto al AAS?",
 "PRASUGREL, durante 12 MESES.",
 ["NO prasugrel si: ictus o AIT previo (prohibido) o ≥ 75 años → TICAGRELOR","Ticagrelor: cada 12 horas; da disnea y bradicardia (es un efecto adverso, no la razón de elegirlo)","CLOPIDOGREL: riesgo alto de sangrado, toma anticoagulante, tras fibrinólisis y en el SCC con stent","Tu fallo: pusiste ticagrelor de primera elección; ticagrelor es la alternativa cuando el prasugrel no se puede usar"],
 pista="Prasugrel por defecto; «PRAS-ugrel se PARA con un ictus o a los 75».",img=["CD_T4_segundo_antiagregante.png"])
# ---- RESERVA (sorpresas del Libro Gordo)
c2(D,R+" sorpresa","Sorpresa (MIR 2020 #184) · ¿Qué isoenzima de la CPK (creatina fosfoquinasa) es del CEREBRO, cuál del MÚSCULO y cuál del CORAZÓN?",
 "BB = CEREBRO. MM = MÚSCULO esquelético. MB = CORAZÓN.",
 ["Hoy el infarto se diagnostica con TROPONINA; la CPK-MB es de apoyo","«B de Brain, M de Músculo»: dos B = cerebro, dos M = músculo, una de cada = corazón"])
c2(D,R+" sorpresa","Sorpresa (MIR 2019 #40) · ¿Por qué el AAS protege más frente a la trombosis que otros antiinflamatorios no esteroideos?",
 "Bloquea la COX-1 de la plaqueta de forma IRREVERSIBLE.",
 ["La plaqueta no tiene núcleo: no puede fabricar COX nueva, así que el efecto dura toda su vida (7-10 días)","Los demás antiinflamatorios la bloquean de forma reversible"],siglas=[("COX","ciclooxigenasa, enzima que activa la plaqueta")])
save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cards_CD_T4_R1.json'))
a=[c for c in cards if 'reserva' not in c[2]];print(len(cards),'total',len(a),'activas')
