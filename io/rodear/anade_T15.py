import json,base64,io
from PIL import Image,ImageDraw
P='/home/claude/mir-estudio/io/rodear/index.html';h=open(P,encoding='utf8').read();i=h.index('const C=')+8;C,e=json.JSONDecoder().raw_decode(h[i:])
s=Image.open('/home/claude/mir-estudio/media/CD_T15_MIR2026_25.png').convert('RGB').crop((480,12,1180,328))
im=Image.new('RGB',(700,376),'white');im.paste(s,(0,60));d=ImageDraw.Draw(im);cx=827-480
d.polygon([(cx-13,18),(cx+13,18),(cx,46)],fill='#dc2626');im=im.resize((1050,564),Image.LANCZOS)
b=io.BytesIO();im.save(b,'JPEG',quality=90);W,H=im.size
f=lambda x,y:[round((x-480)*1.5),round((y-12+60)*1.5)]
z=[f(*p) for p in [(784,300),(780,270),(792,190),(806,115),(818,45),(836,45),(846,130),(852,230),(866,280),(864,306),(850,300),(836,250),(826,180),(812,230),(798,300)]]
z=[f(*p) for p in [(778,302),(782,250),(796,160),(810,80),(820,44),(834,44),(842,90),(850,200),(858,250),(870,302)]]
n={"id":"tv","desde":"2026-12-22","img":base64.b64encode(b.getvalue()).decode(),"W":W,"H":H,"t":"Cardiología T15 · Monitor · hombre de 58 años con dolor torácico que queda inconsciente y sin pulso","q":"Rodea <b>entero</b> el latido marcado con la flecha roja, <b>de valle a valle</b>, y fíjate en su anchura.","e":z,
"ok":"<b>QRS ancho</b>, y todos iguales y muy seguidos → <b>taquicardia ventricular</b>. Como <b>no tiene pulso</b>, se <b>desfibrila</b>.",
"como":"Dónde mirar: 1) ¿los latidos son iguales y a la misma distancia? Entonces es regular; 2) ¿el QRS es ancho, como una montaña? Entonces nace en el ventrículo; 3) ¿hay pulso? Eso decide entre desfibrilar (sin pulso) o cardiovertir (con pulso e inestable).",
"sg":{"p":"¿Cómo son los latidos de este ritmo?","ok":0,"o":[["Anchos, regulares y muy rápidos",""],["Ondas caóticas, todas distintas","aquí todas son iguales y van a la misma distancia."],["Estrechos e irregulares","serían picos finos con distancias que cambian."],["Una línea casi plana","aquí hay actividad eléctrica muy clara."]]},
"dx":{"p":"¿Qué ritmo es?","ok":0,"o":[["Taquicardia ventricular",""],["Fibrilación ventricular","sería un trazado caótico, sin latidos que se repitan."],["Asistolia","sería una línea plana."],["Fibrilación auricular","tendría QRS estrechos y distancias irregulares."]]}}
C=[n]+[c for c in C if c['id']!='tv'];h=h[:i]+json.dumps(C,ensure_ascii=False)+h[i+e:]
open(P,'w',encoding='utf8').write(h);open('/home/claude/pub/rodear/index.html','w',encoding='utf8').write(h)
d=ImageDraw.Draw(im);d.line([tuple(p) for p in z+[z[0]]],fill=(0,200,80),width=4);im.save('/tmp/w/hz.png')
