# -*- coding: utf-8 -*-
"""Informe MIR: genera un informe de tu Anki (por especialidad) para el análisis del domingo con Claude.
Se guarda en la carpeta de Anki: Anki2/informes/informe_ultimo.json (+ .html) y una copia con fecha."""
import os, json, datetime
from aqt import mw, gui_hooks
from aqt.qt import QAction, QUrl, QDesktopServices
from aqt.utils import tooltip, showWarning
from . import informe


def _dir():
    d = os.path.join(mw.pm.base, 'informes'); os.makedirs(d, exist_ok=True); return d


def _timer():
    p = os.path.join(mw.pm.addonFolder(), 'temporizador_mir', 'user_files', 'estadisticas.json')
    try:
        with open(p, encoding='utf-8') as f: return json.load(f)
    except Exception: return {}


def guardar(abrir=False, silencioso=False):
    if not mw.col: return
    try:
        R = informe.generar(mw.col, _timer())
        d = _dir(); hoy = datetime.date.today().isoformat()
        for name in ('informe_ultimo.json', 'informe_%s.json' % hoy):
            with open(os.path.join(d, name), 'w', encoding='utf-8') as f: json.dump(R, f, ensure_ascii=False, indent=1)
        hp = os.path.join(d, 'informe_ultimo.html')
        with open(hp, 'w', encoding='utf-8') as f: f.write(informe.a_html(R))
        if abrir: QDesktopServices.openUrl(QUrl.fromLocalFile(hp))
        elif not silencioso: tooltip('Informe MIR guardado en Anki2/informes', period=3000)
    except Exception as ex:
        if not silencioso: showWarning('Informe MIR: no se pudo generar.\n\n%r' % ex)


act = QAction('Informe MIR: generar y abrir', mw)
act.triggered.connect(lambda: guardar(abrir=True))
mw.form.menuTools.addAction(act)
# también se guarda solo, sin avisar, cada vez que cierras Anki
gui_hooks.profile_will_close.append(lambda: guardar(silencioso=True))
