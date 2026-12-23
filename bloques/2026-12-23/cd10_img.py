import sys,json,base64,io;sys.path.insert(0,'/home/claude/mir-estudio/herramientas')
from anotar import anotar
from PIL import Image,ImageDraw
M='/home/claude/mir-estudio/media/'
z=Image.open(M+'CD_T10_MIR2024_11_TC.png').convert('RGB').crop((690,280,1000,640)).resize((1240,1440),Image.LANCZOS);z.save('/tmp/w/zz.png')
f=lambda x,y:((x/3+560-690)*4,(y/3+260-280)*4)
anotar('/tmp/w/zz.png',M+'CD_T10_MIR2024_11_TC_zoom_anotada.png',[(1,'#dc2626',(1110,330),f(845,475),'LÍNEA OSCURA que cruza la aorta: la íntima despegada'),(2,'#2563eb',(1110,620),f(1000,560),'Una LUZ: contraste a un lado de la línea'),(3,'#16a34a',(130,1130),f(850,720),'La otra LUZ: contraste al otro lado')])
# casos para el Entrenamiento
P='/home/claude/mir-estudio/io/rodear/index.html';h=open(P,encoding='utf8').read();i=h.index('const C=')+8;C,e=json.JSONDecoder().raw_decode(h[i:])
def nuevo(id,img,caja,W,pol,**k):
    x0,y0,x1,y1=caja;s=W/(x1-x0);H=round((y1-y0)*s);im=Image.open(M+img+'.png').convert('RGB').crop(caja).resize((W,H),Image.LANCZOS)
    b=io.BytesIO();im.save(b,'JPEG',quality=90);z=[[round((x-x0)*s),round((y-y0)*s)] for x,y in pol]
    ImageDraw.Draw(im).line([tuple(p) for p in z+[z[0]]],fill=(0,220,90),width=3);im.save('/tmp/w/h_%s.png'%id)
    return dict(id=id,desde='2026-12-23',img=base64.b64encode(b.getvalue()).decode(),W=W,H=H,e=z,**k)
B=nuevo('disecB','CD_T10_MIR2021_13_TC',(462,56,1070,920),760,[(755,205),(805,235),(855,270),(900,350),(930,440),(925,520),(890,610),(850,690),(805,690),(810,615),(855,555),(872,480),(862,395),(825,315),(765,260)],
 t='Cardiología T10 · TC con contraste, de perfil · mujer de 51 años, hipertensa, con dolor brusco entre las escápulas',q='La aorta es el tubo blanco en forma de bastón. Rodea el trozo donde <b>ves algo anormal dentro</b>.',
 ok='Una <b>línea oscura baja por dentro de la aorta descendente</b> y la parte en dos luces. La <b>ascendente está limpia</b> → disección <b>tipo B</b>: labetalol y vigilancia; TEVAR (endoprótesis por catéter) si se complica.',
 como='Dónde mirar: 1) recorre el bastón desde el corazón: sube (ascendente), curva (cayado) y baja (descendente); 2) busca dónde empieza la línea: aquí, pasados los vasos que van al cuello; 3) si no toca lo que sube ni la curva = B.',
 sg=dict(p='¿Dónde está la línea que parte la aorta en dos?',ok=0,o=[['Solo en la parte que baja',''],['En la parte que sube, junto al corazón','ahí el blanco es uniforme: está sana.'],['En la curva, donde salen los vasos del cuello','la línea empieza justo después de esos vasos.'],['En las arterias pulmonares','son los círculos grises del centro, y no tienen nada dentro.']]),
 dx=dict(p='¿Diagnóstico y tratamiento?',ok=0,o=[['Disección tipo B: labetalol y vigilancia',''],['Disección tipo A: cirugía inmediata','tendría que afectar a la ascendente o al cayado.'],['Aneurisma de aorta: control anual','no explica la línea ni el dolor brusco.'],['Embolia de pulmón: heparina','las pulmonares están bien, y anticoagular aquí está prohibido.']]))
A=nuevo('aaaroto','CD_T10_MIR2020_12_TC',(330,215,1115,890),900,[(790,505),(820,488),(860,490),(885,530),(902,590),(900,660),(865,712),(805,712),(780,650),(785,580)],
 t='Cardiología T10 · TC de abdomen con contraste · hombre de 74 años que se desmaya, tensión 80/45 y dolor lumbar',q='El óvalo blanco delante de la vértebra es la aorta. Rodea la <b>masa gris que no debería estar a su lado</b>.',
 ok='La aorta está <b>muy dilatada</b> y a su lado hay una <b>masa gris grande: sangre en el retroperitoneo</b> → <b>aneurisma de aorta abdominal ROTO</b> → reparación urgente, abierta o por catéter (EVAR).',
 como='Dónde mirar: 1) busca la vértebra (hueso blanco) y, justo delante, la aorta; 2) compara los dos lados: junto a la vértebra solo debería haber un músculo psoas pequeño, igual a cada lado; 3) aquí un lado está ocupado por una masa enorme: es sangre.',
 sg=dict(p='¿Qué es esa masa gris?',ok=0,o=[['Sangre fuera de la aorta',''],['El músculo psoas normal','compáralo con el del otro lado, que es mucho más pequeño.'],['Un riñón','el riñón capta contraste y se ve blanco, como el del otro lado.'],['Un asa de intestino','tendría aire o contenido dentro.']]),
 dx=dict(p='¿Qué haces?',ok=0,o=[['Reparación urgente del aneurisma',''],['Ecografía para confirmar','ya tienes el diagnóstico y está en shock: retrasa.'],['Antibiótico y drenaje','sería un absceso: no hay fiebre, y la aorta está dilatada.'],['Resonancia','retrasa: está a 80/45.']]))
C=[B,A]+[c for c in C if c['id'] not in('disecB','aaaroto')];h=h[:i]+json.dumps(C,ensure_ascii=False)+h[i+e:]
open(P,'w',encoding='utf8').write(h);open('/home/claude/pub/rodear/index.html','w',encoding='utf8').write(h)
L=[Image.open('/tmp/w/h_disecB.png'),Image.open('/tmp/w/h_aaaroto.png'),Image.open(M+'CD_T10_MIR2024_11_TC_zoom_anotada.png').resize((800,round(800*1.2)))]
o=Image.new('RGB',(sum(x.width for x in L)+20,max(x.height for x in L)));x=0
for q in L:o.paste(q,(x,0));x+=q.width+10
o.save('/tmp/w/hh.png')
