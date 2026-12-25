import json,base64,io,sys
from PIL import Image,ImageDraw
P='/home/claude/mir-estudio/io/rodear/index.html';h=open(P,encoding='utf8').read();i=h.index('const C=')+8;C,e=json.JSONDecoder().raw_decode(h[i:])
im=Image.open('/home/claude/mir-estudio/media/CD_T1_potenciales_pregunta.png').convert('RGB').crop((15,60,1325,495));W,H=im.size
b=io.BytesIO();im.save(b,'JPEG',quality=92)
z=[[x-15,y-60] for x,y in [(1015,400),(1030,372),(1165,305),(1182,330),(1165,352),(1040,415)]]
n=dict(id='potB',desde='2026-12-25',img=base64.b64encode(b.getvalue()).decode(),W=W,H=H,e=z,
 t='Cardiología T1 · Potencial de acción de dos células del corazón, A y B',
 q='Una de las dos <b>se despolariza sola</b>, sin que nadie la estimule. Rodea ese tramo <b>entre los dos latidos</b>.',
 ok='En B el reposo <b>no es plano: sube solo</b>, por los canales <b>If</b> → <b>célula marcapaso</b> (nodo sinusal). Se dispara con <b>calcio</b>.',
 como='Dónde mirar: 1) la línea de abajo, entre latido y latido: ¿plana o cuesta arriba?; 2) la subida: ¿vertical (sodio) o inclinada (calcio)?; 3) ¿tiene meseta? Entonces es músculo.',
 sg=dict(p='¿Qué canal abre esa cuesta?',ok=0,o=[['Los canales If, con sodio que entra despacio',''],['Los canales rápidos de sodio','dan una subida vertical, como la de la célula A.'],['Los canales de potasio que salen','bajan el potencial: son los de la repolarización.'],['El calcio de la meseta','la meseta está arriba, en la célula A.']]),
 dx=dict(p='¿Qué fármaco frena directamente esa cuesta?',ok=0,o=[['Ivabradina',''],['Flecainida','bloquea el sodio rápido: actúa en el músculo, la célula A.'],['Digoxina','bloquea la bomba de sodio y potasio; no el canal If.'],['Furosemida','es un diurético: actúa en el riñón.']]))
C=[n]+[c for c in C if c['id']!='potB'];h=h[:i]+json.dumps(C,ensure_ascii=False)+h[i+e:]
open(P,'w',encoding='utf8').write(h);open('/home/claude/pub/rodear/index.html','w',encoding='utf8').write(h)
ImageDraw.Draw(im).line([tuple(p) for p in z+[z[0]]],fill=(0,200,80),width=4);im.save('/tmp/w/hz.png');print(len(C))
