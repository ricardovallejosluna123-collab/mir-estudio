import json,re
s=open('plan.html').read()
i=s.find('var WEEKS = ')+len('var WEEKS = ')
W,end=json.JSONDecoder().raw_decode(s[i:])
D={d['k']:d for w in W for d in w['days']}
def T(day,tid,t,time,tx,sub,bn=None,bl=None,opt=0):
    x={"id":f"{day}-{tid}","t":t,"time":time,"tx":tx,"sub":sub,"opt":opt}
    if bn: x["bn"]=bn; x["bl"]=bl or ("%d bloque%s"%(bn,"" if bn==1 else "s"))
    return x
def bl(n): return "%d bloque%s"%(n,"" if n==1 else "s")
# 1) quitar noches de Cardio y Neumo T1 (16 nov - 5 dic) para recolocarlas
for k,d in D.items():
    if '2026-11-16'<=k<='2026-11-30':
        d['tasks']=[t for t in d['tasks'] if t['t'] not in('car','neu')]
# T12(a) del lunes 16 ya estaba como car -> quitado
# 2) notas en el domingo 15 (pasado)
for t in D['2026-11-15']['tasks']:
    if t['id'].endswith('-tarde'): t['sub']="Bloque 1/3 hecho en la madrugada del lunes 16. Los bloques 2 y 3 pasan al lunes 16 a las 18:30."
    if t['id'].endswith('-cardio'): t['sub']="Bloque 1 enviado. Los bloques 2 y 3 pasan al miércoles 18 (23:00). No es retraso: estaba pendiente."
    if t['id'].endswith('-noche'): t['sub']="Pasa al domingo 22 (23:00). Solo se mueve Neumología."
    if t['id'].endswith('-analisis'): t['sub']="Hecho el lunes 16 a la 01:30 (en el chat con Claude)."
# 3) lunes 16
d=D['2026-11-16']
d['tasks']=[t for t in d['tasks']]  # clase, anki
ins=[]
d['tasks']=[
 d['tasks'][0],
 T('2026-11-16','leech1','rep','Tarde',"Leeches · tanda 1 (Neumología + Dermatología, ≈17 tarjetas)","Claude las rehace y te da un archivo; tú solo lo importas (≈10 min) y retiras las viejas. Hecho antes del Anki."),
 next(t for t in d['tasks'] if t['t']=='ank'),
 T('2026-11-16','t4','nf','18:30',"Libro Gordo NF + Estudio NF: T4 · bloques 2 y 3","B2: FRA parenquimatoso (NTA) + posrenal. B3: diagnóstico, sedimento, tratamiento y diálisis (AEIOU). El B1 se hizo en la madrugada.",2,bl(2)),
 T('2026-11-16','noche','car','23:00',"Cardiología T12 · Pericardio (a)","Pericarditis aguda, derrame, taponamiento y constrictiva. Pasa de las 20:00 a la noche para que el día respire.",2,bl(2)),
]
# 4) martes 17
d=D['2026-11-17']
d['tasks'].insert(1,T('2026-11-17','t6','rep','Mañana',"Nefrología T6 · mazo de Anki (Top 08) con Claude","Claude lo prepara (tubulopatías hereditarias, directo a Anki); tú lo importas. Si pasas la transcripción de la clase del lunes, se añaden también las tarjetas del profesor."))
d['tasks'].append(T('2026-11-17','noche','car','23:00',"Cardiología T12 · Pericardio (b)","Fin de pericardio.",2,bl(2)))
# miercoles 18
d=D['2026-11-18']
d['tasks'].insert(d['tasks'].index(next(t for t in d['tasks'] if t['t']=='ank'))+1,T('2026-11-18','leech2','rep','Tarde',"Leeches · tanda 2 (Cardiología: taquicardias e IC, ≈17)","Claude las rehace; tú importas el archivo y retiras las viejas."))
d['tasks'].append(T('2026-11-18','noche','car','23:00',"Cardiología T8 · Valvulopatías (a): bloques 2 y 3","Pasa del domingo 15. B2 insuficiencia mitral (con LG MIR 2017 #60); B3 prolapso mitral y comparativo mitral (LG 2017 #8 y 2024 #116).",2,bl(2)))
# resto de noches de Cardio
cardio=[
 ('2026-11-19',"Cardiología T8 · Valvulopatías (b)","Estenosis e insuficiencia aórtica y tricúspide, según el manual.",2),
 ('2026-11-20',"Cardiología T8 (b) fin + T9 · HTA (a)","Cierra valvulopatías (1 bloque) y empieza HTA (1 bloque).",2),
 ('2026-11-21',"Cardiología T9 · HTA (a) fin + (b)","Cierra HTA (a) (1 bloque) y empieza HTA (b) (1 bloque).",2),
 ('2026-11-23',"Cardiología T9 · HTA (b) fin + T11 · Miocardio (a)","1 bloque + 1 bloque.",2),
 ('2026-11-24',"Cardiología T11 · Miocardio (a) fin + (b)","1 bloque + 1 bloque.",2),
 ('2026-11-25',"Cardiología T11 · Miocardio (b) fin","Solo 1 bloque: es día de Ginecología pesado (T18 al T22).",1),
 ('2026-11-26',"Cardiología T13 · Congénitas (a)","2 bloques.",2),
 ('2026-11-27',"Cardiología T13 · Congénitas (b)","2 bloques.",2),
 ('2026-11-28',"Cardiología T3 · Fármacos (a)","2 bloques.",2),
 ('2026-11-29',"Cardiología T3 · Fármacos (b)","2 bloques. Domingo por la noche.",2),
 ('2026-11-30',"Cardiología T7 · Bradicardias","Tras la masterclass de Otorrino. 2 bloques.",2),
]
for k,tx,sub,n in cardio:
    D[k]['tasks'].append(T(k,'noche','car','23:00',tx,sub,n,bl(n)))
# domingo 22 y 29
D['2026-11-22']['tasks'].append(T('2026-11-22','noche','neu','23:00',"Neumología T1 · Hipoxemia II","Pasa del domingo 15. Es el único tema de Neumología que se movió.",1,bl(1)))
D['2026-11-29']['tasks'].append(T('2026-11-29','neuanki','neu','Tarde',"Neumología T1 · Anki + flujograma V/Q y DLCO con Claude","Cierra Neumología T1: tarjetas por bloque, cuadro resumen y flujograma. Claude lo prepara; tú importas.",None))
D['2026-11-22']['tasks'].append(T('2026-11-22','buf','libre','Tarde',"Colchón de la semana: lo que no se hizo","Solo si quedó algo pendiente de la semana. Si no, descansa.",None,None,1))
# tandas de leeches 3
D['2026-11-20']['tasks'].insert(1,T('2026-11-20','leech3','rep','Tarde',"Leeches · tanda 3 (Cardiología: aorta, cardiopatía isquémica y resto, ≈16)","Cierra las 50 peores. Claude las rehace; tú importas el archivo y retiras las viejas."))
# orden: Sort tasks within day: keep list order but ensure noche last
for k,d in D.items():
    if '2026-11-16'<=k<='2026-12-05':
        d['tasks'].sort(key=lambda t:(0 if t['id'].endswith('-noche') or t['id'].endswith('-buf') else -1)) if False else None
t22=D['2026-11-22']['tasks']
nn=[t for t in t22 if t['id'].endswith('-noche')]
t22[:]=[t for t in t22 if not t['id'].endswith('-noche')]+nn
t29=D['2026-11-29']['tasks']
nn=[t for t in t29 if t['id'].endswith('-noche')]
t29[:]=[t for t in t29 if not t['id'].endswith('-noche')]+nn
# fase NF en el resumen
out=s[:i]+json.dumps(W,ensure_ascii=False)+s[i+end:]
out=out.replace("Los bloques de la noche son de las 23:00 a la 1:00.","Los bloques de la noche son de las 23:00 a la 1:00. Reprogramado el lunes 16 de noviembre: desde ese día cada noche tiene como máximo 2 bloques y los domingos quedan de colchón; lo que se mueve se anota en la tarea de origen.")
open('plan.html','w').write(out)
# resumen
for k in sorted(D):
    if '2026-11-15'<=k<='2026-12-05':
        print(k,D[k]['wd'],sum(t.get('bn',0) for t in D[k]['tasks']),' | '.join(t['time']+' '+t['tx'][:48] for t in D[k]['tasks']))
