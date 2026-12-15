# -*- coding: utf-8 -*-
"""Auditoría MIR (15 dic 2026): botón ✏️ al repasar para escribir qué quiero cambiar de la tarjeta.
- La nota se guarda dentro de la tarjeta (bloque oculto) + etiqueta auditoria::pendiente → se sincroniza.
- Herramientas → Auditoría MIR: ver pendientes / marcadas (★ o bandera roja) que aún no tienen nota.
- En el Explorador: clic derecho → nota de auditoría.
- Cuando Claude reescribe la tarjeta, la nota desaparece y aquí se le quitan etiqueta, ★ y bandera roja."""
import json, os, time
import aqt
from aqt import mw, gui_hooks
from aqt.qt import (QAction, QDialog, QDialogButtonBox, QGridLayout, QKeySequence, QLabel, QMenu,
                    QPlainTextEdit, QPushButton, QShortcut, QTimer, QVBoxLayout)
from aqt.utils import tooltip
from . import nota

_uf = os.path.join(os.path.dirname(__file__), "user_files")
os.makedirs(_uf, exist_ok=True)
_log = os.path.join(_uf, "historial.jsonl")   # copia de seguridad de cada nota escrita en este equipo
CHIPS = ["No la entiendo", "Muy larga", "Dividir en varias", "Dato dudoso", "Falta imagen", "Mal formato"]
B_PEND = "tag:" + nota.TAG
B_SIN = "deck:MIR (tag:marked OR flag:1) -" + B_PEND


class Dialogo(QDialog):
    def __init__(self, parent, texto, frente=""):
        super().__init__(parent)
        self.setWindowTitle("Auditoría · ¿Qué quieres cambiar de esta tarjeta?")
        self.setMinimumWidth(520)
        lay = QVBoxLayout(self)
        if frente:
            lb = QLabel(frente)
            lb.setWordWrap(True)
            lb.setStyleSheet("color: gray")
            lay.addWidget(lb)
        grid = QGridLayout()
        for i, c in enumerate(CHIPS):
            b = QPushButton(c)
            b.setAutoDefault(False)
            b.clicked.connect(lambda _=False, c=c: self._chip(c))
            grid.addWidget(b, i // 3, i % 3)
        lay.addLayout(grid)
        self.txt = QPlainTextEdit(texto)
        self.txt.setPlaceholderText("Escribe aquí… (déjalo vacío para borrar la nota)")
        self.txt.setTabChangesFocus(True)
        lay.addWidget(self.txt)
        bb = QDialogButtonBox(QDialogButtonBox.StandardButton.Save | QDialogButtonBox.StandardButton.Cancel)
        bb.button(QDialogButtonBox.StandardButton.Save).setText("Guardar (Ctrl+Enter)")
        bb.accepted.connect(self.accept)
        bb.rejected.connect(self.reject)
        lay.addWidget(bb)
        for k in ("Ctrl+Return", "Ctrl+Enter"):
            QShortcut(QKeySequence(k), self).activated.connect(self.accept)
        self.txt.setFocus()
        self.txt.moveCursor(self.txt.textCursor().MoveOperation.End)

    def _chip(self, c):
        v = self.txt.toPlainText().rstrip()
        self.txt.setPlainText((v + "\n" if v else "") + c + ": ")
        self.txt.moveCursor(self.txt.textCursor().MoveOperation.End)
        self.txt.setFocus()


def _frente(note):
    from anki.utils import strip_html
    t = " ".join(strip_html(note.fields[0]).split())
    return t[:160] + ("…" if len(t) > 160 else "")


def guardar(col, nid, texto):
    """Guarda la nota en la tarjeta (se puede deshacer con Ctrl+Z)."""
    n = col.get_note(nid)
    nota.poner(n, texto)
    r = col.update_note(n)
    try:
        with open(_log, "a", encoding="utf-8") as f:
            f.write(json.dumps({"nid": nid, "t": int(time.time()), "nota": texto}, ensure_ascii=False) + "\n")
    except Exception:
        pass
    return r


def escribir(nid, parent=None, desde_repaso=False):
    n = mw.col.get_note(nid)
    antes = nota.leer(n)[0]
    d = Dialogo(parent or mw, antes, _frente(n))
    if not d.exec():
        return
    texto = d.txt.toPlainText().strip()
    if texto == antes:
        return
    guardar(mw.col, nid, texto)
    if desde_repaso and mw.state == "review" and mw.reviewer.card:
        mw.reviewer.card.load()      # sin redibujar: la respuesta sigue a la vista
        _boton(mw.reviewer.card)
    tooltip("📝 Nota guardada para la auditoría" if texto else "Nota borrada")


def _al_repasar():
    c = getattr(mw.reviewer, "card", None)
    if mw.state == "review" and c:
        escribir(c.nid, desde_repaso=True)


_JS = r"""
(function(t){var b=document.getElementById('mir-aud');
 if(!b){b=document.createElement('button');b.id='mir-aud';b.tabIndex=-1;
  b.style.cssText='position:fixed;top:6px;right:6px;z-index:99999;font-size:15px;line-height:1;padding:5px 7px;opacity:.8;'+
   'border:0;border-radius:10px;cursor:pointer;box-shadow:0 1px 4px rgba(0,0,0,.3)';
  b.onclick=function(e){e.stopPropagation();b.blur();pycmd('mir_auditoria');};document.body.appendChild(b);}
 b.textContent=t?'📝':'✏️';b.style.background=t?'#ffd27a':'rgba(150,150,150,.28)';
 b.title=t?('Nota: '+t):'Nota para la auditoría (tecla N)';
})(%s);
"""


def _boton(card):
    try:
        mw.reviewer.web.eval(_JS % json.dumps(nota.leer(card.note())[0]))
    except Exception:
        pass


def _mensaje(handled, message, context):
    if message == "mir_auditoria":
        QTimer.singleShot(0, _al_repasar)
        return (True, None)
    return handled


def _atajos(state, shortcuts):
    if state == "review":
        tecla = (mw.addonManager.getConfig(__name__) or {}).get("tecla", "n")
        shortcuts.append((tecla, _al_repasar))


# --- Explorador y menú ------------------------------------------------------


def _abrir(busqueda):
    aqt.dialogs.open("Browser", mw, search=(busqueda,))


def _menu_explorador(browser, menu):
    nids = browser.selected_notes()
    if len(nids) == 1:
        a = menu.addAction("📝 Nota de auditoría…")
        a.triggered.connect(lambda: escribir(nids[0], browser))


def cerrar_corregidas(col):
    """Etiqueta pendiente pero ya sin nota = Claude la reescribió → quitar etiqueta, ★ y bandera roja."""
    hechas = []
    for nid in col.find_notes(B_PEND):
        n = col.get_note(nid)
        if not nota.leer(n)[0]:
            n.remove_tag(nota.TAG)
            n.remove_tag("marked")
            col.update_note(n)
            rojas = [c.id for c in n.cards() if c.user_flag() == 1]
            if rojas:
                col.set_user_flag_for_cards(0, rojas)
            hechas.append(nid)
    return hechas


def _refrescar_menu():
    if not mw.col:
        return
    try:
        k = len(cerrar_corregidas(mw.col))
        if k:
            tooltip("Auditoría: %d tarjeta(s) corregida(s), marcas quitadas" % k)
        a1.setText("Ver pendientes con nota (%d)" % len(mw.col.find_notes(B_PEND)))
        a2.setText("Marcadas ★ o rojas sin nota (%d)" % len(mw.col.find_notes(B_SIN)))
    except Exception:
        pass


_m = QMenu("Auditoría MIR", mw)
a1 = QAction("Ver pendientes con nota", mw)
a1.triggered.connect(lambda: _abrir(B_PEND))
a2 = QAction("Marcadas ★ o rojas sin nota", mw)
a2.triggered.connect(lambda: _abrir(B_SIN))
_m.addAction(a1)
_m.addAction(a2)
_m.aboutToShow.connect(_refrescar_menu)
mw.form.menuTools.addMenu(_m)

gui_hooks.reviewer_did_show_question.append(_boton)
gui_hooks.reviewer_did_show_answer.append(_boton)
gui_hooks.webview_did_receive_js_message.append(_mensaje)
gui_hooks.state_shortcuts_will_change.append(_atajos)
gui_hooks.browser_will_show_context_menu.append(_menu_explorador)
