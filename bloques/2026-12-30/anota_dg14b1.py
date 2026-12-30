import sys;sys.path.insert(0,'/home/claude/mir-estudio/herramientas')
from anotar import anotar
from esquemas import *
from PIL import Image
from playwright.sync_api import BrowserType
o=BrowserType.launch
BrowserType.launch=lambda self,**k:o(self,executable_path='/usr/bin/google-chrome',args=['--no-sandbox'],**k)
M='/home/claude/mir-estudio/media/';s=M+'DG_T14_fig3_histologia_hemocromatosis.png';im=Image.open(s).convert('RGB');im=im.resize((1200,im.height*1200//im.width),Image.LANCZOS);im.save('/tmp/w/h.png');print(im.size)
H=im.height;p=lambda x,y:(int(x*1200),int(y*H))
anotar('/tmp/w/h.png',M+'DG_T14_fig3_histologia_anotada.png',[(1,'#dc2626',p(.09,.13),p(.24,.36),'Nódulo de regeneración: isla redonda de hepatocitos'),(2,'#2563eb',p(.62,.88),p(.66,.42),'Banda rosa de fibrosis (cicatriz) que separa los nódulos'),(3,'#16a34a',p(.40,.93),p(.36,.62),'Puntos azules oscuros: hierro dentro de los hepatocitos'),(4,'#7c3aed',p(.80,.10),p(.92,.36),'Otro nódulo, también rodeado. Nódulos + bandas = CIRROSIS')])
tabla('DG_T14_cuadro_4_nombres_hierro','Los 4 nombres del hierro que se confunden',['Nombre','Qué es','En la hemocromatosis'],[['HEPCIDINA','El **PORTERO**. La fabrica el **hígado**','**BAJA** (es lo que falla)'],['FERROPORTINA','La **PUERTA** de salida del hierro a la sangre','Siempre **ABIERTA**'],['TRANSFERRINA','El **CAMIÓN** que lleva el hierro por la sangre','Va **LLENO**: saturación (IST) ≥ 45 %'],['FERRITINA','El **ALMACÉN** del hierro','**LLENO**: > 500 µg/l']],'Cuadro de Claude')
dibuja()
