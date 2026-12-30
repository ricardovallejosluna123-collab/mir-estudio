# DG T14: casos «hemocirrosis» (B1), «wilsontc» y «kayser» (B2) para el Entrenamiento
import json,base64,io,os
from PIL import Image,ImageDraw
R='/home/claude/mir-estudio/';P=R+'io/rodear/index.html';h=open(P,encoding='utf8').read();i=h.index('const C=')+8;C,e=json.JSONDecoder().raw_decode(h[i:])
W=900;S=[]
def caso(id,img,z,partes,**k):
    im=Image.open(R+'media/'+img+'.png').convert('RGB');H=round(im.height*W/im.width);im=im.resize((W,H),Image.LANCZOS);b=io.BytesIO();im.save(b,'JPEG',quality=90)
    d=ImageDraw.Draw(im);d.line([tuple(p) for p in z+[z[0]]],fill=(0,230,90),width=3)
    for n,p in enumerate(partes,1):d.ellipse((p[0]-11,p[1]-11,p[0]+11,p[1]+11),fill='yellow');d.text((p[0]-3,p[1]-5),str(n),fill='black')
    S.append(im);return dict(id=id,desde='2026-12-30',img=base64.b64encode(b.getvalue()).decode(),W=W,H=H,e=[list(p) for p in z],partes=[list(p) for p in partes],**k)
F=[caso('wilsontc','DG_T14_fig6_TC_ganglios',[(294,335),(318,322),(345,345),(338,385),(328,415),(330,458),(308,445),(294,395)],
 [(312,385,'Ganglios basales','gris más oscuro que la corteza: es lo anormal.'),(540,385,'Ganglios basales del otro lado','igual de oscuros: la lesión es simétrica.'),(395,270,'Ventrículo lateral','negro porque lleva líquido. Es normal.'),(490,410,'Tálamo','más hacia el centro que los ganglios basales.'),(225,430,'Corteza','gris claro: úsala para comparar.'),(430,455,'Tercer ventrículo y cisternas','más líquido, también negro y normal.')],
 t='Digestivo T14 · TC craneal · mujer de 27 años con cirrosis que empieza con rigidez y lentitud',q='Rodea la zona enferma <b>en el lado izquierdo de la imagen</b>. No es lo más negro.',
 ok='Los <b>ganglios basales</b> se ven más <b>oscuros</b> (hipodensos) que el resto del cerebro, en los dos lados → <b>enfermedad de Wilson</b>.',
 como='Dónde mirar: 1) localiza los ventrículos, lo más negro del centro: son normales; 2) muévete hacia fuera, a la altura del tálamo; 3) compara ese gris con el de la corteza; 4) mira el otro lado: si está igual, la causa es metabólica o tóxica.',
 sg=dict(p='¿Qué le pasa a esa zona?',ok=2,o=[['Está más blanca: hay sangre','la sangre reciente se ve blanca en la TC; aquí está más oscura.'],['Es normal: es líquido','el líquido es negro, como los ventrículos; esto es gris oscuro.'],['Está más oscura: hipodensa',''],['Está desplazada por una masa','la línea media está en su sitio.']]),
 dx=dict(p='¿Qué enfermedad une la cirrosis y esta imagen?',ok=1,o=[['Hemocromatosis','acumula hierro en hígado, páncreas y corazón, y no da rigidez.'],['Enfermedad de Wilson',''],['Encefalopatía hepática','da confusión y temblor aleteante; no se diagnostica por ver los ganglios oscuros.'],['Ictus isquémico','afecta a un lado y al territorio de una arteria.']])),
 caso('kayser','DG_T14_fig4_kayser_fleischer',[(118,60),(150,75),(110,160),(95,260),(98,370),(135,470),(185,540),(235,585),(185,590),(110,520),(62,420),(45,310),(55,190),(80,110)],
 [(70,330,'Anillo pardo','cobre depositado en el borde de la córnea: es lo anormal.'),(260,480,'Iris','se ven sus fibras doradas; el anillo las tapa.'),(470,300,'Pupila','negra y central. Es normal.'),(650,90,'Reflejo de la lámpara','la mancha blanca es la luz.'),(885,400,'Esclera','el blanco del ojo.')],
 t='Digestivo T14 · Ojo con lámpara de hendidura · hombre de 22 años con cambios de carácter y torpeza',q='Rodea <b>el hallazgo</b> en el lado izquierdo de la imagen.',
 ok='Un <b>anillo pardo oscuro en el borde de la córnea</b> → <b>Kayser-Fleischer</b> → cobre en la membrana de Descemet.',
 como='Dónde mirar: 1) la pupila negra del centro es normal; 2) sigue las fibras del iris hacia fuera; 3) donde dejan de verse, tapadas por una banda oscura pegada al blanco del ojo, está el anillo.',
 sg=dict(p='¿Qué es esa banda?',ok=0,o=[['Cobre en la córnea',''],['Sangre en la cámara anterior','sería roja y se acumularía abajo.'],['El borde normal del iris','el iris normal se ve con fibras hasta el borde.'],['Colesterol en la córnea','el arco senil es blanco grisáceo.']]),
 dx=dict(p='¿Qué prueba pides para confirmar tu sospecha?',ok=3,o=[['Saturación de transferrina','es para el hierro.'],['Anticuerpos antinucleares','son para enfermedades autoinmunes.'],['Hormonas tiroideas','no explican el anillo.'],['Ceruloplasmina y cobre en orina','']])),
 caso('hemocirrosis','DG_T14_fig3_histologia_hemocromatosis',[(105,265),(125,215),(170,175),(240,140),(330,112),(430,103),(500,118),(530,170),(532,240),(500,310),(470,370),(420,420),(350,455),(280,455),(205,425),(150,370),(115,320)],
 [(320,280,'Nódulo de regeneración','isla redonda de hepatocitos aislada por cicatriz.'),(595,300,'Banda de fibrosis','rosa y con pocas células: es cicatriz.'),(360,360,'Hierro','puntos azules oscuros dentro de los hepatocitos.'),(860,250,'Otro nódulo','también rodeado: el daño es de todo el hígado.')],
 t='Digestivo T14 · Biopsia de hígado con tinción de hierro · hombre de 57 años con hemocromatosis',q='Rodea <b>un nódulo completo</b>.',
 ok='<b>Nódulos</b> de hepatocitos rodeados de <b>bandas de fibrosis</b> → <b>cirrosis</b>. Lo azul es <b>hierro</b>.',
 como='Dónde mirar: 1) aléjate y busca islas redondas; 2) mira si las rodea una banda rosa; 3) nódulo + banda = cirrosis; 4) después fíjate en el depósito.',
 sg=dict(p='¿Qué son las bandas rosas?',ok=1,o=[['Hepatocitos normales','los hepatocitos están dentro del nódulo.'],['Fibrosis (cicatriz)',''],['Hierro acumulado','el hierro es lo azul oscuro.'],['Vasos dilatados','no hay luz con sangre dentro.']]),
 dx=dict(p='Su ferritina ya es de 48. ¿Qué necesita?',ok=2,o=[['Nada más','con cirrosis, el riesgo de cáncer sigue.'],['Una biopsia cada año','la biopsia casi no se usa.'],['Ecografía periódica de por vida',''],['Cambiar a deferoxamina','es menos eficaz que las sangrías.']]))]
I={f['id'] for f in F};C=F+[c for c in C if c['id'] not in I];h=h[:i]+json.dumps(C,ensure_ascii=False)+h[i+e-i if False else e+i:]
os.makedirs('/home/claude/pub/rodear',exist_ok=True)
for p in(P,'/home/claude/pub/rodear/index.html'):open(p,'w',encoding='utf8').write(h)
o=Image.new('RGB',(1800,max(S[0].height,S[1].height)+S[2].height),'white');o.paste(S[0],(0,0));o.paste(S[1],(900,0));o.paste(S[2],(0,S[0].height));o.thumbnail((1400,1400));o.save('/tmp/w/ent.png');print(len(C))
