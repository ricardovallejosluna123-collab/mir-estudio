# -*- coding: utf-8 -*-
# Pasa el calendario final (cal/data.json) al Plan de Estudio MIR, conservando los ids (y por tanto lo marcado).
import json, re, datetime as dt, copy
S = '/tmp/claude-0/-home-claude/4f750254-5a5c-582c-8f01-fc0d9a89d5e0/scratchpad/'
h = open(S + 'plan/plan_live.html').read()
m = re.search(r'var WEEKS\s*=\s*(\[.*?\]);\s*\n', h, re.S)
W = json.loads(m.group(1))
CAL = {x['d']: x for x in json.load(open(S + 'cal/data.json'))['days']}
A = json.load(open(S + 'cal/alloc.json'))
D = dt.date
WD = ['Lun', 'Mar', 'Mié', 'Jue', 'Vie', 'Sáb', 'Dom']
MES = ['', 'ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic']
NAME = A['name']; NAME.update({'DG': 'Digestivo'})
TCODE = {'HM': 'hm', 'IF': 'if', 'UR': 'ur', 'MC': 'mc', 'IM': 'im', 'ED': 'ed', 'NR': 'nr', 'OF': 'of', 'TM': 'tm', 'PD': 'pd', 'RM': 'rm', 'ET': 'et', 'DG': 'dg'}
CIERRE = [
    dict(t='rep', time='Cierre del día', tx='✅ Tarjetas del día generadas (Claude)', sub='Las tarjetas de cada bloque se generan justo después de corregirlo. Ningún bloque está terminado hasta que sus tarjetas están en Anki.', bl='No suma bloques', opt=0, sfx='cierre1'),
    dict(t='rep', time='Cierre del día', tx='✅ Tarjetas del día importadas en Anki', sub='Una sola importación por la noche, con el Anki abierto en la PC. Si queda en rojo, se hace al día siguiente antes que nada.', bl='No suma bloques', opt=0, sfx='cierre2')]

def task(k, sfx, t, time, tx, sub='', bn=None, bl=None, opt=0):
    d = dict(id=k + '-' + sfx, t=t, time=time, tx=tx, sub=sub, opt=opt)
    if bn is not None: d['bn'] = bn
    if bl is not None: d['bl'] = bl
    return d

def bl_txt(n): return '%d bloque%s' % (n, '' if n == 1 else 's')

# ---------------- 1) días ya existentes (2 dic – 7 ene): ajustes puntuales ----------------
days = {d['k']: d for w in W for d in w['days']}
def T(k, sfx):
    for t in days[k]['tasks']:
        if t['id'] == k + '-' + sfx: return t
    raise KeyError(k + sfx)
def drop(k, sfx):
    days[k]['tasks'] = [t for t in days[k]['tasks'] if t['id'] != k + '-' + sfx]
def ins(k, t, before='cierre1'):
    L = days[k]['tasks']; ids = [x['id'] for x in L]
    i = ids.index(k + '-' + before) if (k + '-' + before) in ids else len(L)
    L.insert(i, t)

for k, d in days.items():
    if k < '2026-12-02': continue
    for t in d['tasks']:
        if t['t'] == 'ank':
            t['tx'] = (t['tx'].replace('Anki · 400 repasos', 'Anki · todas las vencidas')
                       .replace('Anki · repasos (tope 500) + 120 nuevas', 'Anki · todas las vencidas + 120 nuevas'))
        t['tx'] = t['tx'].replace('Subir nuevas a 120 y tope de repasos a 500 (vacaciones)', 'Subir nuevas a 120 (vacaciones)')
        t['tx'] = t['tx'].replace('volver a 120 nuevas y tope 500;', 'volver a 120 nuevas;')
# sáb 5 / dom 6: el simulacro pasa al domingo
drop('2026-12-05', 'sm'); T('2026-12-05', 'anki')['time'] = '10:00'
c = T('2026-12-05', 'car'); c.update(tx='Cardiología T3 · Fármacos B2-B4 (fin)', bn=3, bl='3 bloques', sub='El B4 pasa del domingo 6 (el simulacro se hace el domingo).')
ins('2026-12-05', task('2026-12-05', 'tep', 'neu', 'Tarde', 'Neumología T6 · TEP (b) B3', 'Pasa del domingo 6.', 1, '1 bloque'), 'deuda0')
c = T('2026-12-06', 'car'); c.update(tx='Cardiología T7 · Bradicardias B1-B2 (fin de Cardiología)', bn=2, bl='2 bloques', sub='Día de simulacro: solo 2 bloques.')
drop('2026-12-06', 'tep'); drop('2026-12-06', 'banco'); drop('2026-12-06', 'tarde')
T('2026-12-06', 'anki')['time'] = '14:00'
days['2026-12-06']['tasks'].insert(0, task('2026-12-06', 'sm', 'rep', '08:00', 'Simulacro SM 05 (de todo el MIR)', 'Oficial el sábado 5; lo haces hoy. 4 h 30 en condiciones de examen. La corrección (VTS 05) va el miércoles 9.'))
days['2026-12-06']['badge'] = 'Simulacro'
ins('2026-12-08', task('2026-12-08', 'tep', 'neu', 'Tarde', 'Neumología T6 · TEP (b) B4 (fin)', 'Pasa del domingo 6.', 1, '1 bloque'), 'rep')
drop('2026-12-08', 'banco')
# sáb 12 / dom 13
drop('2026-12-12', 'sm'); T('2026-12-12', 'anki')['time'] = '10:00'
T('2026-12-12', 'dg').update(tx='Libro Gordo DG + Estudio DG: T28 · Enfermedad inflamatoria intestinal (Top 04) B1-B4 (fin)', bn=4, bl='4 bloques')
T('2026-12-13', 'dg').update(tx='Libro Gordo DG + Estudio DG: T36 · Enfermedades inflamatorias del esófago (Top 05) B1-B2', bn=2, bl='2 bloques', sub='El B4 de la EII pasa al sábado 12 y el B3 del esófago al martes 15.')
ins('2026-12-15', task('2026-12-15', 't36', 'dg', 'Tarde', 'Libro Gordo DG + Estudio DG: T36 · Esófago B3 (fin)', 'Pasa del domingo 13.', 1, '1 bloque'))
drop('2026-12-14', 'vts')
# vie 18 / sáb 19
T('2026-12-19', 'dg').update(tx='Libro Gordo DG + Estudio DG: T43 · Obstrucción B3 (fin) + T50 · Patología anal y perianal (Top 14) B1-B3', bn=4, bl='4 bloques', sub='El B2 de obstrucción pasa al viernes 18 (sábado máx. 4).')
ins('2026-12-18', task('2026-12-18', 't43', 'dg', 'Tarde', 'Libro Gordo DG + Estudio DG: T43 · Obstrucción intestinal B2', 'Pasa del sábado 19.', 1, '1 bloque'), 'control')
# dom 20 (simulacro SM 06) / lun 21 (corrección) / mar 22
T('2026-12-20', 'dgex').update(tx='Libro Gordo DG + Estudio DG: express T5+T7 · express T14', bn=2, bl='2 bloques', sub='Día de simulacro: el express de T33 pasa al martes 22.')
drop('2026-12-20', 'banco'); drop('2026-12-20', 'tarde'); T('2026-12-20', 'anki')['time'] = '14:00'
days['2026-12-20']['tasks'].insert(0, task('2026-12-20', 'sm', 'rep', '08:00', 'Simulacro SM 06 (de todo el MIR)', 'Oficial el sábado 12; se separa una semana del SM 05 para no hacer dos seguidos. La corrección va mañana.'))
days['2026-12-20']['badge'] = 'Vacaciones AMIR · Simulacro'
drop('2026-12-21', 'banco')
ins('2026-12-21', task('2026-12-21', 'vts', 'rep', '20:00', 'Corrección del simulacro SM 06 (VTS 06 grabado + revisar falladas)', 'Las falladas y dudosas se las pasas a Claude: van a Anki.'))
ins('2026-12-22', task('2026-12-22', 'dgt33', 'dg', 'Tras el repaso', 'Libro Gordo DG + Estudio DG: express T33 · Pancreatitis crónica', 'Pasa del domingo 20.', 1, '1 bloque'))

# ---------------- 2) del 8 de enero al 30 de mayo: generado desde el calendario ----------------
def label_items(items):
    """items del calendario de una misma asignatura → (tx, bn, sub)"""
    parts = []; qs = []; bn = 0
    for it in items:
        if 'label' in it:  # tarea que venía del Plan (Digestivo, 8 ene)
            parts.append(it['label'].split(' · ', 1)[1] if it['label'].startswith('DG · ') else it['label']); bn += it['n']; continue
        n = it['b'] - it['a'] + 1; bn += n
        if it['kind'] == 'exp':
            parts.append('express %s · %s (Top %02d)' % (it['t'], it['name'], it['top']))
        else:
            r = 'B%d' % it['a'] if it['a'] == it['b'] else 'B%d-B%d' % (it['a'], it['b'])
            if it['b'] == it['n']: r += ' (fin)'
            parts.append('%s · %s (Top %02d) %s' % (it['t'], it['name'], it['top'], r))
        qs.append('%s: %d' % (it['t'], it['q']))
    return parts, bn, ('Preguntas MIR en el Libro Gordo · ' + ' · '.join(qs)) if qs else ''

SUBJ_ORDER = []
new_days = []
d = D(2027, 1, 8)
while d <= D(2027, 5, 30):
    k = d.isoformat(); x = CAL[k]; wd = d.weekday()
    ev = x['ev']; kinds = [e[0] for e in ev]
    sm = [e[1] for e in ev if e[0] == 'sm']
    fest = [e[1] for e in ev if e[0] in ('fest', 'fin')]
    descanso = any(t in ('Descanso', 'LIBRE · asunto personal (sin bloques)') for t in fest)
    free = (x['used'] == 0 and not descanso and k not in ('2027-01-09', '2027-01-11'))
    badge = ''
    if D(2027, 3, 22) <= d <= D(2027, 4, 4): badge = 'Semana Santa'
    if sm: badge = (badge + ' · ' if badge else '') + 'Simulacro'
    if k == '2027-03-12': badge = 'Libre'
    if k == '2027-05-01': badge = 'Festivo'
    if k == '2027-05-29': badge = 'Fin de fase'
    if free and not sm and k not in ('2027-04-08', '2027-04-09', '2027-04-13', '2027-04-14', '2027-04-01'): badge = (badge + ' · ' if badge else '') + 'Colchón'
    tasks = []
    for s_ in sm:
        n = re.search(r'SM (\d+)', s_).group(1)
        tasks.append(task(k, 'sm', 'rep', '08:00', 'Simulacro SM %s (de todo el MIR)' % n, s_.split('(', 1)[1].rstrip(')').replace('de todo el MIR; ', '').capitalize() + '. 4 h 30 en condiciones de examen; la corrección va mañana.'))
    for kind, txt in ev:
        if kind == 'clase':
            tasks.append(task(k, 'clase', 'rep', '10:00', txt.split(' · ')[0], 'Clase de AMIR a las 10:00 en Lima. Si no la ves en directo, se usa la degrabada (llega a los 3 días).'))
    # Anki
    if descanso:
        tasks.append(task(k, 'anki', 'ank', 'Mañana', 'Anki · al menos la mitad de las vencidas', 'Día de descanso: sin bloques.'))
    else:
        tasks.append(task(k, 'anki', 'ank', '14:00' if sm else '9:00', 'Anki · todas las vencidas',
                          'Nuevas: 70 (reparto por asignatura). Por especialidad: 9:00-11:30 Top altos y 11:45-14:00 el resto%s.' % ('; de febrero a mayo, 3.ª sesión de 20:00 a 21:00 si quedan' if d >= D(2027, 2, 1) else '')))
    for kind, txt in ev:
        if kind in ('test', 'testpost'):
            tasks.append(task(k, 'test' if kind == 'test' else 'testpost', 'rep', 'Tarde', txt.replace('Test ', 'Test ').replace(' PRE', ': PRE Estudio').replace(' POST', ': POST Estudio'), 'Según el calendario AMIR.'))
        elif kind == 'vts':
            tasks.append(task(k, 'vts', 'rep', '20:00', txt, 'Las falladas y dudosas se las pasas a Claude: van a Anki. Hoy no hay banco mixto.'))
        elif kind == 'degr':
            tasks.append(task(k, 'degr', 'rep', 'Tarde', txt.replace('📼 ', ''), 'Claude saca lo que añade la clase (datos del profesor, trucos, casos) y lo pasa a los temas ya estudiados y a sus tarjetas.', None, 'bloque de clase'))
        elif kind == 'rep':
            if txt.startswith('Colchón'):
                tasks.append(task(k, 'rep', 'rep', 'Tarde', txt, ''))
            elif txt.startswith('Día de 3 bloques') or txt.startswith('Colchón. Si hoy'):
                tasks.append(task(k, 'nota', 'rep', 'Nota', txt, '', opt=1))
            else:
                tasks.append(task(k, 'rep', 'dg' if 'DG' in txt else 'rep', 'Tarde', txt, ''))
        elif kind == 'banco':
            tasks.append(task(k, 'banco', 'bq', '20:00' if wd < 5 else 'Tarde', 'Banco AMIR mixto · 25-30 preguntas', 'En modo examen y con tiempo (≈1,5 min por pregunta), de asignaturas ya vistas, con imágenes. Marca cada una: segura, dudosa o al azar. Las falladas y dudosas se las pasas a Claude.', None, '≈ 40 min'))
    # bloques, por asignatura
    groups = {}
    for it in x['items']:
        groups.setdefault(it['s'], []).append(it)
    btime = '18:00' if sm else ('16:30' if wd < 5 else ('16:00' if wd == 5 else '15:00'))
    for s_, its in groups.items():
        parts, bn, sub = label_items(its)
        tasks.append(task(k, s_.lower(), TCODE.get(s_, 'rep'), btime, 'Libro Gordo %s + Estudio %s: %s' % (s_, s_, ' + '.join(parts)), sub, bn, bl_txt(bn)))
    for a in x['anki']:
        s_, ts = a.split(' ', 1)
        tasks.append(task(k, 'directo' + s_.lower(), 'rep', 'Al volver · lo hace Claude', '%s · Anki directo (%s)' % (NAME.get(s_, s_), ts), 'Temas con pocas o ninguna pregunta MIR: Claude prepara un mazo corto y lo importa contigo.'))
    if free and not tasks[-1]['tx'].startswith('Colchón') and not any(t['t'] == 'rep' and t['tx'].startswith('Colchón') for t in tasks):
        tasks.append(task(k, 'colchon', 'libre', 'Tarde', 'Colchón: recuperar lo atrasado (si no hay nada, descanso o adelantar lo siguiente)', '', opt=1))
    if wd == 4: tasks.append(task(k, 'control', 'rep', 'Tarde', 'Control semanal con Claude', 'Plan contra mazos reales de Anki y segundos por tarjeta. ¿Hace falta que el domingo suba a 3 bloques?'))
    if wd == 6 and not descanso: tasks.append(task(k, 'analisis', 'rep', 'Tarde', 'Análisis semanal de Anki con Claude', 'Vencidas, retención, segundos por tarjeta (Temporizador MIR) y rehacer las tarjetas marcadas con *.'))
    if x['used'] > 0:
        for c in CIERRE:
            c2 = dict(c); sfx = c2.pop('sfx'); c2['id'] = k + '-' + sfx; tasks.append(c2)
    new_days.append(dict(k=k, wd=WD[wd], d=d.day, m=MES[d.month], badge=badge, pausa=1 if descanso else 0, tasks=tasks))
    d += dt.timedelta(1)

# ---------------- 3) semanas ----------------
alld = [dd for w in W for dd in w['days'] if dd['k'] < '2027-01-08'] + new_days
weeks = []; cur = None
for dd in alld:
    dte = D.fromisoformat(dd['k'])
    if cur is None or dte.weekday() == 0:
        cur = dict(n=len(weeks) + 1, days=[]); weeks.append(cur)
    cur['days'].append(dd)
for w in weeks:
    a = D.fromisoformat(w['days'][0]['k']); b = D.fromisoformat(w['days'][-1]['k'])
    w['rng'] = '%d %s – %d %s' % (a.day, MES[a.month], b.day, MES[b.month])
# ids únicos
ids = [t['id'] for w in weeks for dd in w['days'] for t in dd['tasks']]
dup = sorted(set(i for i in ids if ids.count(i) > 1))
assert not dup, dup
json.dump(weeks, open(S + 'plan/weeks_final.json', 'w'), ensure_ascii=False)
print('semanas', len(weeks), 'días', len(alld), 'tareas', len(ids))
