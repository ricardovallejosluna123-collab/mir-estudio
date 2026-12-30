# Signos fallados en el Entrenamiento de imágenes el 30 dic (18:12-18:14): wilsontc, hemocirrosis y la zona de kayser
import sys;R='/home/claude/mir-estudio';sys.path[:0]=[R+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"TC":"tomografía computarizada"})
D="MIR::Digestivo::(Top 16) T14 Hepatopatias metabolicas::"
case(D+"B02 Wilson y amiloidosis","DG_T14 B2 caso fallo imagen signo","Signo en la imagen · TC craneal de una mujer de 27 años con cirrosis y rigidez. Mira los GANGLIOS BASALES (a los lados de los ventrículos, junto al tálamo). ¿Qué les pasa?",
 ["A) Están más blancos: hay sangre","B) Son normales: es líquido","C) Están más oscuros que el resto del cerebro","D) Están desplazados por una masa"],"C) Más OSCUROS que la corteza: HIPODENSOS, en los dos lados.",
 ["Sangre reciente = BLANCO. Líquido = NEGRO (ventrículos). Tejido dañado = GRIS OSCURO","A) se descarta: no hay nada blanco ahí","B) se descarta: el líquido es negro del todo; esto es gris oscuro","D) se descarta: una masa empujaría la LÍNEA MEDIA, y aquí está centrada. (Lo que marcaste en el Entrenamiento el 30 dic)"],
 fimg=["DG_T14_fig6_TC_ganglios.png"],img=["DG_T14_fig6_TC_anotada.png"],pista="¿Hay masa? Mira primero si la línea media está recta.")
case(D+"B01 Hemocromatosis","DG_T14 B1 caso fallo imagen signo","Signo en la imagen · Biopsia de hígado con tinción de hierro, de un paciente con hemocromatosis. ¿Qué son las BANDAS ROSAS que rodean las islas redondas?",
 ["A) Hepatocitos normales","B) Fibrosis (cicatriz)","C) Hierro acumulado","D) Vasos dilatados"],"B) FIBROSIS: la cicatriz que separa los nódulos.",
 ["ROSA con pocas células = cicatriz. AZUL oscuro = HIERRO","Isla redonda (nódulo) + banda rosa alrededor = CIRROSIS","Por eso necesita ECOGRAFÍA de por vida, no una biopsia al año (lo que marcaste el 30 dic)","A) se descarta: los hepatocitos están DENTRO de las islas","C) se descarta: el hierro son los puntos azules. (Lo que marcaste el 30 dic)","D) se descarta: no hay luz con sangre dentro"],
 fimg=["DG_T14_fig3_histologia_hemocromatosis.png"],img=["DG_T14_fig3_histologia_anotada.png"],pista="Primero la FORMA (nódulo + banda), después el color.")
c2(D+"B02 Wilson y amiloidosis","DG_T14 B2 fallo imagen signo","Signo en la imagen · En este ojo, ¿en qué PARTE está el anillo de Kayser-Fleischer y cómo lo distingues del IRIS y del ARCO SENIL?","En el BORDE de la CÓRNEA, pegado al blanco del ojo: banda PARDA que TAPA las fibras del iris.",
 ["Sigue las fibras del IRIS hacia fuera: donde dejan de verse, empieza el anillo","PUPILA: negra y central, normal","ARCO SENIL: también en el borde, pero BLANCO grisáceo (colesterol)","Mancha blanca redonda: es el reflejo de la lámpara","No rodeaste la zona correcta en el Entrenamiento (30 dic)"],img=["DG_T14_fig4_KF_anotada.png"])
# la imagen limpia va en la cara de la pregunta
f=cards[-1];cards[-1]=(f[0]+'<br><img src="DG_T14_fig4_kayser_fleischer.png">',)+tuple(f[1:])
save(R+'/bloques/2026-12-30/cards_entrenamiento.json')
