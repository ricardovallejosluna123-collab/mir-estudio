import sys,json,re;sys.path[:0]=['/home/claude/mir-estudio/herramientas']
from anotar import anotar
from PIL import Image,ImageDraw
import base64,io
src=open('/home/claude/mir-estudio/bloques/2026-12-23/cd10_img.py').read();M='/home/claude/mir-estudio/media/'
exec(src[src.index('def nuevo'):src.index("B=nuevo(")])
Image.open(M+'CD_T6_MIR2025_13_ECG.png').convert('RGB').crop((6,8,1550,1060)).save(M+'CD_T6_MIR2025_13_ECG_miembros.png')
anotar(M+'CD_T6_MIR2025_13_ECG_miembros.png',M+'CD_T6_MIR2025_13_ECG_miembros_anotada.png',[(1,'#dc2626',(860,900),(735,985),'aVF: DIENTES DE SIERRA, sin línea plana'),(2,'#2563eb',(900,215),(1010,262),'II: dos ondas de sierra por cada QRS (2:1)')])
P='/home/claude/mir-estudio/io/rodear/index.html';h=open(P,encoding='utf8').read();i=h.index('const C=')+8;C,e=json.JSONDecoder().raw_decode(h[i:])
F=nuevo('fluter26','CD_T6_MIR2026_11_ECG',(25,435,765,740),1200,[(193,672),(212,655),(245,650),(276,655),(278,708),(245,712),(210,712),(193,705)],
 t='Cardiología T6 · ECG (derivaciones III, aVF y tira de II) · hombre de 63 años con palpitaciones desde hace 3 horas',q='En la <b>fila de abajo</b>, rodea la línea que hay <b>entre el tercer y el cuarto latido</b>.',
 ok='Entre latido y latido la línea <b>nunca queda plana</b>: sube y baja en <b>dientes de sierra</b> = ondas F → <b>flúter común</b>. Aquí el nodo deja pasar a ratos 1 de 2 y a ratos 1 de 3: por eso las distancias cambian un poco. Definitivo: <b>ablación del istmo cavotricuspídeo</b>.',
 como='Dónde mirar: 1) ve a II, III y aVF; 2) mira la línea ENTRE los QRS, no los QRS; 3) ¿ondas iguales, una pegada a la otra, sin tramo plano? Es sierra.',
 sg=dict(p='¿Cómo es la línea entre los latidos?',ok=0,o=[['Ondas iguales y seguidas, sin tramo plano',''],['Temblor desordenado, cada onda distinta','eso sería fibrilación auricular.'],['Plana, con una onda P antes de cada QRS','eso sería ritmo sinusal.'],['Plana, sin ninguna onda','eso haría pensar en una paroxística.']]),
 dx=dict(p='¿Qué ritmo es?',ok=0,o=[['Flúter auricular común',''],['Fibrilación auricular','es irregular de verdad y sin ondas organizadas.'],['Taquicardia intranodal','sería totalmente regular y sin sierra.'],['Taquicardia ventricular','el QRS sería ancho.']]))
A=nuevo('fa21','CD_T6_MIR2021_22_ECG',(45,350,820,925),1200,[(320,395),(402,395),(402,545),(320,545)],
 t='Cardiología T6 · ECG (II, aVL, III y aVF) · mujer de 60 años con mareo y sudor desde hace media hora',q='En la <b>fila de arriba, a la izquierda (II)</b>, rodea los <b>dos latidos seguidos que están más separados</b> entre sí.',
 ok='Unos latidos van pegados y otros separados, <b>sin ningún orden</b>: es <b>irregular</b>. No hay ondas P y el QRS es estrecho → <b>fibrilación auricular</b>.',
 como='Dónde mirar: 1) marca con un papel la distancia entre dos QRS y muévelo: si no coincide nunca, es irregular; 2) busca una P antes de cada QRS: no hay; 3) QRS fino = viene de arriba.',
 sg=dict(p='¿Cómo son las distancias entre los QRS?',ok=0,o=[['Todas distintas, sin patrón',''],['Todas iguales','mide de nuevo: el hueco que rodeaste es mayor que los demás.'],['Cada vez más largas hasta que falta un latido','eso sería un bloqueo, con ondas P visibles.'],['Iguales, con una pausa cada 3 latidos','no hay ningún patrón que se repita.']]),
 dx=dict(p='¿Qué ritmo es?',ok=0,o=[['Fibrilación auricular',''],['Taquicardia sinusal','sería regular y con ondas P.'],['Flúter auricular 2:1','sería regular, a 150, con dientes de sierra.'],['Taquicardia ventricular','el QRS sería ancho.']]))
C=[F,A]+[c for c in C if c['id'] not in('fluter26','fa21')];h=h[:i]+json.dumps(C,ensure_ascii=False)+h[i+e:]
open(P,'w',encoding='utf8').write(h);open('/home/claude/pub/rodear/index.html','w',encoding='utf8').write(h)
L=[Image.open('/tmp/w/h_fluter26.png'),Image.open('/tmp/w/h_fa21.png'),Image.open(M+'CD_T6_MIR2025_13_ECG_miembros_anotada.png').resize((900,round(900*1190/1544)))]
o=Image.new('RGB',(2120,900));o.paste(L[0],(0,0));o.paste(L[1].resize((900,round(900*L[1].height/1200))),(0,L[0].height+5));o.paste(L[2],(1210,0));o.save('/tmp/w/h6.png')
