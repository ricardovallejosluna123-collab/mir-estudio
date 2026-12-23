# -*- coding: utf-8 -*-
# Fallos de la Pizarra MIR (23 dic 02:37): neumotórax y TEP. La gastropatía ya tiene su tarjeta con imagen (nid 1797567127392): no se duplica.
import sys; RAIZ='/home/claude/mir-estudio'; sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"TC":"tomografía computarizada","lpm":"latidos por minuto","TEP":"tromboembolismo pulmonar"})
case("MIR::Neumologia::(Top 03) T3 Enfermedades de la pleura::07_Neumotorax::A_Clasificacion_diagnostico_y_tension","NM_T3 pizarra caso fallo imagen","Caso (MIR 2020 #14, reescrita, con imagen) · Chico de 16 años con disnea y dolor torácico BRUSCOS. 75/40 mmHg, 120 lpm (normal 60-100) y saturación 86 % (normal ≥ 95). Mira la radiografía. ¿Qué es y qué haces?",
 ["A) Neumotórax derecho: drenaje torácico ya","B) Derrame pleural masivo: toracocentesis","C) Neumonía derecha: antibiótico","D) Embolia pulmonar: fibrinólisis"],"A) NEUMOTÓRAX DERECHO: DRENAJE YA, sin más pruebas, porque está en shock.",
 ["Dónde mirar: 1) ¿un pulmón más NEGRO que el otro? Sí 2) ¿hay vasos hasta el borde? NO: es aire en la pleura 3) busca la LÍNEA del pulmón encogido","B) fue tu respuesta; se descarta: el LÍQUIDO se ve BLANCO y tapa la base; aquí está NEGRO","C) se descarta: la neumonía es una mancha blanca, con fiebre","D) se descarta: la radiografía suele ser casi normal"],
 fimg=["NM_T3_MIR2020_img14_Rx.png"],img=["NM_T3_MIR2020_img14_Rx_anotada.png"],pista="NEGRO sin vasos = AIRE. BLANCO = LÍQUIDO.")
case("MIR::Neumologia::(Top 05) T6 Tromboembolismo pulmonar::B1-B2 Clinica y diagnostico","NM_T6_TEP pizarra caso fallo imagen","Caso (propia, con imagen) · Mujer de 62 años operada de cadera hace 10 días, con disnea brusca y 115 lpm (normal 60-100). TC con contraste. ¿Qué ves?",
 ["A) Disección de aorta","B) Tromboembolismo pulmonar bilateral","C) Cáncer de pulmón central","D) Neumonía bilateral"],"B) TROMBOEMBOLISMO PULMONAR BILATERAL.",
 ["Dónde mirar: 1) busca lo más BLANCO: vasos llenos de contraste 2) sigue la arteria pulmonar: tiene forma de «Y» 3) ¿hay un HUECO GRIS dentro de lo blanco? Es el trombo","C) fue tu respuesta; se descarta: el tumor está FUERA del vaso, y esto está DENTRO. Además, el cáncer no da disnea brusca","A) se descarta: se vería una línea que parte la AORTA en dos luces","D) se descarta: los pulmones están negros y limpios"],
 fimg=["NM_T6_fig3_angioTC_limpia.png"],img=["NM_T6_fig3_angioTC_limpia_anotada.png"],pista="Hueco GRIS dentro del vaso BLANCO = TROMBO. Operada de cadera + disnea brusca = TEP.")
save('/home/claude/mir-estudio/bloques/2026-12-22/cards_PIZARRA_22dic.json');print(len(cards))
