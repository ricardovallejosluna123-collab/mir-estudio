import re,json,collections,datetime as dt
h=open('live_v86.html').read()
m=re.search(r'var WEEKS = (\[.*?\]);\n',h,re.S); W=json.loads(m.group(1))
F=collections.defaultdict(list); POST={}; DIR={}
NAMEK={'Hematología':'hm','Urología':'ur','Inmunología':'im','Endocrino':'ed','Neurología':'nr','Oftalmología':'of','Pediatría':'pd','Reumatología':'rm','Estadística y Epidemiología':'et'}
for w in W:
  for d in w['days']:
    for t in d['tasks']:
      if t.get('bn') and not t.get('opt'): F[t['t']].append((d['k'],t['bn']))
      mm=re.match(r'Test (\w+): POST',t['tx'])
      if mm: POST[mm.group(1).lower()]=d['k']
      mm=re.match(r'(.+) · Anki directo \((.+)\)',t['tx'])
      if mm and d['k']>='2026-12-08' and mm.group(1) in NAMEK: DIR[NAMEK[mm.group(1)]]=len(mm.group(2).split(','))
MES=['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic']
def f(k): x=dt.date.fromisoformat(k); return '%d %s'%(x.day,MES[x.month-1])
def rng(a,b): return f(a)+' – '+f(b)
def ph(small,title,p): return '   <div class="phase"><small>%s</small><b>%s</b><p>%s</p></div>'%(small,title,p)
TOP={'if':'Top 4','mc':'Top 2','ed':'Top 7','nr':'Top 5','et':'Top 9','tm':'Top 10','rm':'Top 11','pd':'Top 12','hm':'Top 15','ur':'Top 18','im':'Top 19','of':'Top 20'}
NM={'hm':'Hematología (HM)','if':'Infecciosas (IF)','ur':'Urología (UR)','mc':'Miscelánea (MC)','im':'Inmunología (IM)','ed':'Endocrino (ED)','nr':'Neurología (NR)','of':'Oftalmología (OF)','tm':'Traumatología (TM)','pd':'Pediatría (PD)','rm':'Reumatología (RM)','et':'Estadística y Epidemiología (ET)'}
P=[]
P.append(ph('9 nov – 5 dic','✅ Nefrología y Otorrino','Terminadas: Nefrología del 9 al 17 nov y Otorrino del 30 nov al 5 dic, con sus tests POST.'))
g=F['gc']; P.append(ph(rng(g[0][0],g[-1][0]),'Ginecología (GC)','Quedan 6 bloques desde el 8 dic (T21, express y esquemas del T31). Test POST el 15 dic. Tarjetas que te debo: 8, 9 y 10 dic.'))
P.append(ph('hasta 10 dic','Neumología (NM)','TEP B4 (8 dic), asma B1-B4 (9 dic) y repaso de espirometría (10 dic).'))
d=F['dg']; P.append(ph(rng(d[0][0],d[-1][0]),'Digestivo (DG)','%d bloques (con las 2 degrabadas). Repasos del 9 al 12 ene y test POST el %s.'%(sum(b for _,b in d),f(POST['dg']))))
c=[x for x in F['car'] if x[0]>='2026-12-08']; P.append(ph(rng(c[0][0],c[-1][0]),'Cardiología: repaso','%d bloques en vacaciones: repasos híbridos de los Top altos (T4, T5, T10, T6) y los express que faltaban.'%sum(b for _,b in c)))
q=F['psq']; P.append(ph(rng(q[0][0],q[-1][0]),'Psiquiatría (PQ)','%d bloques: T4, T11, T9, T10 completos y los express (T12-14 y T1+T5). Los temas de 0 preguntas quedan fuera.'%sum(b for _,b in q)))
for s in ('hm','if','ur','mc','im','ed','nr','of','tm','pd','rm','et'):
    v=F[s]; a,b=v[0][0],v[-1][0]; n=sum(x for _,x in v)
    days=len(set(k for k,_ in v)); post=POST.get(s)
    mg=(dt.date.fromisoformat(post)-dt.date.fromisoformat(b)).days if post else None
    txt='%d bloques en %d días.'%(n,days)
    if post: txt+=' Test POST el %s (margen de %d días).'%(f(post),mg)
    if DIR.get(s): txt+=' Más %d tema%s directo a Anki (solo los de 1-3 preguntas).'%(DIR[s],'s' if DIR[s]>1 else '')
    P.append(ph(rng(a,b),NM[s]+' · '+TOP[s],txt))
P.append(ph('desde el 8 dic','Anki','Todas las vencidas, sin tope. Nuevas: 55 al día (90 en vacaciones AMIR, 0 en la pausa) hasta quitar el atraso, previsto hacia el 15 mar; después, solo las del día anterior (~35-45). ~12 tarjetas por bloque (Top altos hasta 18, express ~10). Si una semana pasa de 4 h al día, las nuevas bajan a 40.'))
P.append(ph('dic: 2-3 por semana · ene-may: L-V','Mini simulacro','En diciembre, 25-30 preguntas en sus días. Desde enero, 15-20 cada día de lunes a viernes, al acabar los bloques. Falladas y dudosas, con descarte, a Anki.'))
P.append(ph('20 dic – 6 ene','Vacaciones AMIR','Digestivo, repaso de Cardiología y Psiquiatría a 2-4 bloques al día.'))
P.append(ph('24, 25, 30, 31 dic y 1 ene','Pausa','Sin estudio. Solo los repasos de Anki, sin nuevas.'))
P.append(ph('cada 2 semanas','Simulacros SM (de todo el MIR)','En domingo: 20 dic · 10 y 24 ene · 7 y 21 feb · 7 mar · 11 y 25 abr · 16 y 30 may. Ese día, máx. 2 bloques; la corrección va el lunes siguiente.'))
P.append(ph('22 mar – 4 abr','Semana Santa','Endocrino y Neurología con menos bloques; 27-28 mar y 1-2 abr sin bloques.'))
P.append(ph('colchones','Días de reserva','Feb: 11, 18, 24 y 27 · Mar: 5, 17 y 19 (+ 12 mar libre) · Abr: 13, 14, 15 (con la degrabada de NR 2) y 26 · May: 26, 27 y 28 (+ 29 fin de fase). Enero no tiene. Si algo se atrasa en enero, los domingos 3, 17 y 31 pueden subir a 4.'))
new='<div class="phases">\n'+'\n'.join(P)+'\n  </div>'
h2=re.sub(r'<div class="phases">.*?\n  </div>',lambda _:new,h,count=1,flags=re.S)
assert h2!=h
foot='<p class="foot">Los horarios del calendario AMIR están en hora de España; en Lima son 6 horas menos. Toca una tarea una vez para marcarla como lograda, otra para no lograda y otra para dejarla en blanco. Si un día no llegas a todo, márcala como no lograda y sigue: no se dobla nada. Jornada tipo: Anki de 9:00 a 14:00 en dos sesiones, bloques desde las 16:00-16:30, mini simulacro al acabar los bloques y hora tope flexible 23:30. Máximo 4 bloques al día (sábados 4, domingos 2); si te sobra energía, adelanta uno. Los controles de los viernes y los análisis de los domingos son con Claude en el chat. Última revisión: 8 dic 2026 (recuento completo con los 16 manuales y el Libro Gordo; plan de Anki nuevo).</p>'
h3=re.sub(r'<p class="foot">.*?</p>',lambda _:foot,h2,count=1,flags=re.S)
assert h3!=h2
open('live_v86.html','w').write(h3); print('ok', len(P))
