# -*- coding: utf-8 -*-
"""Importador de Claude: al abrir Anki revisa la carpeta Anki2/importar y, si hay archivos nuevos de Claude,
pregunta si se importan. Antes de importar comprueba las imágenes: copia las que estén en importar/media y
avisa de cualquier imagen que falte. Notas con la etiqueta fusionada_suspender quedan suspendidas."""
import os, json
from aqt import mw, gui_hooks
from aqt.qt import QAction, QTimer
from aqt.utils import askUser, showInfo, tooltip
from aqt.operations import CollectionOp
from . import nucleo

_uf = os.path.join(os.path.dirname(__file__), 'user_files'); os.makedirs(_uf, exist_ok=True)
_pf = os.path.join(_uf, 'procesados.json')
EXT = ('.txt', '.tsv', '.csv')


def _carpeta():
    d = os.path.join(mw.pm.base, 'importar'); os.makedirs(os.path.join(d, 'media'), exist_ok=True); return d


def _leer():
    try:
        with open(_pf, encoding='utf-8') as f: return json.load(f)
    except Exception: return None


def _guardar(p):
    with open(_pf, 'w', encoding='utf-8') as f: json.dump(p, f, ensure_ascii=False, indent=1)


def _archivos():
    d = _carpeta()
    return sorted((n, os.path.getmtime(os.path.join(d, n))) for n in os.listdir(d)
                  if n.lower().endswith(EXT) and os.path.isfile(os.path.join(d, n)))


def _pendientes():
    p = _leer()
    arch = _archivos()
    if p is None:  # primera vez: lo que ya estaba en la carpeta se da por importado
        _guardar({n: m for n, m in arch}); return []
    return [(n, m) for n, m in arch if p.get(n) != m]


def revisar(manual=False):
    if not mw.col: return
    pend = _pendientes()
    if not pend:
        if manual: tooltip('No hay archivos nuevos de Claude en Anki2/importar')
        return
    d = _carpeta(); media = os.path.join(d, 'media')
    # comprobar imágenes ANTES de importar
    lineas = []; faltan_total = []
    for n, _ in pend:
        imgs = nucleo.imagenes_de(os.path.join(d, n))
        faltan = [i for i in imgs if not mw.col.media.have(i) and not os.path.exists(os.path.join(media, i))]
        faltan_total += faltan
        lineas.append('• %s (%d imagen%s%s)' % (n, len(imgs), '' if len(imgs) == 1 else 'es', ', FALTAN %d' % len(faltan) if faltan else ''))
    msg = 'Claude dejó %d archivo%s para importar:\n\n%s\n\n' % (len(pend), '' if len(pend) == 1 else 's', '\n'.join(lineas))
    if faltan_total:
        msg += '⚠️ Faltan estas imágenes (no están en Anki ni en importar/media):\n' + '\n'.join('   ' + x for x in faltan_total[:15]) + \
               '\n\nSi importas igual, esas tarjetas saldrán sin imagen hasta que Claude las suba.\n\n'
    msg += '¿Importar ahora? Las tarjetas que ya existen se actualizan y conservan su progreso.'
    if not askUser(msg, defaultno=bool(faltan_total), title='Importador de Claude'):
        return
    resumen = []

    def op(col):
        last = None
        for n, _ in pend:
            path = os.path.join(d, n)
            copiadas, faltan = nucleo.preparar_imagenes(col, path, media)
            last, r = nucleo.importar(col, path)
            resumen.append((n, r, copiadas, faltan))
        susp = nucleo.suspender_marcadas(col)
        resumen.append(('__susp__', susp, [], []))
        return last.changes if hasattr(last, 'changes') else last

    def ok(_):
        p = _leer() or {}
        for n, m in pend: p[n] = m
        _guardar(p)
        txt = []
        for n, r, cop, falt in resumen:
            if n == '__susp__':
                if r: txt.append('Suspendidas (fusionadas): %d' % r)
                continue
            t = '%s\n   nuevas %d · actualizadas %d' % (n, r['nuevas'], r['actualizadas'])
            if r['duplicadas']: t += ' · duplicadas %d' % r['duplicadas']
            if r['sin_mazo'] or r['sin_tipo'] or r['conflictos']: t += ' · ⚠️ problemas %d' % (r['sin_mazo'] + r['sin_tipo'] + r['conflictos'])
            if cop: t += '\n   imágenes copiadas: %d' % len(cop)
            if falt: t += '\n   ⚠️ imágenes que faltan: ' + ', '.join(falt[:8])
            txt.append(t)
        showInfo('Importación terminada.\n\n' + '\n\n'.join(txt) + '\n\nRecuerda sincronizar.', title='Importador de Claude')

    CollectionOp(parent=mw, op=op).success(ok).run_in_background()


act = QAction('Importar archivos de Claude', mw)
act.triggered.connect(lambda: revisar(manual=True))
mw.form.menuTools.addAction(act)
gui_hooks.profile_did_open.append(lambda: QTimer.singleShot(2500, revisar))
