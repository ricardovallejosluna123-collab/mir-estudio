import sys,json,base64,io,math;sys.path.insert(0,'/home/claude/mir-estudio/herramientas')
from anotar import anotar
from PIL import Image,ImageDraw
M='/home/claude/mir-estudio/media/'
z=Image.open(M+'CD_T17_fig1_mixoma.png').convert('RGB');z=z.resize((z.width*2,z.height*2),Image.LANCZOS);z.save('/tmp/w/mx.png')
anotar('/tmp/w/mx.png',M+'CD_T17_fig1_mixoma_anotada.png',[(1,'#dc2626',(1150,840),(975,765),'BOLA BLANCA redonda dentro de la aurícula izquierda: el mixoma'),(2,'#2563eb',(560,560),(715,560),'TABIQUE: separa el lado derecho del izquierdo; de él cuelga la bola'),(3,'#16a34a',(1010,420),(860,590),'VÁLVULA MITRAL: la bola está pegada y puede taparla'),(4,'#d97706',(1130,300),(880,330),'Ventrículo IZQUIERDO: arriba y a la derecha de la imagen')])
P='/home/claude/mir-estudio/io/rodear/index.html';h=open(P,encoding='utf8').read();i=h.index('const C=')+8;C,e=json.JSONDecoder().raw_decode(h[i:])
def nuevo(id,img,caja,W,pol,**k):
    x0,y0,x1,y1=caja;s=W/(x1-x0);H=round((y1-y0)*s);im=Image.open(M+img+'.png').convert('RGB').crop(caja).resize((W,H),Image.LANCZOS)
    b=io.BytesIO();im.save(b,'JPEG',quality=90);z=[[round((x-x0)*s),round((y-y0)*s)] for x,y in pol]
    ImageDraw.Draw(im).line([tuple(p) for p in z+[z[0]]],fill=(0,220,90),width=3);im.save('/tmp/w/h_%s.png'%id)
    return dict(id=id,desde='2026-12-28',img=base64.b64encode(b.getvalue()).decode(),W=W,H=H,e=z,**k)
N=nuevo('mixoma','CD_T17_fig1_mixoma',(140,50,660,530),860,[(449+39*math.cos(a*math.pi/8),371+39*math.sin(a*math.pi/8)) for a in range(16)],
 t='Cardiología T17 · Ecocardiograma · mujer de 50 años con disnea que cambia al cambiar de postura',q='La punta del corazón está arriba y las aurículas abajo. El lado izquierdo de la paciente queda a la derecha. Rodea <b>lo que no debería estar dentro de una cavidad</b>.',
 ok='Una <b>bola blanca y redonda dentro de la aurícula izquierda</b>, colgada del tabique y junto a la mitral → <b>mixoma</b> → cirugía.',
 como='Dónde mirar: 1) lo negro es sangre: las cavidades deben verse negras y vacías; 2) busca el tabique, la banda blanca del centro que baja de arriba; 3) a su derecha y abajo está la aurícula izquierda: ahí hay una bola blanca pegada al tabique.',
 sg=dict(p='¿Dónde está la masa?',ok=0,o=[['En la aurícula izquierda, pegada al tabique',''],['En el ventrículo izquierdo, en la punta','la punta está arriba y se ve negra y limpia.'],['En la aurícula derecha, junto a la tricúspide','queda a la izquierda de la imagen, y ahí la cavidad está negra.'],['En el pericardio, por fuera del corazón','la bola está dentro de una cavidad, rodeada de sangre negra.']]),
 dx=dict(p='¿Diagnóstico y tratamiento?',ok=0,o=[['Mixoma auricular: cirugía',''],['Trombo en la aurícula: solo anticoagular','suele salir con fibrilación auricular o estenosis mitral, y en la orejuela; no cuelga del tabique.'],['Endocarditis: antibiótico intravenoso','las vegetaciones son pequeñas, están sobre la válvula y dan fiebre.'],['Fibroelastoma: cirugía','asienta sobre una válvula, casi siempre la aórtica, y es muy pequeño.']]))
C=[N]+[c for c in C if c['id']!='mixoma'];h=h[:i]+json.dumps(C,ensure_ascii=False)+h[i+e:]
open(P,'w',encoding='utf8').write(h);open('/home/claude/pub/rodear/index.html','w',encoding='utf8').write(h);print(len(C),'casos',[c['id'] for c in C][:6])
a=Image.open('/tmp/w/h_mixoma.png');b=Image.open(M+'CD_T17_fig1_mixoma_anotada.png');b=b.resize((round(b.width*a.height/b.height),a.height));o=Image.new('RGB',(a.width+b.width+10,a.height));o.paste(a,(0,0));o.paste(b,(a.width+10,0));o.save('/tmp/w/hh.png')
