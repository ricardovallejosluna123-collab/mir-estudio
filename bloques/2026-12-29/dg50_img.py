# DG T50 B1: caso «fisura» para el Entrenamiento y la Pizarra, imagen anotada y lámina con el título completo
import sys,json,base64,io;sys.path.insert(0,'/home/claude/mir-estudio/herramientas')
from anotar import anotar
from PIL import Image,ImageDraw
M='/home/claude/mir-estudio/media/'
N='DG_T50_MIR2024_18_fisura'
anotar(M+N+'.png',M+N+'_anotada.png',[(1,'#dc2626',(720,250),(530,355),'LA FISURA: herida roja en la piel del canal anal'),(2,'#2563eb',(330,150),(432,262),'El ano está aquí: la herida baja desde él'),(3,'#16a34a',(720,560),(560,470),'Lo de ABAJO en genupectoral = cara ANTERIOR')])
P='/home/claude/mir-estudio/io/rodear/index.html';h=open(P,encoding='utf8').read();i=h.index('const C=')+8;C,e=json.JSONDecoder().raw_decode(h[i:])
im=Image.open(M+N+'.png').convert('RGB');W=900;s=W/im.width;H=round(im.height*s);im=im.resize((W,H),Image.LANCZOS)
b=io.BytesIO();im.save(b,'JPEG',quality=90)
z=[[round(x*s),round(y*s)] for x,y in [(432,285),(470,290),(512,328),(548,372),(560,402),(538,428),(495,428),(455,408),(432,365)]]
ImageDraw.Draw(im).line([tuple(p) for p in z+[z[0]]],fill=(0,220,90),width=3);im.save('/tmp/w/h_fis.png')
k=lambda x,y:[round(x*s),round(y*s)]
F=dict(id='fisura',desde='2026-12-29',img=base64.b64encode(b.getvalue()).decode(),W=W,H=H,e=z,
 t='Digestivo T50 · Exploración anal en posición genupectoral (de rodillas, con el pecho en la camilla) · mujer de 45 años con dolor al defecar desde hace 12 semanas',
 q='Los dedos del explorador separan la piel. Rodea <b>lo que explica el dolor</b>.',
 ok='Una <b>herida roja y profunda en la piel del canal anal</b>, en la línea media <b>anterior</b> → <b>fisura anal</b>. Lleva <b>12 semanas</b> → es <b>crónica</b>, aunque parezca fresca.',
 como='Dónde mirar: 1) sigue los pliegues de la piel: convergen en el ano; 2) busca un cambio brusco de color: rosa es piel irritada, rojo vivo es una herida abierta; 3) mira la posición: en genupectoral, el sacro queda arriba, así que lo de abajo es lo anterior.',
 sg=dict(p='¿Qué ves en la zona roja?',ok=0,o=[['Un desgarro en la piel del canal anal',''],['Un orificio que supura pus','no hay pus ni un agujerito con bordes: es una herida abierta.'],['Un bulto azulado a tensión','sería una hemorroide externa trombosada; aquí hay un hueco, no un bulto.'],['Una masa caliente que abomba la piel','sería un absceso; aquí la piel no abomba.']]),
 dx=dict(p='¿Diagnóstico más probable?',ok=0,o=[['Fisura anterior crónica',''],['Fisura anterior aguda','el aspecto engaña: 12 semanas superan el corte de 6.'],['Úlcera por enfermedad de Crohn','suele ser lateral o múltiple, y no hay diarrea ni otras lesiones.'],['Fístula entre el ano y la vagina','saldrían gases o heces por la vagina, no dolor al defecar.']]),
 partes=[k(495,365)+['Fisura','la herida. Es roja porque la piel está abierta y se ve lo que hay debajo.'],k(440,262)+['Entrada del ano','el punto al que apuntan los pliegues. La herida baja desde aquí.'],k(360,440)+['Zona brillante','piel fina y húmeda, irritada. Brilla por el reflejo del foco: no es pus.'],k(620,230)+['Pliegues de la piel','rosados y sin herida: normales. Convergen hacia el ano.'],k(130,450)+['Dedo con guante','separa la piel para poder ver la herida. No es parte de la lesión.']])
R={'pcronica':'2027-01-02','necrosis':'2027-01-04'}  # T33 y T32 cambiaron de día en el Plan
C=[F]+[c for c in C if c['id']!='fisura']
for c in C:
    if c['id'] in R:c['desde']=R[c['id']]
h=h[:i]+json.dumps(C,ensure_ascii=False)+h[i+e:]
open(P,'w',encoding='utf8').write(h);open('/home/claude/pub/rodear/index.html','w',encoding='utf8').write(h)
q=Image.new('RGB',(W+1040,1050),'white');q.paste(im,(0,0));a=Image.open(M+N+'_anotada.png');q.paste(a,(W+15,0));q.save('/tmp/w/hh.png');print(a.size,[(c['id'],c['desde']) for c in C])
