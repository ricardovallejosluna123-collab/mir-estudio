# -*- coding: utf-8 -*-
"""Modo concentración: durante la sesión, X, YouTube y otras páginas se minimizan y vuelves al estudio.
Se permiten Anki, Claude y WhatsApp (con tiempo). No cierra programas ni toca tus tarjetas."""
import os, json, time, datetime
from aqt import mw, gui_hooks
from aqt.qt import *
from aqt.utils import askUser, openLink, showInfo, tooltip
from . import conteo, nucleo, ventanas

_dir = os.path.dirname(__file__)
_uf = os.path.join(_dir, "user_files")
VERSION = 6
_S = {"s": None, "barra": None, "timer": None, "ultima_ok": None, "tarjetas": 0, "errores": 0, "estado": None, "solo": True, "wa_h": None, "pos": None}


def _cfg():
    c = mw.addonManager.addonConfigDefaults(__name__) or {}
    c.update(mw.addonManager.getConfig(__name__) or {})
    return c


def _guardar_pos():
    try:
        os.makedirs(_uf, exist_ok=True)
        with open(os.path.join(_uf, "posicion.json"), "w", encoding="utf-8") as f:
            json.dump([_S["pos"].x(), _S["pos"].y()] if _S["pos"] is not None else None, f)
    except Exception:
        pass


def _leer_pos():
    """Dónde la dejaste. Si ese sitio ya no se ve (otra pantalla), vuelve a su esquina."""
    try:
        with open(os.path.join(_uf, "posicion.json"), encoding="utf-8") as f:
            x, y = json.load(f)
        p = QPoint(int(x), int(y))
        return p if QApplication.screenAt(p + QPoint(40, 20)) else None
    except Exception:
        return None


class Barra(QWidget):
    """Barra pequeña, siempre visible. No coge el foco: el mando PS5 sigue funcionando."""

    def __init__(self):
        super().__init__(None, Qt.WindowType.Tool | Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint
                         | Qt.WindowType.WindowDoesNotAcceptFocus)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.setObjectName("mc")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground)
        self.setStyleSheet("#mc{background:#14201f;border-radius:10px}QLabel{color:#e8efee;font-size:14px}"
                           "QLabel#t{font-size:22px;font-weight:700}QLabel#q{font-size:26px;font-weight:800;color:#4cc0ae}"
                           "QLabel#g{color:#9db0ad;font-size:13px}QLabel#h{font-size:14px;font-weight:700;color:#6fd590}"
                           "QProgressBar{background:#2d3a38;border:0;border-radius:2px}QProgressBar::chunk{background:#4cc0ae;border-radius:2px}QPushButton{color:#e8efee;background:#24322f;border:1px solid #3d4f4b;"
                           "border-radius:6px;padding:6px 10px;font-size:13px}QPushButton:hover{background:#31443f}")
        v = QVBoxLayout(self)
        v.setContentsMargins(12, 8, 12, 8)
        v.setSpacing(6)
        f = QHBoxLayout()
        f.setSpacing(10)
        self.t, self.q, self.qt, self.h, self.tot, self.m = (QLabel("", self) for _ in range(6))
        for w, n in ((self.t, "t"), (self.q, "q"), (self.qt, "g"), (self.h, "h"), (self.tot, "g")):
            w.setObjectName(n)
        for w in (self.t, self.q, self.qt, self.h, self.tot):
            f.addWidget(w)
        f.addStretch(1)
        v.addLayout(f)
        self.p = QProgressBar(self)
        self.p.setTextVisible(False)
        self.p.setFixedHeight(5)
        v.addWidget(self.p)
        l = QHBoxLayout()
        v.addLayout(l)
        self.m.setMinimumWidth(130)
        l.addWidget(self.m)
        l.addStretch(1)
        self.pa = self._b(l, "Pausa %d min" % _cfg()["pausa_corta_minutos"], _pausa_corta)
        self.v = self._b(l, "Ya volví", _reanudar)
        self.v.setStyleSheet("background:#4cc0ae;color:#07211d;border:0;font-weight:700")
        self.a = self._b(l, "WhatsApp", _whatsapp)
        self.w = self._b(l, "Es del trabajo", _ampliar)
        self.d = self._b(l, "Volver ya", _acabar_descanso)
        self.u = self._b(l, "Música", _menu_musica)
        self._b(l, "Salir", _salir)
        self._p = None
        self.setCursor(Qt.CursorShape.SizeAllCursor)
        self.setToolTip("Arrástrala a donde quieras. Doble clic: vuelve a su esquina.")

    def _b(self, l, txt, f):
        b = QPushButton(txt, self)
        b.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        b.setCursor(Qt.CursorShape.PointingHandCursor)
        b.clicked.connect(lambda *_: f())
        l.addWidget(b)
        return b

    def mousePressEvent(self, e):
        self._p = e.globalPosition().toPoint() - self.pos()

    def mouseMoveEvent(self, e):
        if self._p is not None:
            self.move(e.globalPosition().toPoint() - self._p)
            _S["pos"] = self.pos()

    def mouseReleaseEvent(self, e):
        if self._p is not None and _S["pos"] is not None:
            _guardar_pos()
        self._p = None

    def mouseDoubleClickEvent(self, e):
        """doble clic: vuelve a su esquina"""
        self._p = _S["pos"] = None
        _guardar_pos()
        self.colocar()

    def conteo(self, c):
        """quedan (baja) · hechas (sube, aparte) · total del día"""
        hay = c is not None
        for w in (self.q, self.qt, self.h, self.p):
            w.setVisible(hay)
        self.tot.setVisible(hay and c["total_quedan"] is not None and not c["es_total"])
        if hay:
            T = c["quedan"] + c["hechas"]
            self.q.setText(str(c["quedan"]))
            self.qt.setText("quedan de %d · %s" % (T, c["nombre"]))
            self.h.setText("%d hechas" % c["hechas"])
            self.tot.setText("Todo %s: %s" % (_cfg()["mazo_total"], c["total_quedan"]))
            self.p.setRange(0, max(1, T))
            self.p.setValue(c["hechas"])

    def pon(self, tiempo, mensaje, estado, wa, abierta=False, espera=0):
        self.pa.setVisible(estado in ("estudio", "pausa"))
        self.pa.setText(("+%d min" if estado == "pausa" else "Pausa %d min") % _cfg()["pausa_corta_minutos"])
        self.v.setVisible(estado == "pausa")
        self.a.setText("Cerrar WhatsApp" if abierta else "WhatsApp en %s" % nucleo.mmss(espera) if espera and estado == "estudio" else "WhatsApp")
        if self._p is None and _S["pos"] is None:
            QTimer.singleShot(0, self.colocar)
        self.t.setText(tiempo)
        self.m.setText(mensaje)
        self.w.setVisible(wa)
        self.d.setVisible(estado == "descanso")
        self.m.setMinimumWidth(max(130, self.m.fontMetrics().horizontalAdvance(mensaje) + 6))
        self.layout().invalidate()
        self.layout().activate()
        ancho = self.width()
        self.adjustSize()
        if self._p is None and _S["pos"] is not None and self.width() > ancho:      # si crece, que no se salga de la pantalla
            g = self.screen().availableGeometry()
            self.move(max(g.left(), min(self.x(), g.right() - self.width() - 4)), self.y())


    def colocar(self):
        """abajo a la derecha, por encima de los botones de Anki"""
        if _S["pos"] is None:
            g = mw.screen().availableGeometry()
            self.move(g.right() - self.width() - 12, g.bottom() - self.height() - 64)


def _abrir_ventanita(intentos=0):
    """WhatsApp de escritorio, pequeño y abajo. Si no está instalado, en el navegador."""
    if not _S["s"]:
        return
    h = ventanas.buscar_whatsapp()
    if h:
        c = _cfg()
        r = mw.devicePixelRatioF()
        ventanas.ventanita(h, int(mw.winId()), int(c["whatsapp_ancho"] * r), int(c["whatsapp_alto"] * r), int(125 * r))
        _S["wa_h"] = h
    elif intentos == 0 and not ventanas.hay_whatsapp():
        _S["s"].pase_hasta = time.time() + 15
        openLink("https://web.whatsapp.com")
        tooltip("No encuentro WhatsApp para Windows: lo abro en el navegador. Con la aplicación instalada saldría en pequeño, abajo.", period=7000)
    elif intentos < 20:
        if intentos == 0:
            _S["s"].pase_hasta = time.time() + 15
            ventanas.abrir_whatsapp()
        QTimer.singleShot(500, lambda: _abrir_ventanita(intentos + 1))


def _cerrar_ventanita():
    h, _S["wa_h"] = _S["wa_h"], None
    if h:
        ventanas.soltar(h)
        _traer_estudio()


def _whatsapp():
    s = _S["s"]
    if not s:
        return
    ahora = time.time()
    if _S["wa_h"]:
        s.cerrar_whatsapp(ahora)
        return _cerrar_ventanita()
    if s.estado(ahora) == "estudio" and not s.abrir_whatsapp(ahora):
        mw.activateWindow()
        if not askUser("Te quedan %s de espera para WhatsApp.\n\n¿Es del trabajo?" % nucleo.mmss(s.espera_whatsapp(ahora)), parent=mw, defaultno=True):
            return
        s.ampliar_whatsapp(time.time())
    _abrir_ventanita()


def _log(txt):
    """registro.txt: solo programa y orden (nunca el título de tus ventanas), para poder arreglar fallos"""
    try:
        os.makedirs(_uf, exist_ok=True)
        with open(os.path.join(_uf, "registro.txt"), "a", encoding="utf-8") as f:
            f.write(datetime.datetime.now().strftime("%H:%M:%S ") + txt + "\n")
    except Exception:
        pass


def _ampliar():
    s = _S["s"]
    if s:
        s.ampliar_whatsapp(time.time())
        tooltip("WhatsApp: %d minutos más" % s.cfg["whatsapp_ampliacion_minutos"])


def _acabar_descanso():
    if _S["s"]:
        _S["s"].acabar_descanso(time.time())


def _pausa_corta():
    """Detiene el reloj y guarda la tarjeta. En la pausa todo queda libre."""
    s = _S["s"]
    if not s:
        return
    nueva = s.estado(time.time()) == "estudio"
    if not s.pausa_corta(time.time()):
        return
    _S["avisos_pausa"] = 0
    if nueva:
        _S["repasando"] = mw.state == "review"
        if _S["repasando"]:
            mw.moveToState("overview")
    _tick()


def _reanudar():
    s = _S["s"]
    if not s:
        return
    s.reanudar(time.time())
    _traer_estudio()
    if _S.pop("repasando", False) and mw.state == "overview":
        mw.moveToState("review")
    _tick()


def _contar():
    """Se recalcula al responder, al deshacer y cada 20 s (por si sincronizas el iPhone)"""
    ahora = time.time()
    if not _S.get("sucio", True) and ahora - _S.get("contado", 0) < 20:
        return
    _S["sucio"], _S["contado"] = False, ahora
    try:
        _S["conteo"] = conteo.resumen(mw.col, _cfg()["mazo_total"])
        n = conteo.respuestas(mw.col, _S["s"].inicio)
        if n < _S["tarjetas"]:      # retrocedió (R2 o Ctrl+Z): se descuenta también del aviso de pausa
            _S["seguidas"] = max(0, _S.get("seguidas", 0) - (_S["tarjetas"] - n))
        _S["tarjetas"] = n
    except Exception as ex:
        _S["conteo"] = None
        _log("conteo: %r" % (ex,))
    if _S["barra"]:
        _S["barra"].conteo(_S["conteo"])


def _ensuciar(*_):
    _S["sucio"] = True
    if _S["s"] and not _S.get("en_cola"):      # al momento, sin esperar al siguiente segundo
        _S["en_cola"] = True
        QTimer.singleShot(0, _al_momento)


def _al_momento():
    _S["en_cola"] = False
    if _S["s"] and _S["barra"]:
        _tick()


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


def _traer_estudio():
    h = None if _S["solo"] else _S["ultima_ok"]
    if h and ventanas.existe(h):
        _log("volver a %s: %s" % (h, "bien" if ventanas.traer(h) else "NO quedó delante"))
        return
    if _S["solo"]:
        mw.showMaximized()
    elif mw.isMinimized():
        mw.showNormal()
    ok = ventanas.traer(int(mw.winId()))
    mw.raise_()
    mw.activateWindow()
    _log("volver a Anki: %s, minimizado=%s" % ("bien" if ok else "NO quedó delante", mw.isMinimized()))


def _volver(h_mal, escritorio):
    if not escritorio:
        ventanas.minimizar(h_mal)
    _traer_estudio()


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
        escritorio = nucleo.es_escritorio(exe, titulo) or h is None
        if h is None:
            clase = nucleo.DISTRACCION if mw.isMinimized() else nucleo.OK
        else:
            clase = nucleo.OK if es_anki else nucleo.clasificar(exe, titulo, s.cfg, _S["solo"])
        if _S["solo"] and mw.isMinimized() and clase == nucleo.OK and exe.lower() not in nucleo.SISTEMA:
            clase, escritorio = nucleo.DISTRACCION, True      # Anki minimizado: siempre se vuelve
        if clase == nucleo.OK and h and exe.lower() not in nucleo.SISTEMA and exe.lower() != "explorer.exe":
            _S["ultima_ok"] = h
        orden, seg = s.paso(ahora, clase)
        linea = "%s · %s · %s%s" % (exe or "nada", clase, orden, " · Anki minimizado" if mw.isMinimized() else "")
        if linea != _S.get("linea"):
            _S["linea"] = linea
            _log(linea)
        if orden == "whatsapp" and not _S["wa_h"] and "whatsapp" in exe.lower() and titulo.strip().lower() == "whatsapp":
            _abrir_ventanita(1)      # entró desde una notificación: también en pequeño (las llamadas no se tocan)
        if _S["wa_h"] and s.wa_hasta is None and e == "estudio":      # se acabó el tiempo de WhatsApp
            _cerrar_ventanita()
            orden = "nada"
        _contar()
        msg = "Descanso: todo libre" if e == "descanso" else "En esta sesión: %d" % _S["tarjetas"]
        if e == "pausa":
            de_mas = s.pasada(ahora)
            msg = "Pausa: reloj parado" if not de_mas else "Se acabó la pausa hace %s" % nucleo.mmss(de_mas)
            if de_mas and _S.get("avisos_pausa", 0) < 3 and de_mas >= 60 * _S.get("avisos_pausa", 0):
                _S["avisos_pausa"] = _S.get("avisos_pausa", 0) + 1
                QApplication.beep()
        if orden == "aviso":
            msg = "Vuelve al estudio: %d" % (int(seg) + 1)
        elif orden == "whatsapp":
            msg = "WhatsApp: quedan %s" % nucleo.mmss(seg)
        elif orden == "volver":
            _volver(h, escritorio)
        if _S["wa_h"] and s.wa_hasta:
            msg = "WhatsApp: quedan %s" % nucleo.mmss(s.wa_hasta - ahora)
        _S["barra"].pon(nucleo.mmss(s.queda(ahora)), msg, e, e == "estudio" and (clase == nucleo.WHATSAPP or bool(_S["wa_h"])),
                        bool(_S["wa_h"]), s.espera_whatsapp(ahora))
        _S["errores"] = 0
    except Exception as ex:
        _S["errores"] += 1
        _log("ERROR %r" % (ex,))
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
    s.reanudar(time.time())
    _S["sucio"] = True
    _contar()
    _S["s"] = None
    if _S["timer"]:
        _S["timer"].stop()
    if _S["wa_h"]:                       # deja WhatsApp como estaba
        ventanas.soltar(_S["wa_h"])
        _S["wa_h"] = None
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
    showInfo("%s\n\nTiempo en Anki o Claude: %d min\nTarjetas: %d\nVeces que te distrajiste: %d\nWhatsApp: %d visitas, %d min\nPausas: %d, %d min%s" % (
        "Sesión completa." if completa else "Sesión terminada antes de tiempo.", r["seg_estudio"] // 60, _S["tarjetas"], r["fugas"],
        r["visitas_whatsapp"], round(r["seg_whatsapp"] / 60), r["pausas"], round(r["seg_pausa"] / 60),
        "\n\nHoy, %s: %d hechas, quedan %d" % (_S["conteo"]["nombre"], _S["conteo"]["hechas"], _S["conteo"]["quedan"]) if _S.get("conteo") else ""), title="Modo concentración")


def empezar(minutos, descanso, musica=None, solo=True):
    c = _cfg()
    try:
        os.remove(os.path.join(_uf, "registro.txt"))
    except OSError:
        pass
    _log("versión %d · %d min · %s" % (VERSION, minutos, "solo Anki" if solo else "Anki y Claude"))
    _S.update(s=nucleo.Sesion(c, time.time(), minutos, descanso), tarjetas=0, errores=0, estado=None, ultima_ok=None, solo=solo, wa_h=None, sucio=True, conteo=None, repasando=False)
    _S["pos"] = _leer_pos()
    b = _S["barra"] = Barra()
    b.pon("", "", "estudio", False)
    if solo:
        mw.showMaximized()
    if _S["pos"] is not None:
        b.move(_S["pos"])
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
    d.setWindowTitle("Modo concentración · versión %d" % VERSION)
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
    q = QComboBox()
    q.addItem("Tarjetas: solo Anki", True)
    q.addItem("Bloques: Anki y Claude", False)
    l.addRow("Voy a hacer", q)
    l.addRow("Duración", t)
    l.addRow("", de)
    l.addRow("Música", mu)
    x = QLabel("Si minimizas o te vas a otra ventana, en unos segundos vuelves.\nWhatsApp: %d min por visita, en pequeño y abajo. Siempre puedes salir." % c["whatsapp_minutos"])
    l.addRow(x)
    b = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
    b.button(QDialogButtonBox.StandardButton.Ok).setText("Empezar")
    b.button(QDialogButtonBox.StandardButton.Cancel).setText("Cancelar")
    b.accepted.connect(d.accept)
    b.rejected.connect(d.reject)
    l.addRow(b)
    if d.exec():
        empezar(t.currentData(), de.isChecked(), mu.currentData(), q.currentData())


def _aviso_pausa(n):
    """Sus datos (21 dic): tras ~300 tarjetas seguidas recuerda unos 5 puntos menos; tras una pausa vuelve al 79 %."""
    c = _cfg()
    d = QMessageBox(mw)
    d.setWindowTitle("Hora de una pausa")
    d.setText("Llevas %d tarjetas seguidas.\n\nCon tus datos: a partir de unas 300 recuerdas unos 5 puntos menos, "
              "y tras una pausa vuelves a rendir como al principio.\n\n¿Paras %d minutos?" % (n, c["pausa_minutos"]))
    si = d.addButton("Pausa de %d minutos" % c["pausa_minutos"], QMessageBox.ButtonRole.AcceptRole)
    d.addButton("Sigo un poco más", QMessageBox.ButtonRole.RejectRole)
    d.exec()
    if d.clickedButton() == si:
        _S["seguidas"] = 0
        s = _S["s"]
        if s:
            s.pausa(time.time(), c["pausa_minutos"] * 60)
        else:
            tooltip("Pausa: vuelve en %d minutos" % c["pausa_minutos"], period=6000)
        mw.moveToState("deckBrowser")
    else:
        _S["siguiente_aviso"] = n + c["pausa_repetir"]


def _cuenta(*_):
    ahora = time.time()
    if ahora - _S.get("ultima_tarjeta", 0) > 20 * 60:   # 20 minutos sin tarjetas = ya descansó
        _S["seguidas"], _S["siguiente_aviso"] = 0, None
    _S["ultima_tarjeta"] = ahora
    _S["seguidas"] = _S.get("seguidas", 0) + 1
    if _S["s"]:
        _S["tarjetas"] += 1
    c = _cfg()
    meta = _S.get("siguiente_aviso") or c["pausa_cada_tarjetas"]
    if c["pausa_cada_tarjetas"] and _S["seguidas"] >= meta:
        _S["siguiente_aviso"] = _S["seguidas"] + c["pausa_repetir"]
        QTimer.singleShot(300, lambda n=_S["seguidas"]: _aviso_pausa(n))


def _cierre(*_):
    if _S["s"]:
        _S["timer"].stop()
        if _S["wa_h"]:
            ventanas.soltar(_S["wa_h"])
            _S["wa_h"] = None
        if _S["barra"]:
            _S["barra"].close()
        try:
            _guardar(_S["s"], False)
        except Exception:
            pass
        _S["s"] = None


gui_hooks.reviewer_did_answer_card.append(_cuenta)
gui_hooks.reviewer_did_answer_card.append(_ensuciar)
gui_hooks.operation_did_execute.append(_ensuciar)
gui_hooks.state_did_change.append(_ensuciar)
gui_hooks.state_did_undo.append(_ensuciar)
gui_hooks.profile_will_close.append(_cierre)
_a = QAction("Modo concentración…", mw)
_a.setShortcut(QKeySequence("Ctrl+Shift+C"))
_a.triggered.connect(lambda *_: _dialogo())
mw.form.menuTools.addAction(_a)
