# -*- coding: utf-8 -*-
"""Importador de Claude: al abrir Anki revisa la carpeta Anki2/importar y, si hay archivos nuevos de Claude,
pregunta si se importan. Antes de importar comprueba las imágenes: copia las que estén en importar/media y
avisa de cualquier imagen que falte. Notas con la etiqueta fusionada_suspender quedan suspendidas."""
import os, json
from aqt import mw, gui_hooks
from aqt.qt import QAction, QTimer, QMessageBox, Qt
from aqt.utils import tooltip
from aqt.operations import CollectionOp
from . import nucleo

_uf = os.path.join(os.path.dirname(__file__), 'user_files'); os.makedirs(_uf, exist_ok=True)
_pf = os.path.join(_uf, 'procesados.json')
EXT = ('.txt', '.tsv', '.csv')
_abiertos = []   # las ventanas abiertas: sin esta lista Python las borraría


def _ventana(texto, titulo, si=None, defaultno=False):
    """Ventana propia de Qt y no modal de Windows. El 29 dic Anki se cerró 2 veces al arrancar en la ventana nativa
    (0xc0000374 en askUser). Con «si»: Sí/No y llama a si() solo si se pulsa Sí. Sin «si»: solo Aceptar."""
    b = QMessageBox(mw)
    b.setOption(QMessageBox.Option.DontUseNativeDialog, True)
    b.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, False)
    b.setWindowTitle(titulo); b.setTextFormat(Qt.TextFormat.PlainText); b.setText(texto)
    B = QMessageBox.StandardButton
    if si:
        b.setStandardButtons(B.Yes | B.No); b.setDefaultButton(B.No if defaultno else B.Yes)
    else:
        b.setStandardButtons(B.Ok)

    def fin(r):
        if b in _abiertos: _abiertos.remove(b)
        b.deleteLater()
        if si and r == B.Yes.value: QTimer.singleShot(0, si)
    b.finished.connect(fin); _abiertos.append(b); b.open()
    return b


def showInfo(texto, title='Importador de Claude'):
    _ventana(texto, title)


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
    if not mw.col or _abiertos: return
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
    _ventana(msg, 'Importador de Claude', si=lambda: _importar(pend), defaultno=bool(faltan_total))


def _importar(pend):
    if not mw.col: return
    d = _carpeta(); media = os.path.join(d, 'media'); resumen = []

    def op(col):
        last = None
        for n, _ in pend:
            path = os.path.join(d, n)
            copiadas, faltan = nucleo.preparar_imagenes(col, path, media)
            last, r = nucleo.importar(col, path)
            resumen.append((n, r, copiadas, faltan))
        susp = nucleo.suspender_marcadas(col)
        resumen.append(('__susp__', susp, [], []))
        mov = nucleo.unificar_mazos(col)
        resumen.append(('__mazos__', mov, [], []))
        return last.changes if hasattr(last, 'changes') else last

    def ok(_):
        p = _leer() or {}
        for n, m in pend: p[n] = m
        _guardar(p)
        txt = []
        for n, r, cop, falt in resumen:
            if n == '__mazos__':
                if r[0]: txt.append('Tarjetas colocadas en tus mazos numerados: %d (mazos sin número borrados: %d)' % r)
                continue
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
def ordenar_mazos(manual=False):
    if not mw.col: return
    res = {}
    def op(col):
        res['r'] = nucleo.unificar_mazos(col)
        return col.add_custom_undo_entry('Ordenar mazos de Claude') if hasattr(col, 'add_custom_undo_entry') else None
    def ok(_):
        mv, br = res.get('r', (0, 0))
        if mv or br or manual:
            tooltip('Mazos ordenados: %d tarjetas movidas a tus mazos numerados · %d mazos vacíos borrados' % (mv, br), period=6000)
        mw.deckBrowser.refresh() if mw.state == 'deckBrowser' else None
    CollectionOp(parent=mw, op=lambda col: _op_wrap(col, op)).success(ok).run_in_background()


def _op_wrap(col, op):
    from anki.collection import OpChanges
    op(col)
    return OpChanges()


act2 = QAction('Ordenar mazos de Claude (mazos numerados)', mw)
act2.triggered.connect(lambda: ordenar_mazos(manual=True))
mw.form.menuTools.addAction(act2)
def hacer_repesca():
    """Herramientas → Repesca de fallos: la búsqueda la deja Claude en importar/repesca.json."""
    if not mw.col: return
    try:
        with open(os.path.join(_carpeta(), 'repesca.json'), encoding='utf-8') as f: r = json.load(f)
    except Exception:
        tooltip('No hay ninguna repesca preparada por Claude'); return
    hay = len(mw.col.find_cards(r['busca']))
    if hay < r.get('n', 1):
        showInfo('De «%s» encuentro %d de %d tarjetas.\n\nPrimero importa el archivo de Claude: Herramientas → Importar archivos de Claude.' % (r.get('nombre', 'la repesca'), hay, r['n']), title='Repesca de fallos'); return
    try:
        did, n = nucleo.repesca(mw.col, r['busca'])
    except Exception as e:
        showInfo('No pude preparar la repesca: %s' % e, title='Repesca de fallos'); return
    if not n:
        tooltip('No encuentro las tarjetas de «%s». ¿Ya importaste el archivo de Claude?' % r.get('nombre', 'la repesca'), period=6000)
        mw.reset(); return
    mw.col.decks.select(did)
    mw.moveToState('overview')
    tooltip('%s: %d tarjetas. Al terminar, cada una vuelve a su tema.' % (r.get('nombre', 'Repesca'), n), period=6000)


act3 = QAction('Repesca de fallos', mw)
act3.triggered.connect(lambda: hacer_repesca())
mw.form.menuTools.addAction(act3)
gui_hooks.profile_did_open.append(lambda: QTimer.singleShot(1500, ordenar_mazos))
gui_hooks.profile_did_open.append(lambda: QTimer.singleShot(4000, revisar))
