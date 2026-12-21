# -*- coding: utf-8 -*-
"""Mando PS5 (DualSense por Bluetooth o cable) para repasar en Anki en Windows.

X = mostrar respuesta / Bien · O = Otra vez · Cuadrado = Difícil · Triángulo = Fácil
R2 (u Options) = deshacer (Ctrl+Z) · L1 = marcar (*) · R1 = bandera roja
Palanca izquierda (L3) = desplazar la tarjeta en las 4 direcciones
Touchpad = mover el ratón · hundir el touchpad = clic izquierdo (mantenido = arrastrar)

Lee el mando con la API de joystick de Windows (winmm.joyGetPosEx) mediante ctypes:
no necesita instalar nada más (ni Steam, ni DS4Windows, ni pygame).
"""
import sys, time, ctypes
from aqt import mw, gui_hooks
from aqt.qt import QTimer, QAction, QApplication, QDialog, QVBoxLayout, QLabel, QPushButton
from aqt.utils import tooltip, showInfo
from . import hid_sony, movimiento

ES_WINDOWS = sys.platform.startswith("win")

JOY_RETURNALL = 0xFF
JOYERR_NOERROR = 0


class JOYINFOEX(ctypes.Structure):
    _fields_ = [(n, ctypes.c_uint32) for n in (
        "dwSize", "dwFlags", "dwXpos", "dwYpos", "dwZpos", "dwRpos", "dwUpos", "dwVpos",
        "dwButtons", "dwButtonNumber", "dwPOV", "dwReserved1", "dwReserved2")]


_winmm = None
if ES_WINDOWS:
    try:
        _winmm = ctypes.WinDLL("winmm")
        _winmm.joyGetPosEx.argtypes = [ctypes.c_uint, ctypes.POINTER(JOYINFOEX)]
        _winmm.joyGetPosEx.restype = ctypes.c_uint
        try:
            _winmm.joyConfigChanged.argtypes = [ctypes.c_uint32]
        except Exception:
            pass
    except Exception:
        _winmm = None

_st = {"joy": None, "prev": 0, "ultimo_scan": 0.0, "avisado": False, "timer": None, "probe": None}


def _cfg():
    c = mw.addonManager.getConfig(__name__) or {}
    c.setdefault("activado", True)
    c.setdefault("solo_con_anki_en_primer_plano", True)
    c.setdefault("milisegundos_entre_lecturas", 25)
    c.setdefault("botones", {})
    c.setdefault("acciones", {})
    return c


def _leer(joy_id):
    info = JOYINFOEX()
    info.dwSize = ctypes.sizeof(JOYINFOEX)
    info.dwFlags = JOY_RETURNALL
    if _winmm.joyGetPosEx(joy_id, ctypes.byref(info)) == JOYERR_NOERROR:
        return info.dwButtons
    return None


def _buscar_mando():
    try:
        _winmm.joyConfigChanged(0)   # que Windows vuelva a mirar los mandos conectados
    except Exception:
        pass
    for i in range(16):
        if _leer(i) is not None:
            return i
    return None


def _botones_actuales():
    """Devuelve el estado (bits) de los botones o None si no hay mando."""
    hb = hid_sony.ESTADO["bits"]
    if hb is not None:                   # 1.º: lectura directa del mando de Sony
        if _st.get("fuente") != "hid":
            _st["fuente"] = "hid"
            _st["prev"] = hb
            tooltip("🎮 Mando conectado: %s" % (hid_sony.ESTADO["nombre"] or "PlayStation"))
            return hb
        return hb
    if _st.get("fuente") == "hid":
        _st["fuente"] = None
        tooltip("🎮 Mando desconectado")
    if _winmm is None:
        return None
    if _st["joy"] is None:
        ahora = time.time()
        if ahora - _st["ultimo_scan"] < 3:   # buscar el mando cada 3 s, no en cada lectura
            return None
        _st["ultimo_scan"] = ahora
        _st["joy"] = _buscar_mando()
        if _st["joy"] is None:
            return None
        _st["prev"] = _leer(_st["joy"]) or 0
        _st["fuente"] = "winmm"
        if not _st["avisado"]:
            _st["avisado"] = True
            tooltip("🎮 Mando conectado")
    b = _leer(_st["joy"])
    if b is None:          # se desconectó
        _st["joy"] = None
        _st["avisado"] = False
        tooltip("🎮 Mando desconectado")
    return b


# ---------- acciones ----------

def _accion_undo():
    try:
        mw.form.actionUndo.trigger()
    except Exception:
        try:
            mw.undo()
        except Exception:
            pass


def _toggle_marca(r):
    for nombre in ("toggle_mark_on_current_note", "onMark"):
        f = getattr(r, nombre, None)
        if f:
            f()
            return


def _bandera_roja(r):
    f = getattr(r, "set_flag_on_current_card", None)
    if f:
        f(1)
        return
    f = getattr(r, "setFlag", None) or getattr(r, "onFlag", None)
    if f:
        f(1)


def _responder(r, ease):
    try:
        r._answerCard(ease)
    except Exception:
        pass


def _mostrar(r):
    try:
        r._showAnswer()
    except Exception:
        try:
            r.web.eval("pycmd('ans');")
        except Exception:
            pass


EASE = {"otra_vez": 1, "dificil": 2, "bien": 3, "facil": 4}


def _ejecutar(accion):
    if not accion or accion == "nada":
        return
    estado = mw.state
    if accion == "deshacer":
        _accion_undo()
        return
    if estado == "overview" and accion in ("mostrar_o_bien", "mostrar"):
        try:
            mw.overview._linkHandler("study")
        except Exception:
            pass
        return
    if estado != "review":
        return
    r = mw.reviewer
    if not getattr(r, "card", None):
        return
    lado = getattr(r, "state", None)   # "question" o "answer"
    if accion == "marcar_estrella":
        _toggle_marca(r)
    elif accion == "bandera_roja":
        _bandera_roja(r)
    elif lado == "question":
        if accion in ("mostrar_o_bien", "mostrar"):
            _mostrar(r)
    elif lado == "answer":
        if accion == "mostrar_o_bien":
            _responder(r, 3)
        elif accion in EASE:
            _responder(r, EASE[accion])


def _tick():
    c = _cfg()
    if not c["activado"]:
        return
    b = _botones_actuales()
    if b is None:
        return
    nuevos = b & ~_st["prev"]       # solo los recién pulsados (no repite si lo mantienes)
    _st["prev"] = b
    if _st["probe"] is not None:
        _st["probe"](b)
        return
    if not nuevos:
        return
    if c["solo_con_anki_en_primer_plano"] and QApplication.activeWindow() is None:
        return
    # si hay un diálogo encima (editor, opciones…), no tocar el repaso
    act = QApplication.activeWindow()
    if act is not None and act is not mw:
        return
    nombre_por_bit = {v: k for k, v in c["botones"].items()}
    for bit in range(32):
        if nuevos & (1 << bit) and bit in nombre_por_bit:
            _ejecutar(c["acciones"].get(nombre_por_bit[bit]))
            break   # una acción por lectura


# ---------- palanca y touchpad ----------

def _anki_activo(c):
    return not c.get("solo_con_anki_en_primer_plano", True) or QApplication.activeWindow() is not None


def _tick_movimiento():
    try:
        movimiento.tick(mw, _cfg, _anki_activo, QApplication.activeWindow)
    except Exception as e:
        hid_sony.ESTADO["error"] = "movimiento: %r" % (e,)


# ---------- menú: probar botones ----------

def _probar():
    if _winmm is None:
        showInfo("Este complemento solo funciona en Windows.")
        return
    d = QDialog(mw)
    d.setWindowTitle("Mando PS5: probar botones")
    lay = QVBoxLayout(d)
    info = QLabel()
    info.setWordWrap(True)
    lay.addWidget(info)
    btn = QPushButton("Cerrar")
    btn.clicked.connect(d.close)
    lay.addWidget(btn)
    c = _cfg()
    nombre_por_bit = {v: k for k, v in c["botones"].items()}

    def ver(b):
        pulsados = [str(i) + (" (" + nombre_por_bit[i] + ")" if i in nombre_por_bit else "") for i in range(32) if b & (1 << i)]
        e = hid_sony.ESTADO
        if _st.get("fuente") == "hid":
            como = "%s por %s (lectura directa)" % (e["nombre"], "Bluetooth" if e["bt"] else "cable")
        else:
            como = "joystick de Windows nº %s" % _st["joy"]
        info.setText("Mando detectado: %s\n\nPulsa cada botón: aquí sale su número.\n\nPulsado ahora: %s\n\n"
                     "Palanca izquierda: %+.2f, %+.2f\nTouchpad: %s"
                     % (como, ", ".join(pulsados) or "—", e["palanca"][0], e["palanca"][1],
                        "no disponible" if not e["pad_disponible"] else
                        ("hundido (clic)" if e["pad_clic"] else ("dedo apoyado" if e["pad_dedo"] else "libre"))))

    if _st["joy"] is None:
        _st["ultimo_scan"] = 0

    def sin_mando():
        if _st["probe"] is None or (hid_sony.ESTADO["bits"] is not None or _st["joy"] is not None):
            return
        e = hid_sony.ESTADO
        info.setText("Buscando el mando…\n\nMandos de Sony vistos por Windows: %d\nInformes recibidos: %d\n%s\n\n"
                     "Comprueba en Configuración → Bluetooth que pone «Conectado» (no solo «Emparejado»). "
                     "Si no, pulsa el botón PS para que se conecte."
                     % (e["sony_vistos"], e["informes"], e["error"] or ""))
        QTimer.singleShot(1000, sin_mando)
    info.setText("Buscando el mando…")
    QTimer.singleShot(1500, sin_mando)
    _st["probe"] = ver
    d.finished.connect(lambda *_: _st.__setitem__("probe", None))
    d.resize(400, 280)
    d.show()


def _alternar():
    c = mw.addonManager.getConfig(__name__) or {}
    c["activado"] = not c.get("activado", True)
    mw.addonManager.writeConfig(__name__, c)
    movimiento.olvidar_config()
    tooltip("🎮 Mando " + ("activado" if c["activado"] else "desactivado"))


def _iniciar():
    if not ES_WINDOWS:
        return
    try:
        hid_sony.iniciar()
    except Exception as e:
        print("mando_ps5: HID no disponible", e)
    t = QTimer(mw)
    t.timeout.connect(_tick)
    t.start(max(10, int(_cfg()["milisegundos_entre_lecturas"])))
    _st["timer"] = t
    t2 = QTimer(mw)                      # aparte y más rápido, para que el ratón vaya fluido
    t2.timeout.connect(_tick_movimiento)
    t2.start(10)
    _st["timer_mov"] = t2
    a = QAction("Mando PS5: probar botones", mw)
    a.triggered.connect(_probar)
    mw.form.menuTools.addAction(a)
    a2 = QAction("Mando PS5: activar / desactivar", mw)
    a2.triggered.connect(_alternar)
    mw.form.menuTools.addAction(a2)


gui_hooks.main_window_did_init.append(_iniciar)
