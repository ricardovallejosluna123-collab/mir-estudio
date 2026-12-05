import json,re,datetime as dt
S='/tmp/claude-0/-home-claude/4f750254-5a5c-582c-8f01-fc0d9a89d5e0/scratchpad/'
h=open(S+'plan/plan_live.html').read()
W=json.load(open(S+'plan/weeks_final.json'))
A=json.load(open(S+'cal/alloc.json'))
MES=['','ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic']
def f(s):
    d=dt.date.fromisoformat(s); return '%d %s'%(d.day,MES[d.month])
# 1) WEEKS
h=re.sub(r'var WEEKS\s*=\s*\[.*?\];\s*\n', lambda m:'var WEEKS = '+json.dumps(W,ensure_ascii=False)+';\n', h, count=1, flags=re.S)
# 2) tipos nuevos
h=h.replace("bq:'Banco de preguntas',libre:'Libre'};","bq:'Banco de preguntas',libre:'Libre',hm:'Hematología',if:'Infecciosas',ur:'Urología',mc:'Miscelánea',im:'Inmunología',ed:'Endocrino',nr:'Neurología',of:'Oftalmología',tm:'Traumatología',pd:'Pediatría',rm:'Reumatología',et:'Estadística'};")
assert "hm:'Hematología'" in h
css_l="--hm:#b42318; --if:#3f7d20; --ur:#0b6aa2; --mc:#7a3fb8; --im:#0f766e; --ed:#a16207; --nr:#4338ca; --of:#0e7490; --tm:#9a3412; --pd:#be185d; --rm:#4d7c0f; --et:#475569;"
css_d="--hm:#ff8a7a; --if:#93d36b; --ur:#7cc4f5; --mc:#c9a3ff; --im:#5fd6c3; --ed:#f2c14e; --nr:#a5b4fc; --of:#67d3e8; --tm:#ffab7a; --pd:#ff8fbd; --rm:#b5e36b; --et:#cbd5e1;"
h=h.replace(" --ok:#17803d; --ok-soft:#dcf2e3; --miss:#c2410c; --miss-soft:#fde7dc;"," --ok:#17803d; --ok-soft:#dcf2e3; --miss:#c2410c; --miss-soft:#fde7dc;\n "+css_l,1)
h=h.replace(" --ok:#5fd68a; --ok-soft:#173a26; --miss:#ff9a68; --miss-soft:#44230f; color-scheme:dark}}"," --ok:#5fd68a; --ok-soft:#173a26; --miss:#ff9a68; --miss-soft:#44230f; "+css_d+" color-scheme:dark}}",1)
h=h.replace(" --ok:#5fd68a; --ok-soft:#173a26; --miss:#ff9a68; --miss-soft:#44230f; color-scheme:dark}\n"," --ok:#5fd68a; --ok-soft:#173a26; --miss:#ff9a68; --miss-soft:#44230f; "+css_d+" color-scheme:dark}\n",1)
assert h.count('--hm:')==3, h.count('--hm:')
h=h.replace(".task.bq{--c:var(--bq)} .task.libre{--c:var(--libre)}",".task.bq{--c:var(--bq)} .task.libre{--c:var(--libre)}\n"+' '.join('.task.%s{--c:var(--%s)}'%(c,c) for c in ['hm','if','ur','mc','im','ed','nr','of','tm','pd','rm','et']))
# 3) cabecera
old_sub=re.search(r'<p class="sub">Del lunes 9 de noviembre.*?</p>',h).group(0)
h=h.replace(old_sub,'<p class="sub">Del lunes 9 de noviembre de 2026 al domingo 30 de mayo de 2027: toda la Fase de Contacto, con los bloques exactos de cada día. Toca una tarea una vez para marcarla como lograda, otra vez para marcarla como no lograda, y una tercera para dejarla en blanco. Se guarda sola.</p>')
# 4) fases
ph=[('9 – 17 nov','Nefrología (NF)','Clases el lunes 9 y el lunes 16. Estudio del 10 al 14 y repaso con test el 17.'),
('18 – 28 nov','Ginecología (GC)','Clases el jueves 19 y el lunes 23. Estudio del 18 al 28; repaso y test POST el 8 de dic. Tarjetas pendientes del 4 al 9 de dic, en formato nuevo.'),
('30 nov – 5 dic','Otorrino (OR)','Masterclass el lunes 30. Estudio del 1 al 4 (18 bloques). El sábado 5, repaso y test POST.'),
('desde el 2 dic','Anki','Todas las vencidas (sin tope), 70 nuevas repartidas por asignatura; 120 en vacaciones. Formato nuevo de tarjetas y Temporizador MIR de 25 s.'),
('9 dic – 15 ene','Digestivo (DG)','Clases el 9 y el 14 de dic. Estudio del 10 al 22 de dic y del 5 al 8 de ene (58 bloques), repaso del 9 al 12 y test POST el 15.'),
('20 dic – 6 ene','Vacaciones AMIR','Repasos híbridos de Cardiología, Psiquiatría y express de Digestivo, a 2-3 bloques al día.'),
('24, 25, 30, 31 dic y 1 ene','Pausa','Sin estudio. Solo tus repasos de Anki.')]
for k,v in A['summary'].items():
    ph.append(('%s – %s'%(f(v['first']),f(v['last'])),'%s (%s) · Top %d'%(v['name'],k,v['top']),'%d bloques en %d días. Test POST el %s (margen de %d días).%s'%(v['blocks'],v['days'],f(v['test']),v['margin'],(' Más %d tema%s directo a Anki.'%(v['anki'],'' if v['anki']==1 else 's')) if v['anki'] else '')))
ph+= [('cada 2 semanas','Simulacros SM (de todo el MIR)','En domingo: 6 y 20 dic · 10 y 24 ene · 7 y 21 feb · 7 mar · 11 y 25 abr · 16 y 30 may. Ese día, máx. 2 bloques; la corrección va el lunes siguiente.'),
('22 mar – 4 abr','Semana Santa','Neurología a 2 bloques al día; 27-28 mar y 2 abr descanso; 1 abr Anki al día; 8, 9, 13 y 14 abr repaso de Top altos.'),
('colchones','Días de reserva','4-5 feb, 26-27 feb, 15 abr, 26 abr y 22-28 may. Además, los domingos pueden subir a 3 bloques si algo se atrasa. 12 mar libre.')]
html='\n'.join('   <div class="phase"><small>%s</small><b>%s</b><p>%s</p></div>'%x for x in ph)
h=re.sub(r'(<div class="phases">\n).*?(\n  </div>\n </section>)',lambda m:m.group(1)+html+m.group(2),h,count=1,flags=re.S)
# 5) pie
foot=re.search(r'<p class="foot">.*?</p>',h,re.S).group(0)
h=h.replace(foot,'<p class="foot">Los horarios del calendario AMIR están en hora de España; en Lima son 6 horas menos. Los controles de los viernes y los análisis de los domingos son contigo y con Claude en el chat. Si un día no llegas a todo, marca la tarea como no lograda y sigue con el siguiente: no se dobla nada. Jornada tipo: Anki de 9:00 a 14:00 en dos sesiones, bloques de 16:30 a 19:30 (+30 min de margen), banco o 3.ª sesión de Anki de 20:00 a 21:00. Replanificado el miércoles 2 de diciembre: plan completo hasta el 30 de mayo (424 bloques de enero a mayo contados en los manuales, más los de diciembre y la primera semana de enero), sábados de 4 bloques, domingos de 2, simulacros cada 2 semanas en domingo y Anki sin tope de repasos. Historial anterior: reprogramado el 16, 22 y 27 de noviembre (ver tareas de esos días).</p>')
open(S+'plan/plan_final.html','w').write(h)
print(len(h))
