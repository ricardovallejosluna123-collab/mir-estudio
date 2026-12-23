import json,base64,io
from PIL import Image,ImageDraw
P='/home/claude/mir-estudio/io/rodear/index.html';h=open(P,encoding='utf8').read();i=h.index('const C=')+8;C,e=json.JSONDecoder().raw_decode(h[i:])
x0,y0,x1,y1=38,42,1544,916;W=1100;k=W/(x1-x0);H=round((y1-y0)*k)
im=Image.open('/home/claude/mir-estudio/media/CD_T10_MIR2024_11_TC.png').convert('RGB').crop((x0,y0,x1,y1)).resize((W,H),Image.LANCZOS)
b=io.BytesIO();im.save(b,'JPEG',quality=90)
f=lambda x,y:[round((x/3+560-x0)*k),round((y/3+260-y0)*k)]
z=[f(*p) for p in [(590,285),(740,340),(875,435),(945,590),(980,705),(1045,790),(975,855),(885,745),(830,620),(775,525),(685,445),(570,380)]]
n={"id":"disecA","desde":"2026-12-23","img":base64.b64encode(b.getvalue()).decode(),"W":W,"H":H,"t":"Cardiología T10 · TC de tórax con contraste · hombre de 54 años con dolor torácico intenso y tensión 188/108","q":"Mira el <b>vaso blanco más grande</b>, en el centro. Rodea lo que <b>no debería estar dentro</b>.","e":z,
"ok":"Hay una <b>línea oscura dentro del cayado</b>: es la íntima despegada, que separa la luz verdadera de la falsa. Afecta al cayado, así que es <b>tipo A</b> → labetalol y <b>cirugía inmediata</b>.",
"como":"Dónde mirar: 1) busca la aorta, el vaso blanco más grande; 2) debe ser blanca y uniforme: si una línea la parte en dos, hay doble luz; 3) mira a qué altura está: ascendente o cayado = A; solo descendente = B.",
"sg":{"p":"¿Qué ves dentro de ese vaso?","ok":0,"o":[["Una línea que lo divide en dos luces",""],["Un hueco gris redondo pegado a la pared","sería un trombo: no cruza el vaso de lado a lado."],["Una pared engrosada, con una sola luz","sería un hematoma intramural: aquí el contraste llena los dos lados."],["Nada: el contraste es uniforme","fíjate en la línea oscura en diagonal."]]},
"dx":{"p":"¿Diagnóstico?","ok":0,"o":[["Disección de aorta tipo A",""],["Disección de aorta tipo B","empezaría más allá de la subclavia izquierda; aquí está en el cayado."],["Embolia de pulmón","el defecto estaría en las arterias pulmonares."],["Aneurisma de aorta torácica sin disección","estaría dilatada, pero con una sola luz."]]}}
C=[n]+[c for c in C if c['id']!=n['id']];h=h[:i]+json.dumps(C,ensure_ascii=False)+h[i+e:]
open(P,'w',encoding='utf8').write(h);open('/home/claude/pub/rodear/index.html','w',encoding='utf8').write(h)
ImageDraw.Draw(im).line([tuple(p) for p in z+[z[0]]],fill=(0,220,90),width=3);im.save('/tmp/w/hz.png')
