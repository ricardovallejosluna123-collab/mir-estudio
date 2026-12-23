import json,base64,io
from PIL import Image,ImageDraw
P='/home/claude/mir-estudio/io/rodear/index.html';h=open(P,encoding='utf8').read();i=h.index('const C=')+8;C,e=json.JSONDecoder().raw_decode(h[i:])
im=Image.open('/tmp/w/hf.png').convert('RGB');b=io.BytesIO();im.save(b,'JPEG',quality=88);W,H=im.size
z=[[int(x*W),int(y*H)] for x,y in [(.44,.37),(.58,.36),(.63,.47),(.73,.52),(.80,.59),(.855,.69),(.84,.78),(.70,.82),(.52,.82),(.36,.76),(.295,.70),(.31,.60),(.355,.50),(.43,.44)]]
n={"id":"ic_mp","desde":"2026-12-22","img":base64.b64encode(b.getvalue()).decode(),"W":W,"H":H,"t":"Cardiología T5 · Radiografía de tórax · hombre de 71 años con un infarto antiguo, somnoliento y con más disnea","q":"Rodea el <b>corazón</b>, siguiendo su borde, y fíjate en cuánto ocupa.","e":z,
"ok":"<b>Cardiomegalia</b> con los pulmones blanquecinos: <b>insuficiencia cardiaca descompensada</b>. El aparato de arriba a la derecha es el <b>marcapasos</b>, con sus cables.",
"como":"Dónde mirar: 1) mide el corazón: si ocupa más de la mitad del ancho del tórax, es grande (en una radiografía hecha tumbado se ve algo mayor); 2) mira los pulmones: ¿grises y borrosos en los dos lados? Es líquido; 3) busca aparatos y cables, que cuentan la historia.",
"sg":{"p":"¿Qué hallazgo has rodeado?","ok":0,"o":[["Cardiomegalia",""],["Derrame pericárdico «en cantimplora»","el corazón sería redondo y simétrico, con los pulmones limpios."],["Masa en el mediastino","ensancharía la parte alta, no la silueta del corazón."],["Aneurisma de aorta","se vería un botón aórtico grande, arriba a la izquierda del paciente."]]},
"dx":{"p":"Con la historia, ¿cuál es el diagnóstico?","ok":0,"o":[["Insuficiencia cardiaca descompensada",""],["Neumotórax","se vería una zona negra sin vasos."],["Neumonía lobar","sería una mancha en un solo lado, con fiebre."],["Tromboembolismo pulmonar","los pulmones suelen verse casi normales."]]}}
C=[n]+[c for c in C if c['id']!='ic_mp'];h=h[:i]+json.dumps(C,ensure_ascii=False)+h[i+e:]
open(P,'w',encoding='utf8').write(h);open('/home/claude/pub/rodear/index.html','w',encoding='utf8').write(h)
d=ImageDraw.Draw(im);d.line([tuple(p) for p in z+[z[0]]],fill=(0,230,90),width=3);im.save('/tmp/w/hz.png')
