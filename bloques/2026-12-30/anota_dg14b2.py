import sys;sys.path.insert(0,'/home/claude/mir-estudio/herramientas')
from anotar import anotar
from PIL import Image,ImageDraw
M='/home/claude/mir-estudio/media/'
def b(n,pol=()):
    i=Image.open(M+n+'.png').convert('RGB');i=i.resize((1350,i.height*1350//i.width),Image.LANCZOS);d=ImageDraw.Draw(i)
    for c,p in pol:
        q=[(int(x*1.5),int(y*1.5)) for x,y in p];d.line(q+[q[0]],fill=c,width=5)
    i.save('/tmp/w/b.png');return '/tmp/w/b.png'
k=lambda x,y:(int(x*1.5),int(y*1.5))
I=[(294,335),(318,322),(345,345),(338,385),(328,415),(330,458),(308,445),(294,395)];D=[(516,325),(545,325),(560,350),(558,410),(545,450),(526,455),(518,410),(508,365)]
anotar(b('DG_T14_fig6_TC_ganglios',[('#ff3b3b',I),('#ff3b3b',D)]),M+'DG_T14_fig6_TC_anotada.png',[(1,'#dc2626',k(205,300),k(300,380),'Ganglios basales de un lado: más OSCUROS (hipodensos)'),(2,'#dc2626',k(655,300),k(552,380),'Los del otro lado, igual: la lesión es de los DOS lados'),(3,'#2563eb',k(430,130),k(395,270),'Ventrículos laterales: negros porque llevan líquido. Es NORMAL'),(4,'#16a34a',k(640,560),k(490,410),'Tálamo: está justo al lado, más hacia el centro'),(5,'#7c3aed',k(200,560),k(225,425),'Corteza: gris claro. Compáralo con el rojo')])
anotar(b('DG_T14_fig4_kayser_fleischer'),M+'DG_T14_fig4_KF_anotada.png',[(1,'#dc2626',k(190,560),k(75,400),'Anillo pardo oscuro en el BORDE de la córnea = cobre'),(2,'#2563eb',k(330,560),k(260,480),'Iris: aquí se ven sus fibras. El anillo las tapa'),(3,'#16a34a',k(560,500),k(480,330),'Pupila: negra, en el centro. Es normal'),(4,'#7c3aed',k(790,250),k(690,110),'Reflejo de la luz de la lámpara: no es una lesión')])
anotar(b('DG_T14_MIR2021_6_biopsia'),M+'DG_T14_MIR2021_6_biopsia_anotada.png',[(1,'#dc2626',k(500,480),k(612,372),'Zona rosa lisa, SIN núcleos: el depósito (amiloide)'),(2,'#dc2626',k(560,130),k(700,47),'Más depósito: está por todas partes, entre las células'),(3,'#2563eb',k(780,420),k(680,487),'Hepatocitos: morados y con núcleo, aplastados en filas')])
c=Image.new('RGB',(2700,2700),'white')
for n,(x,y) in zip(['DG_T14_fig6_TC_anotada','DG_T14_fig4_KF_anotada','DG_T14_MIR2021_6_biopsia_anotada'],[(0,0),(1350,0),(1350,1250)]): c.paste(Image.open(M+n+'.png'),(x,y))
c.thumbnail((1500,1500));c.save('/tmp/w/q.png')
