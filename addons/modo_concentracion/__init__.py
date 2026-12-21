# -*- coding: utf-8 -*-
"""Modo concentración: durante la sesión, X, YouTube y otras páginas se minimizan y vuelves al estudio.
Se permiten Anki, Claude y WhatsApp (con tiempo). No cierra programas ni toca tus tarjetas."""
import os, json, time, datetime
from aqt import mw, gui_hooks
from aqt.qt import *
from aqt.utils import openLink, showInfo, tooltip
from . import nucleo, ventanas

_dir = os.path.dirname(__file__)
_uf = os.path.join(_dir, "user_files")
_S = {"s": None, "barra": None, "timer": None, "ultima_ok": None, "tarjetas": 0, "errores": 0, "estado": None, "avisado": False}


def _cfg():
    c = mw.addonManager.addonConfigDefaults(__name__) or {}
    c.update(mw.addonManager.getConfig(__name__) or {})
    return c


class Barra(QWidget):
    """Barra pequeña, siempre visible. No coge el foco: el mando PS5 sigue funcionando."""

    def __init__(self):
        super().__init__(None, Qt.WindowType.Tool | Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint
                         | Qt.WindowType.WindowDoesNotAcceptFocus)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.setObjectName("mc")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground)
        self.setStyleSheet("#mc{background:#14201f;border-radius:10px}QLabel{color:#e8efee;font-size:14px}"
                           "QLabel#t{font-size:22px;font-weight:700}QPushButton{color:#e8efee;background:#24322f;border:1px solid #3d4f4b;"
                           "border-radius:6px;padding:6px 10px;font-size:13px}QPushButton:hover{background:#31443f}")
        l = QHBoxLayout(self)
        l.setContentsMargins(12, 8, 12, 8)
        self.t, self.m = QLabel("", self), QLabel("", self)
        self.t.setObjectName("t")
        self.m.setMinimumWidth(170)
        l.addWidget(self.t)
        l.addWidget(self.m)
        self.w = self._b(l, "Es del trabajo", _ampliar)
        self.d = self._b(l, "Volver ya", _acabar_descanso)
        self.u = self._b(l, "Música", _menu_musica)
        self._b(l, "Salir", _salir)
        self._p = None

    def _b(self, l, txt, f):
        b = QPushButton(txt, self)
        b.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        b.clicked.connect(lambda *_: f())
        l.addWidget(b)
        return b

    def mousePressEvent(self, e):
        self._p = e.globalPosition().toPoint() - self.pos()

    def mouseMoveEvent(self, e):
        if self._p is not None:
            self.move(e.globalPosition().toPoint() - self._p)

    def mouseReleaseEvent(self, e):
        self._p = None

    def pon(self, tiempo, mensaje, estado, wa):
        self.t.setText(tiempo)
        self.m.setText(mensaje)
        self.w.setVisible(wa)
        self.d.setVisible(estado == "descanso")
        self.adjustSize()


def _ampliar():
    s = _S["s"]
    if s:
        s.ampliar_whatsapp(time.time())
        tooltip("WhatsApp: %d minutos más" % s.cfg["whatsapp_ampliacion_minutos"])


def _acabar_descanso():
    if _S["s"]:
        _S["s"].acabar_descanso(time.time())


def _abrir_musica(url):
    if _S["s"]:
        _S["s"].pase_musica(time.time())
    openLink(url)


def _menu_musica():
    m = QMenu(_S["barra"])
    for nombre, url in _cfg()["musica"]:
        m.addAction(nombre).triggered.connect(lambda *_, u=url: _abrir_musica(u))
    _S["menu"] = m
    m.popup(QCursor.pos())


def _salir():
    """Siempre se puede salir: solo pide escribirlo, para que no sea un clic automático."""
    mw.activateWindow()
    txt, ok = QInputDialog.getText(mw, "Salir del modo concentración", "¿De verdad quieres parar ahora?\nEscribe SALIR para confirmar:")
    if ok and txt.strip().lower() == "salir":
        _terminar(False)


def _volver(h_mal):
    ventanas.minimizar(h_mal)
    h = _S["ultima_ok"]
    if not (h and ventanas.traer(h)):
        if mw.isMinimized():
            mw.showNormal()
        mw.raise_()
        mw.activateWindow()


def _tick():
    s = _S["s"]
    if not s:
        return
    try:
        ahora = time.time()
        e = s.estado(ahora)
        if e == "fin":
            return _terminar(True)
        if e != _S["estado"]:
            if _S["estado"] is not None:
                QApplication.beep()
            _S["estado"] = e
        h, exe, titulo, es_anki = ventanas.delante()
        clase = nucleo.OK if es_anki or h is None else nucleo.clasificar(exe, titulo, s.cfg)
        if clase == nucleo.OK and h and exe.lower() not in ("explorer.exe", "searchhost.exe", "startmenuexperiencehost.exe", "shellexperiencehost.exe"):
            _S["ultima_ok"] = h
        orden, seg = s.paso(ahora, clase)
        msg = "Descanso: todo libre" if e == "descanso" else "%d tarjetas" % _S["tarjetas"]
        if orden == "aviso":
            msg = "Vuelve al estudio: %d" % (int(seg) + 1)
        elif orden == "whatsapp":
            msg = "WhatsApp: quedan %s" % nucleo.mmss(seg)
        elif orden == "volver":
            _volver(h)
        _S["barra"].pon(nucleo.mmss(s.queda(ahora)), msg, e, clase == nucleo.WHATSAPP and e == "estudio")
        _S["errores"] = 0
    except Exception as ex:
        _S["errores"] += 1
        if _S["errores"] >= 5:      # ante cualquier problema, se apaga solo y te deja libre
            _terminar(False)
            showInfo("El modo concentración se ha apagado por un error. Mándale esto a Claude:\n%r" % (ex,))


def _guardar(s, completa):
    os.makedirs(_uf, exist_ok=True)
    p = os.path.join(_uf, "sesiones.json")
    try:
        with open(p, encoding="utf-8") as f:
            L = json.load(f)
    except Exception:
        L = []
    L.append(dict({x: (int(v) if isinstance(v, float) else v) for x, v in s.r.items()}, inicio=datetime.datetime.fromtimestamp(s.inicio).strftime("%Y-%m-%d %H:%M"),
                  minutos=s.total // 60, completa=completa, tarjetas=_S["tarjetas"]))
    with open(p, "w", encoding="utf-8") as f:
        json.dump(L, f, ensure_ascii=False, indent=1)


def _terminar(completa):
    s = _S["s"]
    if not s:
        return
    _S["s"] = None
    if _S["timer"]:
        _S["timer"].stop()
    if _S["barra"]:
        _S["barra"].hide()
        _S["barra"].deleteLater()
        _S["barra"] = None
    try:
        _guardar(s, completa)
    except Exception:
        pass
    r = s.r
    QApplication.beep()
    showInfo("%s\n\nTiempo en Anki o Claude: %d min\nTarjetas: %d\nVeces que te distrajiste: %d\nWhatsApp: %d visitas, %d min" % (
        "Sesión completa." if completa else "Sesión terminada antes de tiempo.", r["seg_estudio"] // 60, _S["tarjetas"], r["fugas"],
        r["visitas_whatsapp"], round(r["seg_whatsapp"] / 60)), title="Modo concentración")


def empezar(minutos, descanso, musica=None):
    c = _cfg()
    _S.update(s=nucleo.Sesion(c, time.time(), minutos, descanso), tarjetas=0, errores=0, estado=None, ultima_ok=None)
    b = _S["barra"] = Barra()
    b.pon("", "", "estudio", False)
    g = mw.screen().availableGeometry()
    b.move(g.center().x() - b.width() // 2, g.top() + 4)
    b.show()
    if _S["timer"] is None:
        _S["timer"] = QTimer(mw)
        _S["timer"].timeout.connect(_tick)
    _S["timer"].start(1000)
    if musica:
        _abrir_musica(musica)
    _tick()


def _dialogo():
    if _S["s"]:
        return tooltip("Ya hay una sesión en marcha")
    if not ventanas.ES_WINDOWS:
        return showInfo("Este complemento solo funciona en Windows.")
    c = _cfg()
    d = QDialog(mw)
    d.setWindowTitle("Modo concentración")
    l = QFormLayout(d)
    t = QComboBox()
    for n, m in (("Prueba de 5 minutos", 5), ("25 minutos", 25), ("1 hora", 60), ("1 hora y media", 90), ("2 horas", 120)):
        t.addItem(n, m)
    i = t.findData(c["minutos"])
    t.setCurrentIndex(i if i >= 0 else 4)
    de = QCheckBox("Descanso de %d minutos a la mitad" % c["descanso_minutos"])
    de.setChecked(True)
    mu = QComboBox()
    mu.addItem("Sin música o ya la tengo puesta", "")
    for n, url in c["musica"]:
        mu.addItem(n, url)
    l.addRow("Duración", t)
    l.addRow("", de)
    l.addRow("Música", mu)
    x = QLabel("Permitido: Anki, Claude, AMIR y WhatsApp (%d min por visita).\nSe minimiza el resto del navegador. Siempre puedes salir." % c["whatsapp_minutos"])
    l.addRow(x)
    b = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
    b.button(QDialogButtonBox.StandardButton.Ok).setText("Empezar")
    b.button(QDialogButtonBox.StandardButton.Cancel).setText("Cancelar")
    b.accepted.connect(d.accept)
    b.rejected.connect(d.reject)
    l.addRow(b)
    if d.exec():
        empezar(t.currentData(), de.isChecked(), mu.currentData())


def _cuenta(*_):
    if _S["s"]:
        _S["tarjetas"] += 1


def _cierre(*_):
    if _S["s"]:
        _S["timer"].stop()
        if _S["barra"]:
            _S["barra"].close()
        try:
            _guardar(_S["s"], False)
        except Exception:
            pass
        _S["s"] = None


gui_hooks.reviewer_did_answer_card.append(_cuenta)
gui_hooks.profile_will_close.append(_cierre)
_a = QAction("Modo concentración…", mw)
_a.setShortcut(QKeySequence("Ctrl+Shift+C"))
_a.triggered.connect(lambda *_: _dialogo())
mw.form.menuTools.addAction(_a)
