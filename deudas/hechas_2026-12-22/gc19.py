# -*- coding: utf-8 -*-
# Deuda GC T19 B1-B2 (estudiado el 26 nov). Fuente: manual GC págs. 85-87, 10 preguntas del Libro Gordo y clase GO 2 (disgermimorris). 14 activas + reserva.
import sys,os; RAIZ='/home/claude/mir-estudio'; sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"FSH":"hormona foliculoestimulante","LH":"hormona luteinizante","TSH":"hormona estimulante del tiroides","GnRH":"hormona del hipotálamo que manda sobre la hipófisis","SOP":"síndrome de ovario poliquístico","DHT":"dihidrotestosterona","GH":"hormona de crecimiento","HTA":"hipertensión arterial"})
D="MIR::Ginecologia::(Top 03) T19 Amenorreas y diferenciacion sexual::"
D1=D+"B1 Amenorreas"; D2=D+"B2 Diferenciacion sexual"
T1="GC_T19 B1";T2="GC_T19 B2";RS=" reserva suspender_claude"
VN="FSH normal 3,5-12,5 y LH 2,4-12,6 en fase folicular"
c2(D1,T1+" repe","Amenorrea SECUNDARIA: di en orden los 5 pasos para encontrar la causa.",
 "1) EMBARAZO 2) TSH y PROLACTINA 3) Test de PROGESTERONA 4) ESTRÓGENOS + PROGESTERONA 5) FSH y LH",
 ["Si las gonadotropinas salen bajas, queda un 6.º paso: test de GnRH","El porqué: vas de lo más frecuente a lo más raro, y del útero hacia arriba (útero → ovario → hipófisis → hipotálamo)","Así lo preguntó el MIR: 2026 #51, 2024 #65, 2018 #91 y #98"],
 img=["GC_T19_fig1_algoritmo_amenorrea_secundaria.png"],pista="Es el esquema más rentable del tema: 4 preguntas en 10 años.")
c2(D1,T1+" repe","Amenorrea secundaria con estrógenos bajos: ¿qué significa una FSH ALTA y qué significa una FSH BAJA?",
 "FSH ALTA: falla el OVARIO. FSH BAJA: falla el MANDO (hipotálamo o hipófisis).",
 ["FSH alta: la hipófisis «grita» porque el ovario no contesta → fallo ovárico precoz, Turner","FSH baja: nadie da la orden → estrés, deporte intenso, anorexia, tumores, anticonceptivos"],
 pista="FSH muy alta en una mujer joven sin regla → fallo ovárico.")
case(D1,T1+" caso repe","Caso (MIR 2026 #51, reescrita) · Mujer de 35 años con periodos de 3 a 6 meses sin regla en el último año. FSH 80 U/l y LH 51 U/l ("+VN+"). ¿En qué piensas?",
 ["A) Amenorrea hipotalámica","B) Adenoma de hipófisis","C) Fallo ovárico prematuro","D) Síndrome de Kallman"],"C) FALLO OVÁRICO PREMATURO.",
 ["Paso a paso: FSH y LH muy altas → la hipófisis funciona y el que falla es el ovario → mujer joven = fallo prematuro","A), B) y D) se descartan por lo mismo: el problema está arriba y tendrían FSH y LH BAJAS"],pista="Gonadotropinas altas = ovario.")
case(D1,T1+" caso repe","Caso (MIR 2024 #65, reescrita) · Chica de 17 años, deportista de alto rendimiento, sin regla desde hace 7 meses. Tuvo una interrupción del embarazo a los 16. FSH y LH < 0,1 U/l ("+VN+"), estradiol < 5 pg/ml (bajo) y TSH 1,56 mU/l (normal 0,4-4). ¿Diagnóstico más probable?",
 ["A) Fallo ovárico prematuro","B) Síndrome de Asherman","C) Síndrome de Sheehan","D) Amenorrea hipotalámica funcional"],"D) AMENORREA HIPOTALÁMICA FUNCIONAL.",
 ["Paso a paso: FSH y LH bajísimas → el problema es central; deporte intenso → el hipotálamo se apaga","A) se descarta: tendría FSH alta","B) se descarta: el legrado es el cebo; en Asherman las hormonas son NORMALES, porque el daño está en el útero","C) se descarta: Sheehan aparece tras una hemorragia grave en el parto","Se pide resonancia para descartar un tumor"])
case(D1,T1+" caso repe","Caso (MIR 2018 #91, reescrita) · Mujer de 27 años con un año sin regla. No está embarazada. Estradiol bajo y prolactina 12 ng/ml (normal < 25). ¿Qué pides primero para saber de dónde viene el problema?",
 ["A) Resonancia de la hipófisis","B) FSH basal","C) Cariotipo","D) Estimulación con gonadotropina coriónica"],"B) FSH BASAL.",
 ["Alta → ovario. Baja → hipotálamo o hipófisis","A) se descarta: la resonancia va DESPUÉS, si la FSH sale baja","C) se descarta: se piensa sobre todo en la amenorrea primaria","D) se descarta: no sirve para localizar el origen"])
c2(D1,T1,"Amenorrea secundaria con TSH y prolactina normales. Das PROGESTERONA y tiene la regla: ¿qué le pasa? Y si no la tiene ni con ESTRÓGENOS + PROGESTERONA, ¿dónde está el problema?",
 "Con progesterona SÍ hay regla: ANOVULACIÓN (SOP). Ni con estrógenos + progesterona: ÚTERO o vagina (ASHERMAN).",
 ["El porqué: la progesterona solo hace sangrar si ya había estrógenos que engordaran el endometrio","Asherman: las paredes del útero se pegan (sinequias), sobre todo tras legrados repetidos"],det="Legrados + sin regla + hormonas normales → ASHERMAN.")
c2(D1,T1+" repe","¿Cuáles son las 3 causas más frecuentes de amenorrea PRIMARIA, en orden?",
 "1) TURNER 2) ROKITANSKY 3) MORRIS",["Turner: 45X0, talla baja","Rokitansky: 46XX, sin vagina","Morris: 46XY, con mamas y sin vello"],img=["GC_T19_recuerda_amenorrea_primaria.png"],mnemo="«TeRMo»: Turner, Rokitansky, Morris.")
# B2
c2(D2,T2+" repe","Chica con amenorrea primaria, TALLA BAJA y cuello alado: ¿qué síndrome es y con qué se confirma?",
 "Síndrome de TURNER. Se confirma con el CARIOTIPO: 45X0 (o mosaico 45X0/46XX).",
 ["Ovarios: cintillas fibrosas → estradiol bajo, FSH y LH altas","Corazón: COARTACIÓN DE AORTA. También riñón, tiroides y diabetes","Tratamiento: GH para la talla; estrógenos en la pubertad y después se añade progestágeno","Así lo preguntó el MIR: 2020 #45, 2017 #46 y #179"],
 recuerda="coartación de aorta = estrechez de la aorta; tensión alta en los brazos y baja en las piernas.",img=["GC_T19_cuadro_diferenciacion_sexual.png"])
case(D2,T2+" caso repe","Caso (MIR 2023 #157, reescrita) · Hombre de 24 años con ginecomastia, poco vello y testículos de 3 ml, firmes. Testosterona 257 ng/dl (normal > 350), LH 11 y FSH 24 mUI/ml (normal < 10). ¿Siguiente paso?",
 ["A) Biopsia testicular","B) Resonancia de hipófisis","C) Estudio del receptor de FSH","D) Cariotipo"],"D) CARIOTIPO: sospecha de KLINEFELTER (47XXY).",
 ["Paso a paso: testosterona baja + FSH y LH altas → falla el testículo; testes pequeños y duros + mamas → Klinefelter","A) se descarta: el cariotipo ya da el diagnóstico, sin pinchar","B) se descarta: la hipófisis responde bien, por eso FSH y LH están altas","C) se descarta: no explicaría este cuadro"],pista="Testes pequeños y duros + ginecomastia → 47XXY.")
case(D2,T2+" caso repe","Pregunta (MIR 2019 #30, con imagen) · Mira el cariotipo. ¿Cuál es el diagnóstico más probable?",
 ["A) Síndrome de Turner","B) Síndrome de Down","C) Síndrome de Klinefelter","D) Síndrome del maullido de gato"],"C) KLINEFELTER: 47XXY.",
 ["Dónde mirar: ve directo a los cromosomas SEXUALES, al final. Hay DOS X y UNA Y","A) se descarta: tendría una sola X y nada más","B) se descarta: habría TRES cromosomas 21","D) se descarta: al cromosoma 5 le falta un trozo del brazo corto"],fimg=["GC_T19_MIR2019_30_cariotipo.png"])
case(D2,T2+" caso repe","Pregunta (MIR 2022 #172, reescrita) · Sobre el síndrome de Klinefelter, ¿cuál es CORRECTA?",
 ["A) La testosterona mejora la fertilidad","B) Tienen más lupus que los demás varones","C) Las gonadotropinas suelen estar bajas","D) El cariotipo habitual es 45X0"],"B) TIENEN MÁS LUPUS (y más autoinmunidad en general).",
 ["También más diabetes, problemas de tiroides y CÁNCER DE MAMA","A) es falsa: la testosterona trata los síntomas, no la infertilidad","C) es falsa: están ALTAS, porque falla el testículo","D) es falsa: ese es el Turner; aquí 47XXY"])
c2(D2,T2,"Chica con mamas normales y amenorrea primaria, sin útero normal. ¿Qué DOS datos distinguen ROKITANSKY de MORRIS?",
 "El VELLO y el CARIOTIPO. Rokitansky: vello normal, 46XX. Morris: SIN vello, 46XY.",
 ["Rokitansky: ovarios normales; falta la vagina. Mira los RIÑONES (malformaciones)","Morris: testículos en el abdomen o la ingle, que no funcionan por falta de receptor"],det="Mamas sí + vello no + bulto en la ingle → MORRIS.")
case(D2,T2+" caso","Caso (sobre MIR 2014 #233) · Chica de 18 años que nunca ha tenido la regla. Mamas bien desarrolladas, sin vello en axilas ni pubis. La vagina es corta y termina en fondo ciego. No se ve útero en la ecografía y se palpa un bulto en la ingle. ¿Qué hay que hacer con ese bulto?",
 ["A) Extirparlo, por riesgo de tumor","B) Dejarlo, porque es un ovario normal","C) Tratarlo con testosterona","D) Drenarlo, porque es un absceso"],"A) EXTIRPARLO: es un testículo, con riesgo de DISGERMINOMA.",
 ["Paso a paso: mamas sí, vello no, sin útero → 46XY que no responde a la testosterona = síndrome de MORRIS","B) se descarta: en Morris no hay ovarios","C) se descarta: el receptor no funciona, así que la testosterona no hace nada","D) se descarta: no hay fiebre ni inflamación"],pista="Truco de la profesora: «DISGERMIMORRIS».")
c2(D2,T2,"Recién nacido con GENITALES AMBIGUOS: ¿cuál es la causa más frecuente y por qué es una urgencia?",
 "HIPERPLASIA SUPRARRENAL CONGÉNITA por déficit de 21-HIDROXILASA. Puede MORIR por falta de cortisol y aldosterona.",
 ["Es una niña 46XX virilizada: lo que no se convierte en cortisol se desvía a andrógenos","Las formas de 11-β y 17-hidroxilasa dan HTA (MIR)"],det="Niña virilizada + vómitos + deshidratación → 21-hidroxilasa.")
# RESERVA
c2(D1,T1+RS,"¿A qué edad se habla de amenorrea PRIMARIA según el manual?","16 AÑOS si NO hay caracteres sexuales secundarios. 18 AÑOS si ya los tiene.",["Secundaria: 6 meses sin regla en quien ya la había tenido"])
c2(D1,T1+RS,"¿Cuál es la causa más frecuente de amenorrea SECUNDARIA, y cuál la segunda?","1.ª: GESTACIÓN. 2.ª: ANOVULACIÓN por ovario poliquístico.",["Por eso el primer paso es siempre la prueba de embarazo"])
c2(D1,T1+RS,"Amenorrea primaria + NO HUELE (anosmia) + FSH y LH bajas: ¿qué síndrome es y por qué?","Síndrome de KALLMAN: las neuronas de la GnRH no migran desde el bulbo olfatorio.",["Herencia autosómica dominante, según el manual","Las gonadotropinas están BAJAS (MIR)"])
case(D1,T1+RS+" caso","Caso (MIR 2018 #98, reescrita) · Mujer de 21 años con FSH 0,29 y LH < 0,1 mUI/ml ("+VN+"). ¿Cuál de estas causas NO lo explica?",
 ["A) Anticonceptivos combinados","B) Fallo ovárico prematuro","C) Anorexia nerviosa","D) Craneofaringioma"],"B) FALLO OVÁRICO PREMATURO: tendría FSH y LH ALTAS.",["A) y C) frenan la orden desde arriba","D) comprime la hipófisis"])
c2(D1,T1+RS,"Amenorrea con FSH y LH bajas: das GnRH. ¿Qué significa que la FSH SUBA y qué significa que NO suba?","SUBE: el fallo está en el HIPOTÁLAMO. NO sube: el fallo está en la HIPÓFISIS.",["Le das la orden que faltaba: si la hipófisis obedece, está sana"])
c2(D2,T2+RS,"Síndrome de SWYER: cariotipo, cómo es la paciente y qué hay que extirpar.","46XY con aspecto de mujer infantil, SIN talla baja. Extirpar las CINTILLAS por riesgo de GONADOBLASTOMA.",["Es «un Turner sin talla baja ni malformaciones»: el cromosoma Y está, pero no se expresa"])
c2(D2,T2+RS,"¿Qué síndrome es 45X0/46XY, con una cintilla a un lado y un testículo al otro?","DISGENESIA GONADAL MIXTA (MIR).",["Fenotipo femenino, a veces algo masculinizado, y talla baja"])
c2(D2,T2+RS,"Déficit de 5-α-REDUCTASA: ¿qué hormona falta y qué NO se forma en el feto varón?","Falta la DHT. No se forman bien PENE, URETRA masculina y ESCROTO.",["La testosterona sí forma epidídimo, conducto deferente y vesículas seminales","La sustancia antimülleriana elimina útero y trompas"])
c2(D2,T2+RS,"¿Qué 2 síndromes son 46XY con el receptor de andrógenos alterado y en qué se diferencian?","MORRIS: resistencia COMPLETA, aspecto de mujer. REIFENSTEIN: INCOMPLETA, varón con genitales incompletos y mamas.",["Morris es la causa más frecuente de pseudohermafroditismo masculino"])
c2(D2,T2+RS,"¿Qué síndrome tiene el ASPECTO del Turner, pero con gónadas y cariotipo NORMALES?","Síndrome de NOONAN.",["Turner: talla BAJA. Klinefelter, Marfan y homocistinuria: talla ALTA (MIR 2017 #179)"])
save('/home/claude/mir-estudio/deudas/hechas_2026-12-22/cards_GC_T19.json')
a=[c for c in cards if 'reserva' not in c[2]];print(len(cards),'total',len(a),'activas')
