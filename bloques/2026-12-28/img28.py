# -*- coding: utf-8 -*-
import sys,json,base64,io,os; RAIZ='/home/claude/mir-estudio'; sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
from PIL import Image,ImageDraw,ImageFont
M=RAIZ+'/media/'
h=open(RAIZ+'/io/rodear/index.html',encoding='utf8').read();i=h.index('const C=')+8;C,_=json.JSONDecoder().raw_decode(h[i:]);c=[x for x in C if x['id']=='mixoma'][0]
im=Image.open(io.BytesIO(base64.b64decode(c['img']))).convert('RGB');F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';f=ImageFont.truetype(F,19);g=ImageFont.truetype(F,20);lh=34
o=Image.new('RGB',(im.width,im.height+lh*8+16),'white');o.paste(im,(0,0));d=ImageDraw.Draw(o)
N=['Mixoma: bola blanca, colgada del tabique','Aurícula izquierda: debajo de la mitral','Válvula mitral: la frontera entre las dos','Ventrículo izquierdo: arriba, limpio','Punta del corazón: arriba','Tabique entre los ventrículos','Tabique entre las aurículas: de aquí cuelga','Aurícula derecha: vacía, normal']
for j,p in enumerate(c['partes']):
    for x,y in((p[0],p[1]),(24,im.height+8+lh*j+lh//2)):
        d.ellipse((x-15,y-15,x+15,y+15),fill='#ffd21f',outline='#14201f',width=2);d.text((x,y),str(j+1),font=f,fill='#14201f',anchor='mm')
    d.text((52,im.height+8+lh*j+lh//2),N[j],font=g,fill='#13201f',anchor='lm')
o.save(M+'CD_T17_mixoma_partes.png')
lib2.AUTO.update({"FA":"fibrilación auricular"})
c2("MIR::Cardiologia::(Top 17) T17 Tumores cardiacos::B01 Tumores cardiacos","CD_T17 B1 fallo imagen","Ecocardiograma con la punta arriba: una bola blanca justo DEBAJO de la válvula mitral. ¿En qué cavidad está y cómo sabes que es un MIXOMA y no un TROMBO?","AURÍCULA IZQUIERDA: lo que queda debajo de la mitral. MIXOMA: redondo y colgado del TABIQUE.",
 ["Tu fallo (28 dic): la rodeaste bien, pero dijiste «ventrículo, en la punta» y «trombo»","Orden de arriba abajo: punta → ventrículo → válvula mitral → aurícula","TROMBO de la AURÍCULA: casi siempre con FA o estenosis mitral, y escondido en la OREJUELA; se anticoagula","TROMBO del VENTRÍCULO: en la PUNTA, tras un infarto grande","MIXOMA: del tabique, móvil, con síntomas generales → CIRUGÍA"],fimg=["CD_T17_fig1_mixoma.png"],img=["CD_T17_mixoma_partes.png"],pista="Cuelga del TABIQUE → mixoma. En la OREJUELA y con FA → trombo.")
c2("MIR::Digestivo::(Top 07) T15 Enfermedades de la vesicula biliar::B2 Complicaciones, ileo biliar, porcelana y polipos","DG_T15 fallo imagen","Bola blanca dentro de la vesícula en una ecografía: ¿qué 3 cosas miras para saber si es un CÁLCULO o un PÓLIPO?","1) La SOMBRA. 2) Si se MUEVE. 3) Si capta CONTRASTE.",
 ["CÁLCULO: sombra negra debajo + se mueve al cambiar de postura + NO capta","PÓLIPO: SIN sombra + fijo a la pared + SE ILUMINA con contraste","Barro biliar: gris, sin sombra, y se mueve despacio formando un nivel","Tu fallo (25 y 28 dic): marcaste «cálculo de 14 mm»; el caso decía «no se mueve al cambiar de postura»","Pólipo > 10 mm → COLECISTECTOMÍA, por el riesgo de cáncer"],fimg=["DG_T15_MIR2024_img14_eco.png"],img=["DG_T15_MIR2024_img14_eco_anotada.png"],pista="«NO se mueve» → pólipo.")
save(RAIZ+'/bloques/2026-12-28/cards_img28.json');print([x[3] for x in cards])
