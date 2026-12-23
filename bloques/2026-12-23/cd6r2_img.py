import sys,json,base64,io;sys.path[:0]=['/home/claude/mir-estudio/herramientas']
from anotar import anotar
from PIL import Image,ImageDraw,ImageFont
src=open('/home/claude/mir-estudio/bloques/2026-12-23/cd10_img.py').read();M='/home/claude/mir-estudio/media/'
exec(src[src.index('def nuevo'):src.index("B=nuevo(")])
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
# comparativo con tiras reales
T=[('CD_T6_MIR2021_22_ECG',(100,375,462,548),[124,163,202,244,285,331,391,434],'FINO + IRREGULAR','Fibrilación auricular','#b91c1c','Las rayas rojas van unas juntas y otras separadas'),
('CD_T6_MIR2026_11_ECG',(150,640,765,712),[183,285,390,475,545,612,733],'FINO + SIERRA','Flúter','#1d4ed8','Entre los latidos la línea nunca queda plana'),
('CD_T15_MIR2026_25',(44,20,1440,318),[70,146,220,296,373,447,525,601,675,750,827,902,976,1051,1126,1201,1278,1353,1428],'ANCHO + REGULAR','Taquicardia ventricular','#c2410c','Montañas anchas, todas iguales y a la misma distancia'),
('CD_T6_fig13_ECG_FA_preexcitada_sinpie',(1052,95,1390,222),[1085,1130,1160,1210,1250,1297,1335,1382],'ANCHO + IRREGULAR','FA en un Wolff-Parkinson-White','#a21caf','Anchos, rapidísimos y a distancias distintas'),
('CD_T6_fig15_ECG_torsades_completo',(350,172,512,272),[],'ANCHO + SE RETUERCE','Torsades de pointes','#6d28d9','Crece y se encoge; QT largo de base')]
W=1400;RH=235;o=Image.new('RGB',(W,90+RH*len(T)+10),'white');d=ImageDraw.Draw(o);d.text((24,22),'Dos miradas: ¿QRS FINO o ANCHO? ¿Distancias IGUALES o no?',font=ImageFont.truetype(FB,34),fill='#13201f')
for n,(f,c,xs,a,b,col,ex) in enumerate(T):
    y=90+RH*n;im=Image.open(M+f+'.png').convert('RGB').crop(c);s=min(760/im.width,165/im.height);im=im.resize((760,round(im.height*s) if im.height*s>90 else 150),Image.LANCZOS);o.paste(im,(24,y+8));sx=760/(c[2]-c[0])
    for x in xs:
        X=24+(x-c[0])*sx;d.rectangle((X-3,y+im.height+14,X+3,y+im.height+38),fill='#dc2626')
    d.text((815,y+22),a,font=ImageFont.truetype(FB,34),fill=col);d.text((815,y+70),b,font=ImageFont.truetype(FB,28),fill='#13201f')
    w=ex.split();l='';yy=y+112
    for p in w:
        if d.textlength(l+p,font=ImageFont.truetype(FR,24))>555: d.text((815,yy),l,font=ImageFont.truetype(FR,24),fill='#334');yy+=32;l=''
        l+=p+' '
    d.text((815,yy),l,font=ImageFont.truetype(FR,24),fill='#334');d.line((24,y+RH-4,W-24,y+RH-4),fill='#cfd8d6',width=2)
o.save(M+'CD_T6_fino_ancho_tiras_reales.png')
Z=Image.open(M+'CD_T6_fig15_ECG_torsades_completo.png').convert('RGB').resize((1498,684),Image.LANCZOS);Z.save('/tmp/w/zt.png')
anotar('/tmp/w/zt.png',M+'CD_T6_fig15_ECG_torsades_completo_anotada.png',[(1,'#dc2626',(700,560),(812,472),'Ondas PEQUEÑAS…'),(2,'#2563eb',(1120,330),(950,405),'…y aquí GRANDES: la altura crece y se encoge = se RETUERCE')])
P='/home/claude/mir-estudio/io/rodear/index.html';h=open(P,encoding='utf8').read();i=h.index('const C=')+8;C,e=json.JSONDecoder().raw_decode(h[i:])
A=nuevo('preexc','CD_T6_fig13_ECG_FA_preexcitada_sinpie',(1040,76,1395,395),1000,[(1112,98),(1178,98),(1178,218),(1112,218)],
 t='Cardiología T6 · ECG (V4 y V5) · hombre de 24 años con Wolff-Parkinson-White y palpitaciones',q='En <b>V4 (la tira de arriba)</b>, rodea los <b>dos latidos seguidos que están más juntos</b>.',
 ok='Dos latidos casi pegados y otros más separados: es <b>irregular</b>. Además son <b>anchos</b> y rapidísimos → <b>FA en un Wolff-Parkinson-White</b>. Estable: <b>procainamida</b>. Prohibido frenar el nodo (verapamilo, betabloqueante, digoxina, adenosina).',
 como='Dónde mirar: 1) ¿fino o ancho? Aquí ancho, como montañas; 2) ¿distancias iguales? No: hay dos casi juntos; 3) ancho + irregular + más de 200 = piensa en un WPW con FA.',
 sg=dict(p='¿Cómo son estos latidos?',ok=0,o=[['Anchos y a distancias distintas',''],['Anchos y a distancias iguales','eso es una taquicardia ventricular: mide los dos que rodeaste.'],['Finos y a distancias distintas','eso es una FA normal, sin vía accesoria.'],['Finos y a distancias iguales','eso es una paroxística.']]),
 dx=dict(p='¿Qué ritmo es?',ok=0,o=[['FA en un Wolff-Parkinson-White',''],['Taquicardia ventricular','sería regular.'],['Flúter auricular 2:1','sería fino, regular y con dientes de sierra.'],['Torsades de pointes','la altura crecería y se encogería.']]))
B=nuevo('torsades','CD_T6_fig15_ECG_torsades_completo',(346,92,512,275),900,[(424,196),(508,196),(508,268),(424,268)],
 t='Cardiología T6 · Monitor (V2 y V3) · mujer de 81 años con amiodarona, levofloxacino y haloperidol; potasio bajo',q='En <b>V3 (la tira de abajo)</b>, rodea la zona donde las ondas son <b>más altas</b>.',
 ok='Las ondas empiezan pequeñas, <b>crecen</b> y luego se <b>encogen</b>: parece que se <b>retuercen</b> alrededor de la línea → <b>torsades de pointes</b>. Viene de un <b>QT largo</b> → <b>sulfato de magnesio</b>, subir el potasio y retirar los fármacos.',
 como='Dónde mirar: 1) ¿ancho? Sí; 2) ¿todas igual de altas? No: crecen y se encogen; 3) busca en la historia fármacos que alargan el QT o potasio, magnesio o calcio bajos.',
 sg=dict(p='¿Qué le pasa a la altura de las ondas?',ok=0,o=[['Crece y se encoge, como si se retorciera',''],['Es siempre la misma','eso es una taquicardia ventricular monomorfa.'],['No hay ondas, la línea es plana','eso es una asistolia.'],['Son picos finos separados por línea plana','eso serían QRS estrechos.']]),
 dx=dict(p='¿Qué es y qué le das?',ok=0,o=[['Torsades de pointes: sulfato de magnesio',''],['Taquicardia ventricular monomorfa: procainamida','sería de altura constante, y la procainamida alarga más el QT.'],['FA preexcitada: procainamida','no crecería y se encogería en husos.'],['Paroxística: adenosina','sería de QRS fino.']]))
D=nuevo('brugada2','CD_T6_fig18_Brugada',(8,18,358,325),1050,[(41,262),(47,257),(58,260),(72,272),(84,287),(78,293),(66,291),(56,287),(43,292)],
 t='Cardiología T6 · ECG (V1 y V2) · hombre de 38 años que se desmaya durmiendo, con 39 °C de fiebre',q='En el <b>primer latido de V2 (la fila de abajo)</b>, rodea lo que viene <b>justo después del QRS</b>, hasta que la línea se aplana.',
 ok='Después del QRS la línea queda <b>alta y baja en cuesta</b>, como una <b>aleta de tiburón</b>, solo en <b>V1-V2</b> → <b>Brugada</b>. Con síncope: <b>DAI</b> (desfibrilador), y bajar la fiebre, que lo desenmascara.',
 como='Dónde mirar: 1) ve directo a V1 y V2; 2) mira el tramo justo detrás del QRS: ¿vuelve a la línea o se queda alto y baja en cuesta?; 3) hombre joven + de noche o con fiebre + hermano muerto de repente.',
 sg=dict(p='¿Cómo es la línea justo después del QRS?',ok=0,o=[['Alta y baja en cuesta',''],['Plana, a la altura normal','compara con V5 y V6: ahí sí vuelve a la línea.'],['Hundida, por debajo de la línea','eso sería un descenso del ST.'],['Con dientes de sierra','eso sería un flúter.']]),
 dx=dict(p='¿Diagnóstico y tratamiento?',ok=0,o=[['Brugada con síncope: DAI y bajar la fiebre',''],['Infarto anterior: angioplastia','tendría dolor, y las coronarias son normales.'],['Pericarditis: antiinflamatorio','el ST subiría en casi todas las derivaciones.'],['QT largo: betabloqueante','aquí lo anormal es el ST de V1-V2; en el Brugada el betabloqueante no sirve.']]))
C=[A,B,D]+[c for c in C if c['id'] not in('preexc','torsades','brugada2')];h=h[:i]+json.dumps(C,ensure_ascii=False)+h[i+e:]
open(P,'w',encoding='utf8').write(h);open('/home/claude/pub/rodear/index.html','w',encoding='utf8').write(h)
L=[Image.open('/tmp/w/h_%s.png'%k) for k in('preexc','torsades','brugada2')]+[o,Image.open(M+'CD_T6_fig15_ECG_torsades_completo_anotada.png')]
q=Image.new('RGB',(2450,1950),'#777');q.paste(L[0].resize((800,round(800*L[0].height/1000))),(0,0));q.paste(L[1].resize((640,round(640*L[1].height/900))),(0,740));q.paste(L[2].resize((800,round(800*L[2].height/1050))),(0,1240 if L[1].height*640/900+740<1240 else 1460));q.paste(L[3],(830,0));q.paste(L[4].resize((1100,round(1100*L[4].height/L[4].width))),(830,1310));q.save('/tmp/w/h7.png')
