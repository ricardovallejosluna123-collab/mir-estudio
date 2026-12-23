# -*- coding: utf-8 -*-
"""Temporizador MIR: cuenta atrás por tarjeta (25 s por defecto) en la pantalla de repaso
y estadísticas diarias (media de segundos, % que pasa del límite, nuevas vs repasos)."""
import os, json, time, datetime
from aqt import mw, gui_hooks
from aqt.qt import QAction
from aqt.utils import showInfo

_dir = os.path.dirname(__file__)
_uf = os.path.join(_dir, "user_files")
os.makedirs(_uf, exist_ok=True)
_sf = os.path.join(_uf, "estadisticas.json")
_st = {"start": None, "new": False, "pila": []}


def _cfg():
    c = mw.addonManager.getConfig(__name__) or {}
    return int(c.get("segundos", 25)), int(c.get("amarillo_desde", 10)), int(c.get("tope_inactividad", 120))


def _today():
    # el día de Anki cambia a las 4:00
    return (datetime.datetime.now() - datetime.timedelta(hours=4)).strftime("%Y-%m-%d")


def _load():
    try:
        with open(_sf, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def _save(d):
    try:
        with open(_sf, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
    except Exception:
        pass


def _num(x):
    return ("%.1f" % x).replace(".", ",")


def _resumen(d, lim):
    n = d.get("n", 0)
    if not n:
        return "Hoy: 0 tarjetas"
    rep = n - d.get("nuevas", 0)
    t_rep = d.get("t", 0) - d.get("t_nuevas", 0)
    s = "Hoy %d · media %s s" % (n, _num(d["t"] / n))
    if rep:
        s += " · repasos %s s" % _num(t_rep / rep)
    s += " · >%d s: %d %%" % (lim, round(100 * d.get("over", 0) / n))
    return s


_JS = r"""
(function(){
 if(!document.getElementById('mir-timer-css')){
  var st=document.createElement('style');st.id='mir-timer-css';
  st.textContent='body{padding-bottom:110px!important}#mir-timer{position:fixed;bottom:10px;left:10px;z-index:99999;padding:6px 12px;border-radius:10px;'+
   'font-family:system-ui,sans-serif;text-align:center;background:rgba(0,0,0,.6);color:#fff;pointer-events:none;min-width:70px}'+
   '#mir-t-num{font-size:30px;font-weight:700;line-height:1.1}#mir-t-lab{font-size:11px;font-weight:600}'+
   '#mir-t-info{font-size:11px;opacity:.85;white-space:nowrap}'+
   '#mir-timer.ok #mir-t-num{color:#7ddc7d}#mir-timer.warn #mir-t-num{color:#ffd54a}#mir-timer.over #mir-t-num{color:#ff6b6b}'+
   '#mir-timer.nueva.over #mir-t-num{color:#ffa94d}#mir-timer.calma{background:rgba(0,0,0,.35)}#mir-timer.calma #mir-t-num{font-size:20px}';
  document.head.appendChild(st);
 }
 window.mirTimerStart=function(limit,warn,info,nueva,calma){
  window.mirLimit=limit;window.mirWarn=warn;window.mirStart=Date.now();window.mirNueva=nueva;
  var b=document.getElementById('mir-timer');
  if(!b){b=document.createElement('div');b.id='mir-timer';document.body.appendChild(b);}
  b.innerHTML='<div id="mir-t-num"></div><div id="mir-t-lab"></div><div id="mir-t-info"></div>';
  document.getElementById('mir-t-info').textContent=info;
  if(window.mirT)clearInterval(window.mirT);
  if(calma){
   b.className='calma';
   document.getElementById('mir-t-num').textContent='📖';
   document.getElementById('mir-t-lab').textContent=calma;
   return;
  }
  document.getElementById('mir-t-lab').textContent='';
  window.mirTick();window.mirT=setInterval(window.mirTick,250);
 };
 window.mirTick=function(){
  var left=window.mirLimit-Math.floor((Date.now()-window.mirStart)/1000);
  var n=document.getElementById('mir-t-num'),b=document.getElementById('mir-timer');
  if(!n||!b)return;
  n.textContent=left>=0?String(left):'+'+(-left);
  b.className=(left>window.mirWarn?'ok':left>0?'warn':'over')+(window.mirNueva?' nueva':'');
 };
})();
"""


def _quitar_deshechas(*_):
    """Si retrocedes (R2 o Ctrl+Z), Anki borra esa respuesta de su historial: aquí también se descuenta."""
    try:
        while _st["pila"]:
            rid, dia, suma = _st["pila"][-1]
            if mw.col.db.scalar("select 1 from revlog where id=?", rid):
                return
            _st["pila"].pop()
            data = _load()
            d = data.get(dia, {})
            for k, v in suma.items():
                d[k] = max(0, round(d.get(k, 0) - v, 1))
            _save(data)
    except Exception:
        pass


def _on_question(card):
    _quitar_deshechas()
    lim, warn, _ = _cfg()
    _st["start"] = time.time()
    _st["new"] = card.type == 0
    info = _resumen(_load().get(_today(), {}), lim)
    # sin cuenta atrás: nuevas (type 0), en aprendizaje (1) y falladas que se reaprenden (3)
    calma = {0: "NUEVA · lee con calma", 1: "APRENDIENDO · sin prisa", 3: "FALLADA · repásala con calma"}.get(card.type, "")
    js = _JS + "window.mirTimerStart(%d,%d,%s,%s,%s);" % (lim, warn, json.dumps(info), "true" if _st["new"] else "false", json.dumps(calma))
    try:
        mw.reviewer.web.eval(js)
    except Exception:
        pass


def _on_answer(reviewer, card, ease):
    if _st["start"] is None:
        return
    lim, _, tope = _cfg()
    el = min(time.time() - _st["start"], tope)
    _st["start"] = None
    data = _load()
    d = data.setdefault(_today(), {})
    antes = dict(d)
    d["n"] = d.get("n", 0) + 1
    d["t"] = round(d.get("t", 0) + el, 1)
    if el > lim:
        d["over"] = d.get("over", 0) + 1
    if _st["new"]:
        d["nuevas"] = d.get("nuevas", 0) + 1
        d["t_nuevas"] = round(d.get("t_nuevas", 0) + el, 1)
    elif el > lim:
        d["over_repasos"] = d.get("over_repasos", 0) + 1
    if ease == 1:
        d["otra_vez"] = d.get("otra_vez", 0) + 1
    _save(data)
    suma = {k: round(v - antes.get(k, 0), 1) for k, v in d.items() if isinstance(v, (int, float)) and v != antes.get(k, 0)}
    _st["pila"].append((mw.col.db.scalar("select max(id) from revlog where cid=?", card.id), _today(), suma))
    del _st["pila"][:-50]


def _ver_stats():
    lim = _cfg()[0]
    data = _load()
    filas = []
    for k in sorted(data)[-14:]:
        d = data[k]
        filas.append("<tr><td>%s</td><td>%d</td><td>%s</td><td>%s</td><td>%d %%</td><td>%d</td><td>%s h</td></tr>" % (
            k, d.get("n", 0), _num(d["t"] / d["n"]) if d.get("n") else "-",
            _num((d["t"] - d.get("t_nuevas", 0)) / (d["n"] - d.get("nuevas", 0))) if d.get("n", 0) - d.get("nuevas", 0) else "-",
            round(100 * d.get("over", 0) / d["n"]) if d.get("n") else 0, d.get("nuevas", 0), _num(d.get("t", 0) / 3600)))
    html = ("<h3>Temporizador MIR · últimos 14 días (límite %d s)</h3><table border=1 cellpadding=4 style='border-collapse:collapse'>"
            "<tr><th>Día</th><th>Tarjetas</th><th>Media s</th><th>Media repasos s</th><th>&gt; límite</th><th>Nuevas</th><th>Tiempo</th></tr>%s</table>"
            "<p>Las tarjetas que se dejan abiertas más de %d s cuentan como %d s.</p>") % (lim, "".join(filas), _cfg()[2], _cfg()[2])
    showInfo(html, textFormat="rich", title="Temporizador MIR")


gui_hooks.reviewer_did_show_question.append(_on_question)
gui_hooks.reviewer_did_answer_card.append(_on_answer)
gui_hooks.state_did_undo.append(_quitar_deshechas)
_act = QAction("Temporizador MIR: estadísticas", mw)
_act.triggered.connect(_ver_stats)
mw.form.menuTools.addAction(_act)
