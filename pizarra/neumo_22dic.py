import sys;sys.path.insert(0,'/home/claude/mir-estudio/herramientas')
from anotar import anotar
from PIL import Image
M='/home/claude/mir-estudio/media/';r,b,g='#dc2626','#2563eb','#ea580c'
def f(src,n,marcas,crop=None):
    i=Image.open('/tmp/nm/'+src+'.png').convert('RGB')
    if crop: w,h=i.size;i=i.crop(tuple(int(a*s) for a,s in zip(crop,(w,h,w,h))))
    if i.width<1000: q=1000/i.width;i=i.resize((1000,int(i.height*q)),Image.LANCZOS)
    i.save(M+n+'.png');w,h=i.size
    anotar(M+n+'.png',M+n+'_anotada.png',[(k+1,c,(p[0]*w,p[1]*h),(q[0]*w,q[1]*h),t) for k,(c,p,q,t) in enumerate(marcas)])
f('q2020_p87-001','NM_T3_MIR2020_img14_Rx',[(r,(.08,.50),(.25,.45),'Zona NEGRA sin dibujo de vasos: AIRE en la pleura'),(b,(.50,.90),(.355,.58),'Borde del pulmón colapsado')])
f('m72-001','NM_T6_fig3_angioTC_limpia',[(r,(.20,.40),(.375,.53),'Trombo en la arteria pulmonar derecha: hueco GRIS'),(b,(.72,.75),(.598,.62),'Trombo en la arteria pulmonar izquierda'),(g,(.72,.25),(.56,.40),'Tronco pulmonar: blanco, lleno de contraste')])
f('q2022_p61-001','NM_T6_MIR2022_img14_Rx',[(r,(.05,.40),(.145,.59),'Mancha en la PERIFERIA, con la base en la pleura')],(.115,0,.885,1))
f('m41-000','NM_T3_fig1_derrame_limpia',[(r,(.60,.95),(.80,.80),'Base BLANCA: líquido. No se ve el diafragma'),(b,(.70,.45),(.93,.73),'El seno costofrénico izquierdo ha desaparecido')])
f('q2023_p45-000','NM_T14_MIR2023_img7_TC',[(r,(.56,.90),(.69,.68),'Bronquios DILATADOS en racimo'),(b,(.93,.12),(.835,.31),'Más bronquios dilatados'),(g,(.10,.88),(.25,.70),'El otro pulmón: casi normal, para comparar')])
f('m97-000','NM_T9_fig2_panal_limpia',[(r,(.50,.93),(.37,.83),'PANAL: quistes pegados, en filas, junto a la pleura'),(b,(.95,.93),(.72,.83),'Lo mismo en el otro lado'),(g,(.03,.20),(.22,.42),'El centro del pulmón está mejor conservado')])
f('q2020_p88-000','NM_T11_MIR2020_img15_Rx',[(r,(.08,.40),(.32,.48),'Hilio derecho GRANDE: adenopatías'),(b,(.93,.36),(.745,.45),'Hilio izquierdo GRANDE: adenopatías')],(0,.065,1,.89))
f('m73-000','NM_T6_fig5_gammagrafia_limpia',[(r,(.03,.42),(.115,.24),'Arriba, VENTILACIÓN: el aire llega bien'),(b,(.33,.93),(.14,.655),'Abajo, PERFUSIÓN: faltan zonas de sangre')])
