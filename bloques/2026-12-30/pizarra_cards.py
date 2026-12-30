import sys;R='/home/claude/mir-estudio';sys.path[:0]=[R+'/herramientas']
from lib2 import *
case("MIR::Digestivo::(Top 07) T15 Enfermedades de la vesicula biliar::B1 Colelitiasis y colecistitis aguda","DG_T15 pizarra caso","Caso con imagen · Hombre de 47 años con CÓLICOS después de cenar. Ecografía de la vesícula. ¿Qué se ve?",
 ["A) Barro biliar sin cálculos","B) Adenomiomatosis","C) Colelitiasis","D) Cáncer de vesícula"],"C) COLELITIASIS: cálculos con SOMBRA por detrás.",
 ["Imagen: fila de manchas MUY BLANCAS apoyadas en la pared de abajo, porque caen con la gravedad","Por detrás todo se oscurece: SOMBRA acústica","El interior negro es bilis: normal","A) se descarta: el barro es gris, hace nivel y NO da sombra. (Lo que marcaste en la Pizarra el 29 dic)","B) se descarta: es un engrosamiento de la pared","D) se descarta: sería una masa que no se mueve"],
 fimg=["DG_T15_MIR2023_img8_eco.png"],img=["DG_T15_MIR2023_img8_eco_anotada.png"],pista="Blanco + sombra + se mueve → CÁLCULO. Gris sin sombra → BARRO.")
save(R+'/bloques/2026-12-30/cards_pizarra.json')
