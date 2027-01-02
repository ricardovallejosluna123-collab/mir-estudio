# Imágenes anotadas del 2 ene (para las correcciones, la Pizarra y las tarjetas)
import sys;sys.path.insert(0,'/home/claude/mir-estudio/herramientas')
from anotar import anotar
from PIL import Image
M='/home/claude/mir-estudio/media/';r,b,g,o='#dc2626','#2563eb','#16a34a','#d97706'
def a(n,L): anotar(M+n+'.png',M+n+'_anotada.png',L)
a('DG_T33_MIR2023_22_TC',[(1,r,(560,250),(680,395),'PUNTOS BLANCOS de calcio dentro del páncreas'),(2,r,(980,360),(875,435),'Más calcio, repartido: por eso es crónica'),(3,b,(1200,760),(1080,720),'Quiste del riñón izquierdo: casual'),(4,g,(780,600),(725,590),'Aorta, delante de la vértebra')])
Image.open(M+'DG_T41_MIR2023_21_TC.png').convert('RGB').crop((0,0,1339,1045)).save(M+'DG_T41_MIR2023_21_TC_axial.png')
a('DG_T41_MIR2023_21_TC_axial',[(1,r,(190,300),(315,370),'CIEGO de pared gruesa, inflamado'),(2,o,(180,640),(310,500),'LÍQUIDO sin un borde que lo cierre: no es un absceso'),(3,g,(880,400),(985,530),'El otro lado: grasa negra y limpia')])
a('DG_T42_MIR2025_19_TC',[(1,r,(880,330),(735,300),'SIGMA con la pared muy gruesa'),(2,b,(560,200),(635,255),'DIVERTÍCULOS: bolsitas de aire en el borde'),(3,o,(480,330),(585,345),'GRASA SUCIA, gris en vez de negra')])
a('DG_T42_MIR2019_13_colonoscopia',[(1,r,(420,120),(500,160),'DIVERTÍCULO: agujero en la pared'),(2,r,(450,600),(575,500),'Otro divertículo, visto de lado'),(3,b,(1000,760),(930,620),'LUZ del colon: por aquí sigue el tubo'),(4,g,(850,250),(770,330),'Mucosa sana, sin inflamación')])
Image.open(M+'DG_T24_MIR2022_17_TC.png').convert('RGB').crop((6,130,577,615)).resize((1142,970),Image.LANCZOS).save(M+'DG_T24_MIR2022_17_TC_zoom.png')
a('DG_T24_MIR2022_17_TC_zoom',[(1,r,(250,520),(405,420),'TAPÓN: pared gruesa e irregular en la salida'),(2,b,(960,300),(760,350),'ESTÓMAGO enorme, lleno de líquido'),(3,o,(430,60),(560,240),'RESTOS de comida: lleva días sin vaciarse')])
a('DG_T24_MIR2021_3_pieza',[(1,r,(620,640),(500,520),'TUMOR sólido, abierto por la mitad'),(2,g,(560,90),(400,170),'MUCOSA: el tumor está debajo, en la pared'),(3,b,(1000,30),(1090,150),'Núcleos ALARGADOS: células fusiformes')])
a('DG_T45_MIR2017_3_TC',[(1,r,(960,300),(800,350),'ARTERIA mesentérica superior (flecha 2)'),(2,b,(1010,420),(900,410),'VENA RENAL izquierda: pasa por la pinza'),(3,o,(720,520),(805,455),'AORTA (flecha 1), pegada a la vértebra'),(4,g,(620,300),(715,320),'VENA mesentérica superior (flecha 3), lado del hígado')])
a('DG_T45_MIR2020_16_Rx',[(1,r,(330,130),(470,230),'ASAS con aire, dilatadas'),(2,r,(60,160),(170,190),'También en el otro lado: por todas partes'),(3,b,(720,330),(640,270),'HECES en el colon: no hay un tapón claro')])
a('DG_T45_MIR2026_3_TC',[(1,r,(1160,560),(1040,460),'COLON DESCENDENTE: pared muy gruesa, en capas'),(2,b,(1130,110),(1000,205),'LUZ estrecha, con poco aire'),(3,g,(700,140),(800,250),'RIÑÓN izquierdo, normal')])
N=['DG_T33_MIR2023_22_TC','DG_T41_MIR2023_21_TC_axial','DG_T42_MIR2025_19_TC','DG_T42_MIR2019_13_colonoscopia','DG_T24_MIR2022_17_TC_zoom','DG_T24_MIR2021_3_pieza','DG_T45_MIR2017_3_TC','DG_T45_MIR2020_16_Rx','DG_T45_MIR2026_3_TC']
W=Image.new('RGB',(1950,2100),'#777');x=y=h=0
for n in N:
    i=Image.open(M+n+'_anotada.png');i.thumbnail((640,690))
    if x+i.width>1950:x=0;y+=h+8;h=0
    W.paste(i,(x,y));x+=i.width+8;h=max(h,i.height)
W.crop((0,0,1950,y+h)).save('/tmp/w/h.png')
