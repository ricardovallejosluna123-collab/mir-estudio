# Láminas nuevas del CD T14+T17 (27 dic). 'Lamina_CD_T14T17_express.png'
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../herramientas'))
from esquemas import *
import fitz
from PIL import Image
p=fitz.open(R+'/pdfs/manuales/MnCDMIR20aED_Int.pdf')[168]
for n,r in(('CD_T14_fig1_venas_MMII',(480,222,602,676)),('CD_T14_fig2_valvula',(396,728,676,950))):
    p.get_pixmap(dpi=260,clip=fitz.Rect(*[x*.8 for x in r])).save(f'{R}/media/{n}.png')
tabla('CD_T14_anticoagulantes','Anticoagulantes: el «apellido» dice el grupo',['Apellido','Fármacos','Dónde actúa','¿Puede empezar solo en la trombosis?'],[
['**-xabán**','Apixabán, rivaroxabán','Frena el **factor Xa** (pastilla, directo)','**SÍ** · de elección'],
['**-parina**','Enoxaparina (HBPM)','Potencia la antitrombina: frena sobre todo el **Xa** (inyección)','**SÍ**'],
['Fondaparinux','Fondaparinux','Igual, pero **solo el Xa** (inyección)','**SÍ**'],
['**-cumarol**','Acenocumarol','Antivitamina K: menos factores **II, VII, IX y X** (pastilla, INR 2-3)','**NO** · primero con heparina'],
['No es anticoagulante','Ácido acetilsalicílico','**Antiagregante**: actúa en las plaquetas','No sustituye a la anticoagulación']])
tabla('CD_T14_ulceras','Úlcera venosa o arterial',['','VENOSA','ARTERIAL'],[
['Dónde','**Maléolo interno**','**Dedos** del pie'],['Dolor','Poco o nada','**Mucho**'],['Pulsos','**Sí**','**No**'],['Piel','**Ocre** (hierro de los glóbulos rojos)','Fría, pálida, sin vello'],['Índice tobillo-brazo','Normal (0,9-1,4)','Bajo (< 0,9)'],['Tratamiento','**Compresión** y pierna en alto','**Revascularizar**']])
dibuja()
lado('venas',['CD_T14_fig1_venas_MMII','CD_T14_fig2_valvula'],620)
L=[('Lamina_CD_T14T17_express.png','CD T14 + T17 · Venas y tumores',[('/tmp/w/venas.png','[1] Venas de la pierna y su válvula (figuras 1 y 2)'),('CD_T14_TVP','[2] Trombosis venosa: qué pido y cuánto trato'),('CD_T14_anticoagulantes','[3] Los fármacos por su apellido'),('CD_T14_ulceras','[4] Úlcera venosa o arterial'),('CD_T17_tumores_corazon','[5] Tumores del corazón'),('CD_T17_fig1_mixoma','[6] Mixoma en la aurícula izquierda (figura 1)')])]
lamina(R+'/bloques/2026-12-27/'+L[0][0],L[0][1],L[0][2])
