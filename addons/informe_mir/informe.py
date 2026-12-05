# -*- coding: utf-8 -*-
"""Núcleo del Informe MIR: solo usa la colección (se puede probar sin la interfaz)."""
import re, json, time, datetime, collections, html as H

ROOT = 'MIR'


def _txt(s, n=160):
    s = re.sub(r'<br\s*/?>|<div>|</div>|<li>', ' ', s or '')
    s = re.sub(r'<[^>]+>', '', s)
    s = H.unescape(s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s if len(s) <= n else s[:n - 1] + '…'


def generar(col, timer_stats=None):
    hoy = col.sched.today
    cutoff = col.sched.day_cutoff  # segundos, fin del día de Anki
    dids = {}
    for d in col.decks.all_names_and_ids():
        parts = d.name.split('::')
        if parts[0] != ROOT:
            continue
        esp = parts[1] if len(parts) > 1 else ROOT
        dids[d.id] = (esp, d.name)
    if not dids:
        return dict(error='No encuentro el mazo MIR')
    ids = ','.join(str(i) for i in dids)
    esp_of = lambda did: dids.get(did, ('?', '?'))[0]

    # --- estado de las tarjetas por especialidad
    E = collections.OrderedDict()
    def e(name):
        if name not in E:
            E[name] = dict(total=0, nuevas=0, aprendiendo=0, repaso=0, suspendidas=0, vencen_hoy=0,
                           repasos_7d=0, minutos_7d=0.0, s_por_tarjeta_7d=None,
                           retencion_jovenes_7d=None, retencion_maduras_7d=None, fallos_7d=0)
        return E[name]
    for did, queue, typ, due, n in col.db.all(
            'select did, queue, type, due, count() from cards where did in (%s) group by did, queue, type, due' % ids):
        x = e(esp_of(did)); x['total'] += n
        if queue == -1: x['suspendidas'] += n
        elif typ == 0: x['nuevas'] += n
        elif queue in (1, 3): x['aprendiendo'] += n
        else: x['repaso'] += n
        if queue == 2 and due <= hoy: x['vencen_hoy'] += n
        if queue == 3 and due <= hoy: x['vencen_hoy'] += n
    # --- revlog últimos 7 y 30 días
    t7 = (cutoff - 7 * 86400) * 1000
    t30 = (cutoff - 30 * 86400) * 1000
    t14 = (cutoff - 14 * 86400) * 1000
    ret = collections.defaultdict(lambda: [0, 0, 0, 0])  # jóvenes ok/total, maduras ok/total
    tiempos = collections.defaultdict(list)
    for cid, ease, typ, last, tms, rid, did in col.db.all(
            'select r.cid, r.ease, r.type, r.lastIvl, r.time, r.id, c.did from revlog r join cards c on c.id=r.cid '
            'where r.id > ? and c.did in (%s) and r.type in (0,1,2)' % ids, t7):
        es = esp_of(did); x = e(es)
        x['repasos_7d'] += 1; x['minutos_7d'] += tms / 60000.0; tiempos[es].append(tms / 1000.0)
        if ease == 1: x['fallos_7d'] += 1
        if typ == 1:
            r = ret[es]
            if last < 21: r[1] += 1; r[0] += ease > 1
            else: r[3] += 1; r[2] += ease > 1
    for es, x in E.items():
        if tiempos[es]: x['s_por_tarjeta_7d'] = round(sum(tiempos[es]) / len(tiempos[es]), 1)
        r = ret[es]
        if r[1]: x['retencion_jovenes_7d'] = round(100.0 * r[0] / r[1], 1)
        if r[3]: x['retencion_maduras_7d'] = round(100.0 * r[2] / r[3], 1)
        x['minutos_7d'] = round(x['minutos_7d'])
    # --- por día (14 días)
    dias = collections.OrderedDict()
    for rid, tms in col.db.all('select r.id, r.time from revlog r join cards c on c.id=r.cid '
                               'where r.id > ? and c.did in (%s) and r.type in (0,1,2)' % ids, t14):
        dn = 13 - int((cutoff * 1000 - rid) // 86400000)
        d = (datetime.date.today() - datetime.timedelta(days=13 - dn)).isoformat()
        x = dias.setdefault(d, dict(repasos=0, minutos=0.0)); x['repasos'] += 1; x['minutos'] += tms / 60000.0
    dias = collections.OrderedDict(sorted((k, dict(repasos=v['repasos'], minutos=round(v['minutos']))) for k, v in dias.items()))
    # --- más falladas (30 días)
    fallos = col.db.all('select r.cid, count() n from revlog r join cards c on c.id=r.cid where r.id > ? and r.ease=1 '
                        'and c.did in (%s) group by r.cid order by n desc limit 40' % ids, t30)
    mas = []
    for cid, n in fallos:
        c = col.get_card(cid); note = c.note()
        mas.append(dict(cid=cid, nid=note.id, fallos_30d=n, lapsos=c.lapses, mazo=dids[c.did][1].split('::', 1)[-1],
                        pregunta=_txt(note.fields[0]), suspendida=c.queue == -1))
    def notas(q, lim=200):
        out = []
        for nid in col.find_notes(q)[:lim]:
            n = col.get_note(nid); c = n.cards()[0]
            out.append(dict(nid=nid, mazo=dids.get(c.did, ('', '?'))[1].split('::', 1)[-1], pregunta=_txt(n.fields[0])))
        return out
    marcadas = notas('"deck:%s" tag:marked' % ROOT)
    banderas = notas('"deck:%s" -flag:0' % ROOT)
    sanguijuelas = notas('"deck:%s" tag:leech -is:suspended' % ROOT)
    # --- FSRS / opciones
    conf = {}
    for did, (es, name) in dids.items():
        if name.count('::') == 1:
            c = col.decks.config_dict_for_deck_id(did)
            conf[es] = dict(preset=c.get('name'), retencion_deseada=c.get('desiredRetention'),
                            nuevas_dia=c.get('new', {}).get('perDay'), repasos_dia=c.get('rev', {}).get('perDay'))
    tot = dict(vencen_hoy=sum(x['vencen_hoy'] for x in E.values()), nuevas=sum(x['nuevas'] for x in E.values()),
               repasos_7d=sum(x['repasos_7d'] for x in E.values()), minutos_7d=sum(x['minutos_7d'] for x in E.values()))
    allt = [t for v in tiempos.values() for t in v]
    tot['s_por_tarjeta_7d'] = round(sum(allt) / len(allt), 1) if allt else None
    return dict(generado=datetime.datetime.now().isoformat(timespec='minutes'), dia_anki=hoy, totales=tot,
                especialidades=E, por_dia=dias, mas_falladas_30d=mas, marcadas=marcadas, con_bandera=banderas,
                sanguijuelas=sanguijuelas, opciones=conf, temporizador=timer_stats or {},
                nota='El tiempo por tarjeta del revlog lo recorta Anki al «máximo de segundos por respuesta» (60 s por defecto); el del Temporizador MIR es el real.')


def a_html(R):
    def tabla(cab, filas):
        return ('<table><tr>' + ''.join('<th>%s</th>' % c for c in cab) + '</tr>' +
                ''.join('<tr>' + ''.join('<td>%s</td>' % H.escape('' if v is None else str(v)) for v in f) + '</tr>' for f in filas) + '</table>')
    E = R['especialidades']; T = R['totales']
    s = ['<!doctype html><html lang=es><head><meta charset=utf-8><title>Informe MIR</title><style>body{font-family:system-ui,sans-serif;margin:20px;color:#1d1d1b;background:#fff}'
         'table{border-collapse:collapse;margin:6px 0 18px;font-size:13px}td,th{border:1px solid #ccc;padding:4px 8px;text-align:left}th{background:#f1f0eb}h2{margin:18px 0 4px}</style></head><body>']
    s.append('<h1>Informe MIR · %s</h1>' % R['generado'].replace('T', ' '))
    s.append('<p>Vencen hoy: <b>%s</b> · Nuevas sin ver: <b>%s</b> · Repasos 7 días: <b>%s</b> (%s min) · Segundos por tarjeta (revlog): <b>%s</b></p>' %
             (T['vencen_hoy'], T['nuevas'], T['repasos_7d'], T['minutos_7d'], T['s_por_tarjeta_7d']))
    s.append('<h2>Por especialidad</h2>' + tabla(['Especialidad', 'Total', 'Nuevas', 'Vencen hoy', 'Suspendidas', 'Repasos 7 d', 'Min 7 d', 's/tarjeta', 'Ret. jóvenes', 'Ret. maduras', 'Fallos 7 d'],
             [[k, v['total'], v['nuevas'], v['vencen_hoy'], v['suspendidas'], v['repasos_7d'], v['minutos_7d'], v['s_por_tarjeta_7d'], v['retencion_jovenes_7d'], v['retencion_maduras_7d'], v['fallos_7d']] for k, v in E.items()]))
    s.append('<h2>Últimos 14 días</h2>' + tabla(['Día', 'Repasos', 'Minutos'], [[k, v['repasos'], v['minutos']] for k, v in R['por_dia'].items()]))
    tm = R.get('temporizador') or {}
    if tm:
        s.append('<h2>Temporizador MIR (tiempo real)</h2>' + tabla(['Día', 'Tarjetas', 'Media s', 'Media repasos s', '% > límite', 'Nuevas'],
                 [[k, d.get('n', 0), round(d['t'] / d['n'], 1) if d.get('n') else '', round((d['t'] - d.get('t_nuevas', 0)) / (d['n'] - d.get('nuevas', 0)), 1) if d.get('n', 0) - d.get('nuevas', 0) else '',
                   round(100 * d.get('over', 0) / d['n']) if d.get('n') else '', d.get('nuevas', 0)] for k, d in sorted(tm.items())[-14:]]))
    s.append('<h2>Más falladas (30 días)</h2>' + tabla(['Fallos', 'Lapsos', 'Mazo', 'Pregunta'], [[x['fallos_30d'], x['lapsos'], x['mazo'], x['pregunta']] for x in R['mas_falladas_30d']]))
    s.append('<h2>Marcadas con * (%d)</h2>' % len(R['marcadas']) + tabla(['Mazo', 'Pregunta'], [[x['mazo'], x['pregunta']] for x in R['marcadas']]))
    s.append('<h2>Con bandera (%d)</h2>' % len(R['con_bandera']) + tabla(['Mazo', 'Pregunta'], [[x['mazo'], x['pregunta']] for x in R['con_bandera']]))
    s.append('<h2>Sanguijuelas activas (%d)</h2>' % len(R['sanguijuelas']) + tabla(['Mazo', 'Pregunta'], [[x['mazo'], x['pregunta']] for x in R['sanguijuelas']]))
    s.append('<p style="color:#666;font-size:12px">%s</p></body></html>' % H.escape(R['nota']))
    return ''.join(s)
