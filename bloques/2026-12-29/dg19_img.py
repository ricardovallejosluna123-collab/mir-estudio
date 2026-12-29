# DG T19 B2: caso «neumo» (aire libre) para el Entrenamiento; en la Pizarra ya existe («neumoperitoneo») → desde el 30 dic
import json,base64,io
from PIL import Image,ImageDraw
R='/home/claude/mir-estudio/';P=R+'io/rodear/index.html';h=open(P,encoding='utf8').read();i=h.index('const C=')+8;C,e=json.JSONDecoder().raw_decode(h[i:])
im=Image.open(R+'media/DG_T19_MIR2026_23_Rx.png').convert('RGB');W=900;s=W/im.width;H=round(im.height*s);im=im.resize((W,H),Image.LANCZOS);b=io.BytesIO();im.save(b,'JPEG',quality=92)
k=lambda x,y:[round(x*s),round(y*s)]
z=[k(*p) for p in[(205,250),(255,222),(320,207),(400,205),(470,217),(560,227),(625,215),(680,203),(725,222),(752,250),(745,259),(690,243),(630,247),(560,255),(470,258),(400,240),(320,222),(260,228)]]
F=dict(id='neumo',desde='2026-12-29',img=base64.b64encode(b.getvalue()).decode(),W=W,H=H,e=z,
 t='Digestivo T19 · Radiografía de abdomen, tumbado sobre el lado izquierdo y con el rayo horizontal · hombre de 55 años con dolor brusco y abdomen duro como una tabla',
 q='El paciente no puede ponerse de pie. Rodea <b>lo que no debería estar ahí</b>.',
 ok='Una <b>banda negra arriba del todo</b>, entre el hígado y la pared del abdomen → <b>aire libre</b> (neumoperitoneo) → <b>perforación</b> → cirugía urgente.',
 como='Dónde mirar: 1) lee el letrero: tumbado sobre el lado izquierdo, así que el lado derecho (el del hígado) queda arriba; 2) el aire siempre sube: busca en el punto más alto; 3) el aire de dentro del intestino es redondo y está rodeado de pared; el aire libre es una banda pegada a la pared del abdomen.',
 sg=dict(p='¿Qué es la banda negra de arriba?',ok=0,o=[['Aire fuera del intestino',''],['Aire dentro del colon','el del colon tiene forma de bolsa, con su pared alrededor; esta banda resbala libre sobre el hígado.'],['El pulmón derecho','el pulmón está a la izquierda de la imagen, con sus vasos dentro.'],['Líquido en el abdomen','el líquido es gris y baja; aquí es negro y sube.']]),
 dx=dict(p='¿Diagnóstico y siguiente paso?',ok=0,o=[['Perforación: cirugía urgente',''],['Obstrucción de colon: sonda rectal','tendría el colon muy dilatado, sin aire fuera.'],['Íleo paralítico: esperar','todo el intestino estaría algo dilatado, sin aire fuera ni abdomen en tabla.'],['Obstrucción de delgado: sonda y sueros','habría asas centrales con niveles, y el aire seguiría dentro.']]),
 partes=[k(460,232)+['Aire libre','negro y sin pared: se ha escapado del estómago o del duodeno.'],k(330,330)+['Hígado','la masa gris grande. El aire lo separa de la pared: normalmente están pegados.'],k(60,250)+['Pulmón derecho','negro, pero con rayitas (vasos) dentro.'],k(520,510)+['Columna','sale tumbada, porque el paciente está de lado.'],k(690,300)+['Aire dentro del colon','bolsitas redondas y pequeñas: es normal.'],k(300,740)+['Estómago y colon izquierdo','quedan abajo, con aire y restos dentro.'],k(740,215)+['Hueso de la pelvis','el aire libre llega hasta aquí.']])
C=[F]+[c for c in C if c['id']!='neumo'];h=h[:i]+json.dumps(C,ensure_ascii=False)+h[i+e:]
for p in(P,'/home/claude/pub/rodear/index.html'):open(p,'w',encoding='utf8').write(h)
d=ImageDraw.Draw(im);d.line([tuple(p) for p in z+[z[0]]],fill=(0,230,90),width=3)
for n,p in enumerate(F['partes'],1):d.ellipse((p[0]-11,p[1]-11,p[0]+11,p[1]+11),fill='yellow');d.text((p[0]-3,p[1]-5),str(n),fill='black')
im.save('/tmp/w/neumo.png');print(len(C))
