# -*- coding: utf-8 -*-
"""Cronómetro MIR (8 dic 2026): cuenta hacia adelante el tiempo REAL de repaso.
- Solo cuenta en la pantalla de repaso, con Anki delante y sin inactividad.
- Se pausa al volver al menú, al cambiar de ventana o minimizar, y sigue donde lo dejaste.
- Pausa por inactividad: si pasan X s sin mostrar/responder tarjetas, se pausa y descuenta ese tiempo.
- Tiempo por asignatura y por tramo (sesión); aviso de descanso a las 2 h 15 de tramo seguido.
- Desde el 30 dic (idea de Ricardo): segundos por tarjeta de CADA especialidad, arriba y en grande; el promedio general, aparte y debajo.
  Aviso suave si las últimas 10 tarjetas de esa especialidad bajan de X s de media.
- Guarda cada día en user_files/cronometro.json (lo lee Claude en el análisis del domingo).
Esquina inferior DERECHA (el Temporizador MIR de 25 s está en la izquierda)."""
import os, json, time, datetime
import html
from aqt import mw, gui_hooks
from aqt.qt import QAction, QTimer
from aqt.utils import showInfo, tooltip

_dir = os.path.dirname(__file__)
_uf = os.path.join(_dir, "user_files")
os.makedirs(_uf, exist_ok=True)
_f = os.path.join(_uf, "cronometro.json")

_s = {"last": time.monotonic(), "act": time.monotonic(), "idle": False, "since_act": 0.0,
      "asig": None, "asig_t": 0.0, "ult": {}, "pila": [], "out": None, "ses": 0.0, "alert": False, "nsave": 0, "data": None, "ses_i": None}


def _cfg():
    c = mw.addonManager.getConfig(__name__) or {}
    return (int(c.get("inactividad_seg", 120)), int(c.get("aviso_descanso_min", 135)) * 60,
            int(c.get("descanso_min", 10)) * 60)


def _rapido():
    try:
        return float((mw.addonManager.getConfig(__name__) or {}).get("aviso_rapido_seg", 6))
    except (TypeError, ValueError):
        return 6.0


def _today():
    # el día de Anki cambia a las 4:00
    return (datetime.datetime.now() - datetime.timedelta(hours=4)).strftime("%Y-%m-%d")


def _load():
    if _s["data"] is None:
        try:
            with open(_f, encoding="utf-8") as fh:
                _s["data"] = json.load(fh)
        except Exception:
            _s["data"] = {}
    return _s["data"]


def _save():
    try:
        tmp = _f + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(_load(), fh, ensure_ascii=False, indent=1)
        os.replace(tmp, _f)
    except Exception:
        pass


def _day():
    d = _load().setdefault(_today(), {})
    d.setdefault("total_s", 0.0)
    d.setdefault("asignaturas", {})
    # por especialidad: s = tiempo de las tarjetas respondidas aquí, n = cuántas, mal = «Otra vez» (sin lo del iPhone)
    d.setdefault("por_asig", {})
    d.setdefault("tramos", [])
    d.setdefault("pausas_inactividad", 0)
    d.setdefault("avisos_descanso", 0)
    return d


def _hms(s):
    s = int(s)
    return "%d:%02d:%02d" % (s // 3600, s % 3600 // 60, s % 60)


def _hm(s):
    s = int(s)
    return "%d h %02d min" % (s // 3600, s % 3600 // 60)


def _asig_de(card):
    try:
        # en un mazo temporal (repesca), la especialidad es la de su mazo de origen
        name = mw.col.decks.name(getattr(card, "odid", 0) or card.did)
    except Exception:
        return "Otro"
    p = name.split("::")
    if p[0] == "MIR" and len(p) > 1:
        x = p[1].strip()
        # «06 Neumologia» -> «Neumologia»
        return x.split(" ", 1)[1] if x[:2].isdigit() and " " in x else x
    return p[0]


_JS = r"""
(function(){
 if(!document.getElementById('mir-crono')){
  var d=document.createElement('div'); d.id='mir-crono';
  d.style.cssText='position:fixed;bottom:10px;right:10px;z-index:99999;padding:6px 12px;border-radius:10px;'+
   'font:600 13px/1.35 system-ui,Segoe UI,sans-serif;color:#eee;background:rgba(30,30,30,.86);'+
   'box-shadow:0 2px 8px rgba(0,0,0,.35);pointer-events:none;white-space:nowrap;text-align:right';
  document.body.appendChild(d);
 }
 window.mirCronoSet=function(t,m){var d=document.getElementById('mir-crono'); if(!d)return;
  d.innerHTML=t;
  d.style.background= m=='alerta'?'rgba(214,110,0,.93)': m=='pausa'?'rgba(95,95,95,.86)':'rgba(30,30,30,.86)';};
})();
"""


def _show(txt, mode):
    try:
        if mw.state == "review" and mw.reviewer and mw.reviewer.web:
            mw.reviewer.web.eval(_JS + "window.mirCronoSet(%s,%s);" % (json.dumps(txt), json.dumps(mode)))
    except Exception:
        pass


def _media(x):
    return "%d s/tarjeta" % round(x.get("s", 0) / x["n"]) if x.get("n") else "sin media aún"


def _general(d):
    v = d.get("por_asig", {}).values()
    return {"s": sum(x.get("s", 0) for x in v), "n": sum(x.get("n", 0) for x in v)}


def _display(mode=None):
    d = _day()
    if mode is None:
        mode = "alerta" if _s["alert"] else ("pausa" if _s["idle"] else "ok")
    icon = {"ok": "⏱", "pausa": "⏸", "alerta": "☕"}[mode]
    extra = " · inactivo" if mode == "pausa" else (" · ¡descanso!" if mode == "alerta" else "")
    lin = []
    if _s["asig"]:
        x = d["por_asig"].get(_s["asig"], {})
        lin.append("<span style='font-size:16px'>%s · <b>%s</b></span>" % (html.escape(_s["asig"]), _media(x)))
        lin.append("<span style='font-weight:500'>%d hecha%s · %s</span>" % (
            x.get("n", 0), "" if x.get("n", 0) == 1 else "s", _hms(d["asignaturas"].get(_s["asig"], 0))))
        u = _s["ult"].get(_s["asig"], [])
        if len(u) >= 10 and sum(u) / len(u) < _rapido():
            lin.append("<span style='color:#ffc45c'>Vas rápido: %d s en las 10 últimas</span>" % round(sum(u) / len(u)))
    lin.append("<span style='font-weight:500;font-size:12px;opacity:.8'>%s General %s · hoy %s · tramo %s%s</span>" % (
        icon, _media(_general(d)), _hms(d["total_s"]), _hms(_s["ses"]), extra))
    txt = "<br>".join(lin)
    _show(txt, mode)


def _activity(*a):
    _s["act"] = time.monotonic()
    _s["since_act"] = 0.0
    if _s["idle"]:
        _s["idle"] = False
    _display()


def _on_question(card):
    _s["asig"] = _asig_de(card)
    _s["asig_t"] = -max(0.0, min(1.0, time.monotonic() - _s["last"]))   # lo que el próximo segundo contaría de antes
    _activity()


def _on_answer(reviewer, card, ease):
    d = _day()
    d["tarjetas"] = d.get("tarjetas", 0) + 1
    k, seg = _asig_de(card), min(_s["asig_t"] + max(0.0, min(1.0, time.monotonic() - _s["last"])), 120.0)
    x = d["por_asig"].setdefault(k, {"s": 0.0, "n": 0, "mal": 0})
    x["s"] = round(x["s"] + seg, 1)
    x["n"] += 1
    x["mal"] += int(ease == 1)
    _s["ult"][k] = (_s["ult"].get(k, []) + [seg])[-10:]
    _s["pila"] = (_s["pila"] + [(_today(), k, seg, int(ease == 1))])[-50:]
    _s["asig_t"] = 0.0
    _activity()


def _al_deshacer(ch=None):
    """Ctrl+Z tras una nota: esa tarjeta se descuenta de su especialidad."""
    try:
        if not _s["pila"] or not getattr(getattr(ch, "changes", None), "study_queues", True):
            return
        if mw.state != "review":
            return
        dia, k, seg, mal = _s["pila"].pop()
        d = _load().get(dia, {})
        x = d.get("por_asig", {}).get(k)
        if x and x["n"] > 0:
            x["s"] = round(max(0.0, x["s"] - seg), 1)
            x["n"] -= 1
            x["mal"] = max(0, x["mal"] - mal)
            d["tarjetas"] = max(0, d.get("tarjetas", 0) - 1)
            _s["ult"][k] = _s["ult"].get(k, [])[:-1]
    except Exception:
        pass


def _tick():
    try:
        now = time.monotonic()
        dt = min(now - _s["last"], 5.0)   # si el PC se suspende, no cuenta el hueco
        _s["last"] = now
        idle_lim, aviso, descanso = _cfg()
        active = (mw.state == "review" and mw.isActiveWindow() and not mw.isMinimized()
                  and getattr(mw.reviewer, "card", None) is not None)
        d = _day()
        if not active:
            if _s["out"] is None:
                _s["out"] = now
            return
        # vuelve tras una pausa larga: nuevo tramo
        if _s["out"] is not None and now - _s["out"] >= descanso:
            _s["ses"] = 0.0
            _s["alert"] = False
            _s["ses_i"] = None
        _s["out"] = None
        if _s["ses_i"] is None or _s["ses_i"] >= len(d["tramos"]):
            hh = datetime.datetime.now().strftime("%H:%M")
            d["tramos"].append({"inicio": hh, "fin": hh, "s": 0.0})
            _s["ses_i"] = len(d["tramos"]) - 1
        tr = d["tramos"][_s["ses_i"]]
        # inactividad: pausa y descuenta lo contado desde la última acción
        if now - _s["act"] > idle_lim:
            if not _s["idle"]:
                _s["idle"] = True
                back = min(_s["since_act"], d["total_s"])
                d["total_s"] -= back
                _s["ses"] = max(0.0, _s["ses"] - back)
                tr["s"] = max(0.0, tr["s"] - back)
                if _s["asig"]:
                    a = d["asignaturas"]
                    a[_s["asig"]] = max(0.0, a.get(_s["asig"], 0.0) - back)
                d["pausas_inactividad"] += 1
                _s["asig_t"] = max(0.0, _s["asig_t"] - back)
                _s["since_act"] = 0.0
                _display("pausa")
            return
        d["total_s"] += dt
        _s["ses"] += dt
        _s["since_act"] += dt
        _s["asig_t"] += dt
        tr["s"] += dt
        tr["fin"] = datetime.datetime.now().strftime("%H:%M")
        if _s["asig"]:
            d["asignaturas"][_s["asig"]] = d["asignaturas"].get(_s["asig"], 0.0) + dt
        if _s["ses"] >= aviso and not _s["alert"]:
            _s["alert"] = True
            d["avisos_descanso"] += 1
            _display("alerta")
            _save()
            showInfo("☕ Llevas %s de repaso seguido.\n\nToca tu descanso. Cuando vuelvas, el cronómetro sigue "
                     "donde lo dejaste (si el descanso dura %d min o más, empieza un tramo nuevo)."
                     % (_hm(_s["ses"]), descanso // 60), title="Cronómetro MIR")
            return
        _s["nsave"] += 1
        if _s["nsave"] >= 15:
            _s["nsave"] = 0
            _save()
        _display()
    except Exception:
        pass


def _ver():
    data = _load()
    hoy = _today()
    d = _day()
    L = ["<b>Hoy (%s): %s</b> · %d tarjetas" % (hoy, _hm(d["total_s"]), d.get("tarjetas", 0))]
    if d.get("tarjetas"):
        L[-1] += " · %d s por tarjeta de media" % round(d["total_s"] / d["tarjetas"])
    pa = {k: x for k, x in d["por_asig"].items() if x.get("n")}
    if pa:
        sem = sorted(k for k in data if k != hoy)[-7:]
        L.append("<br><b>Por especialidad</b><table border=1 cellpadding=4 style='border-collapse:collapse'><tr><th>Especialidad</th>"
                 "<th>Tarjetas</th><th>s/tarjeta</th><th>Últimos 7 días</th><th>«Otra vez»</th></tr>")
        for k, x in sorted(pa.items(), key=lambda z: z[1]["s"] / z[1]["n"]):
            y = [data[z].get("por_asig", {}).get(k, {}) for z in sem]
            n7 = sum(z.get("n", 0) for z in y)
            L[-1] += "<tr><td>%s</td><td>%d</td><td><b>%d</b></td><td>%s</td><td>%d %%</td></tr>" % (
                html.escape(k), x["n"], round(x["s"] / x["n"]),
                "%d" % round(sum(z.get("s", 0) for z in y) / n7) if n7 else "-", round(100 * x.get("mal", 0) / x["n"]))
        g = _general(d)
        L[-1] += "<tr><td><i>General</i></td><td>%d</td><td><i>%d</i></td><td></td><td></td></tr></table>" % (g["n"], round(g["s"] / g["n"]))
    elif d["asignaturas"]:
        L.append("<br><b>Por asignatura</b>")
        for k, v in sorted(d["asignaturas"].items(), key=lambda x: -x[1]):
            if v >= 30:
                L.append("%s: %s" % (html.escape(k), _hm(v)))
    if d["tramos"]:
        L.append("<br><b>Tramos</b>")
        for t in d["tramos"]:
            if t["s"] >= 30:
                L.append("%s–%s: %s" % (t["inicio"], t["fin"], _hm(t["s"])))
    L.append("Pausas por inactividad: %d · avisos de descanso: %d" % (d["pausas_inactividad"], d["avisos_descanso"]))
    dias = sorted(k for k in data if k != hoy)[-7:]
    if dias:
        L.append("<br><b>Últimos días</b>")
        for k in reversed(dias):
            L.append("%s: %s" % (k, _hm(data[k].get("total_s", 0))))
    showInfo("<br>".join(L), textFormat="rich", title="Cronómetro MIR")


def _on_state(new_state, old_state):
    if old_state == "review":
        _save()


_timer = QTimer(mw)
_timer.timeout.connect(_tick)
_timer.start(1000)
gui_hooks.reviewer_did_show_question.append(_on_question)
gui_hooks.reviewer_did_show_answer.append(_activity)
gui_hooks.reviewer_did_answer_card.append(_on_answer)
gui_hooks.state_did_change.append(_on_state)
gui_hooks.state_did_undo.append(_al_deshacer)
gui_hooks.profile_will_close.append(_save)
_act = QAction("Cronómetro MIR: ver tiempos", mw)
_act.triggered.connect(_ver)
mw.form.menuTools.addAction(_act)
