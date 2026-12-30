import sys,warnings,shutil;warnings.filterwarnings('ignore');sys.path.insert(0,'/home/claude/mir-estudio/herramientas')
from esquemas import *
from esquemas import R
import pymupdf as fitz
from playwright.sync_api import BrowserType
o=BrowserType.launch
BrowserType.launch=lambda self,**k:o(self,executable_path='/usr/bin/google-chrome',args=['--no-sandbox'],**k)
d=fitz.open(R+'/pdfs/manuales/MnDGMIR20aED_Int.pdf')
def rec(n,p,b): d[p-1].get_pixmap(dpi=230,clip=fitz.Rect(*b)).save(f'{R}/media/{n}.png')
rec('DG_T14_fig4_kayser_fleischer',69,(313,66,552,229));rec('DG_T14_fig5_manifestaciones_wilson',69,(309,278,556,472))
rec('DG_T14_fig6_TC_ganglios',70,(43,194,284,415));rec('DG_T14_tabla1_farmacos_wilson',70,(40,535,556,759))
rec('DG_T14_recuerda_kayser',69,(40,710,287,765));rec('DG_T14_recuerda_ceruloplasmina',69,(309,518,556,583));rec('DG_T14_recuerda_cobre',70,(309,63,556,118))
l=fitz.open(R+'/pdfs/libro_gordo/LGIMIR14aED_Int.pdf');l[69].get_pixmap(dpi=200,clip=fitz.Rect(43,480,553,779)).save(R+'/media/DG_T14_MIR2021_6_biopsia.png')
flujo('DG_T14_flujo_wilson','Wilson: el cobre no tiene salida',['[g]Falla **ATP7B** (cromosoma 13)',[['[r]El cobre **no sale por la BILIS**','[r]Se acumula en el **HÍGADO**','[r]El hígado se rompe y suelta **cobre LIBRE**','[r]Cerebro, ojo, riñón, hematíes'],['[a]El cobre **no se une a la CERULOPLASMINA**','[a]Ceruloplasmina **BAJA**','[a]Cobre total en sangre **BAJO**','[a]El libre sale por la **ORINA: ALTO**']]],'Esquema de Claude con datos del manual')
tabla('DG_T14_cuadro_hierro_vs_cobre','Hemocromatosis contra Wilson',['','Hemocromatosis (HIERRO)','Wilson (COBRE)'],
 [['Gen','HFE, cromosoma **6**','ATP7B, cromosoma **13**'],['Herencia','Autosómica recesiva','Autosómica recesiva'],['Edad','Hombre de **40**, mujer posmenopáusica','**6-30 años**'],['Además del hígado','Piel, **diabetes**, corazón, nudillos','**CEREBRO**, **OJO**, hematíes, riñón'],['Cribado','IST **≥ 45 %** y ferritina','**CERULOPLASMINA < 20 mg/dl**'],['Apoya o confirma','C282Y homocigoto','Cobre en orina **≥ 100 µg/24 h** · gen'],['Tratamiento','**FLEBOTOMÍAS**','**ZINC** (leve) · quelantes (grave)'],['Tras el trasplante','No vuelve','No vuelve']],'Cuadro de Claude con datos del manual')
dibuja()
from PIL import Image
I=[Image.open(f'{R}/media/{x}.png').convert('RGB') for x in('DG_T14_recuerda_ceruloplasmina','DG_T14_recuerda_cobre','DG_T14_recuerda_kayser')]
c=Image.new('RGB',(max(i.width for i in I),sum(i.height+14 for i in I)),'white');y=0
for i in I: c.paste(i,(0,y));y+=i.height+14
c.save(R+'/media/DG_T14_recuerdas_wilson.png')
lamina(R+'/bloques/2026-12-30/Lamina_DG_T14_B2.png','DG T14 · Bloque 2/2 · Wilson y amiloidosis',[('DG_T14_flujo_wilson','[1] Qué falla (esquema de Claude)'),('DG_T14_fig5_manifestaciones_wilson','[2] Figura 5: manifestaciones'),('DG_T14_fig4_kayser_fleischer','[3] Figura 4: anillo de Kayser-Fleischer'),('DG_T14_recuerdas_wilson','[4] Los tres «Recuerda» del manual'),('DG_T14_fig6_TC_ganglios','[5] Figura 6: TC craneal'),('DG_T14_tabla1_farmacos_wilson','[6] Tabla 1: fármacos'),('DG_T14_cuadro_hierro_vs_cobre','[7] Hierro contra cobre (cuadro de Claude)'),('DG_T14_MIR2021_6_biopsia','[8] Biopsia de hígado (pregunta 12)')])
