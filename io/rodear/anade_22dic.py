"""Añade casos al «Entrenamiento de imágenes» (rodear el hallazgo). Zona = polígono en píxeles de la imagen. MIRAR /tmp/w/rod.png antes de publicar."""
import json,base64,io,re
from PIL import Image,ImageDraw
R='/home/claude/mir-estudio/';P=R+'io/rodear/index.html'
h=open(P,encoding='utf8').read()
i=h.index('const C=')+8;C,e=json.JSONDecoder().raw_decode(h[i:])
im=Image.open(R+'media/CD_T5_fig4_EAP.png').convert('RGB')
b=io.BytesIO();im.save(b,'JPEG',quality=88)
z=[[172,222],[225,236],[262,268],[262,315],[240,350],[236,405],[208,434],[165,432],[135,400],[118,355],[118,308],[136,258]]
n={"id":"eap","img":base64.b64encode(b.getvalue()).decode(),"W":im.width,"H":im.height,
"t":"Cardiología T5 · Radiografía de tórax · hombre de 74 años con un infarto previo que se despierta ahogándose",
"q":"En el pulmón de la <b>izquierda de la imagen</b>, rodea la <b>mancha blanca anormal</b>.","e":z,
"ok":"<b>«Ala de mariposa»</b>: líquido alrededor del hilio → <b>edema agudo de pulmón</b>. En el otro pulmón hay otra igual, y el corazón es grande: por eso el origen es <b>cardiaco</b>.",
"como":"Dónde mirar: 1) el corazón, si ocupa más de la mitad del tórax; 2) los hilios: ¿mancha blanca en los DOS lados, con la periferia más limpia? Es líquido. Una neumonía típica da una mancha en UN lado, con fiebre."}
C=[n]+[c for c in C if c.get('id')!='eap']
h=h[:i]+json.dumps(C,ensure_ascii=False)+h[i+e:]
h=h.replace('<title>Prueba · Rodear el hallazgo</title>','<title>Entrenamiento de imágenes</title>').replace('<h1>Prueba · Rodear el hallazgo en la imagen</h1>','<h1>Entrenamiento de imágenes · rodea el hallazgo</h1>')
open(P,'w',encoding='utf8').write(h);open('/home/claude/pub/rodear/index.html','w',encoding='utf8').write(h)
d=ImageDraw.Draw(im);d.line([tuple(p) for p in z+[z[0]]],fill=(0,220,90),width=3);im.save('/tmp/w/rod.png');print(len(C),[c['t'][:40] for c in C])
