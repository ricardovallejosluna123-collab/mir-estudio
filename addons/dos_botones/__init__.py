# -*- coding: utf-8 -*-
"""Freno y 2 botones MIR.
1) FRENO: la respuesta no se puede ver hasta que pasan unos segundos (6 por defecto), con el botón, el teclado o el mando.
2) BOTONES: 2 («Otra vez» y «Bien»), 3 (más «Difícil»; desde el 30 dic, pedido por Ricardo) o los 4 de Anki. Con 2, las teclas
   2, 3 y 4 cuentan como «Bien»; con 3, la 4 cuenta como «Bien». No cambia los plazos de Anki.
3) Tras girar, la nota espera 1 segundo, para que una pulsación doble no la dé por buena.
Todo se ajusta o se apaga en Herramientas → Freno y 2 botones."""
import datetime, json, os, time
from aqt import gui_hooks, mw
from aqt.qt import QAction, QMenu
from aqt.reviewer import Reviewer
from aqt.utils import showInfo, tooltip

_uf = os.path.join(os.path.dirname(__file__), "user_files")
os.makedirs(_uf, exist_ok=True)
_sf = os.path.join(_uf, "freno.json")
# cid: tarjeta en pantalla · t0: cuándo salió la pregunta · t1: cuándo se giró · libre: tras deshacer no hay que esperar otra vez
_st = {"cid": None, "t0": 0.0, "t1": 0.0, "libre": 0.0, "gira": 0.0}
_ahora = time.monotonic


def _cfg():
    c = mw.addonManager.getConfig(__name__) or {}
    return (max(0.0, min(30.0, float(c.get("freno_segundos", 6)))),
            max(0.0, min(5.0, float(c.get("espera_nota", 1)))), _cuantos(c))


def _cuantos(c):
    """2, 3 o 4 botones. Si la configuración guardada es la antigua, manda «dos_botones» hasta que se elija en el menú."""
    try:
        n = int(c.get("botones", 0))
    except (TypeError, ValueError):
        n = 0
    return n if n in (2, 3, 4) else (2 if c.get("dos_botones", True) else 4)


def _guarda_cfg(**k):
    c = mw.addonManager.getConfig(__name__) or {}
    c.update(k)
    mw.addonManager.writeConfig(__name__, c)


def _dia():
    return (datetime.datetime.now() - datetime.timedelta(hours=4)).strftime("%Y-%m-%d")


def _lee():
    try:
        with open(_sf, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def _suma(**k):
    try:
        t = _lee()
        d = t.setdefault(_dia(), {})
        for n, v in k.items():
            d[n] = round(d.get(n, 0) + v, 1)
        with open(_sf, "w", encoding="utf-8") as f:
            json.dump(t, f, ensure_ascii=False, indent=1)
    except Exception:
        pass


_JS = r"""
(function(){
 if(!document.getElementById('mir-freno-css')){var s=document.createElement('style');s.id='mir-freno-css';
  s.textContent='#ansbut.mf{min-width:270px;background-repeat:no-repeat}#ansbut.mf-no{color:#f2a33a!important;font-weight:700}'+
   'button[data-ease].mf-esp{opacity:.35}button[data-ease]{min-width:130px}';document.head.appendChild(s);}
 var M=window.mirFreno=window.mirFreno||{};
 M.texto=function(b,t){for(var i=0;i<b.childNodes.length;i++)if(b.childNodes[i].nodeType===3){b.childNodes[i].nodeValue=t;return}
  b.insertBefore(document.createTextNode(t),b.firstChild)};
 M.pinta=function(){var b=document.getElementById('ansbut');if(!b){clearInterval(M.i);return}
  var q=M.fin-Date.now();b.classList.add('mf');
  if(q<=0){clearInterval(M.i);b.classList.remove('mf-no');b.style.backgroundImage='';M.texto(b,M.listo);return}
  var n=Math.ceil(q/1000),p=Math.min(100,100-q/M.total*100);
  b.style.backgroundImage='linear-gradient(90deg,rgba(76,192,174,.45) '+p+'%,transparent '+p+'%)';
  M.texto(b,Date.now()<M.golpe?'Espera '+n+' s: ¿cuál es tu respuesta?':'Piensa… '+n)};
 M.pregunta=function(queda,total,listo){clearInterval(M.i);clearInterval(M.j);M.fin=Date.now()+queda;M.total=total||1;M.golpe=0;M.listo=listo;
  M.pinta();if(queda>0)M.i=setInterval(M.pinta,80)};
 M.frena=function(){M.golpe=Date.now()+1500;var b=document.getElementById('ansbut');if(b){b.classList.add('mf-no');M.pinta()}};
 M.respuesta=function(ms){clearInterval(M.i);clearInterval(M.j);var f=Date.now()+ms;
  var g=function(){var e=Date.now()<f;document.querySelectorAll('button[data-ease]').forEach(function(b){b.classList.toggle('mf-esp',e)});if(!e)clearInterval(M.j)};
  g();if(ms>0)M.j=setInterval(g,60)};
})();
"""


def _js(orden):
    try:
        mw.reviewer.bottom.web.eval(_JS + orden)
    except Exception:
        pass


def _queda():
    """Segundos que faltan para poder ver la respuesta (0 = ya se puede)."""
    return max(0.0, _cfg()[0] - (_ahora() - _st["t0"]))


def _pinta_pregunta():
    from aqt.utils import tr
    _js("mirFreno.pregunta(%d,%d,%s);" % (_queda() * 1000, _cfg()[0] * 1000, json.dumps(tr.studying_show_answer())))


def _al_preguntar(card):
    # si Anki redibuja la misma tarjeta (nota, sincronizar…), el tiempo ya pensado cuenta
    if _st["cid"] != card.id:
        _st["cid"], _st["t0"] = card.id, _ahora()
    if _ahora() < _st["libre"]:
        _st["libre"], _st["t0"] = 0.0, -1e9
    _pinta_pregunta()


def _al_deshacer(*_):
    # Anki avisa ANTES de pintar la tarjeta que vuelve: ya la pensaste, no se espera otra vez
    _st["libre"], _st["cid"] = _ahora() + 2, None


_original = Reviewer._showAnswer


def _mostrar(self, *a, **k):
    # `state == "answer"` = Anki solo redibuja una respuesta que ya estaba a la vista
    if mw.state == "review" and self.card and self.state == "question":
        if _queda() > 0:
            _js("mirFreno.frena();")
            _suma(frenadas=1)
            return None
        _st["t1"] = _ahora()
        _st["gira"] = min(120.0, _st["t1"] - _st["t0"]) if _st["t0"] > 0 else 0.0
    return _original(self, *a, **k)


Reviewer._showAnswer = _mostrar


def _al_responder(card):
    ms = max(0.0, _cfg()[1] - (_ahora() - _st["t1"])) * 1000
    _js("mirFreno.respuesta(%d);" % ms)


def _antes_de_nota(par, reviewer, card):
    sigue, nota = par
    _, espera, dos = _cfg()
    if _ahora() - _st["t1"] < espera:
        _suma(notas_frenadas=1)
        return (False, nota)
    if (dos == 2 and nota in (2, 4)) or (dos == 3 and nota == 4):
        nota = 3
    return (sigue, nota)


def _tras_nota(reviewer, card, ease):
    _st["cid"] = None                    # si vuelve a salir la misma, se espera otra vez
    _suma(tarjetas=1, seg_pregunta=_st["gira"], otra_vez=int(ease == 1))


def _botones(botones, reviewer, card):
    dejar = {2: (1, 3), 3: (1, 2, 3)}.get(_cfg()[2])
    if dejar and len(botones) == 4:
        return tuple(b for b in botones if b[0] in dejar)
    return botones


gui_hooks.reviewer_did_show_question.append(_al_preguntar)
gui_hooks.reviewer_did_show_answer.append(_al_responder)
gui_hooks.reviewer_will_answer_card.append(_antes_de_nota)
gui_hooks.reviewer_did_answer_card.append(_tras_nota)
gui_hooks.reviewer_will_init_answer_buttons.append(_botones)
gui_hooks.state_did_undo.append(_al_deshacer)


# ---------- menú ----------

def _ver_datos():
    t = _lee()
    n1 = lambda x: ("%.1f" % x).replace(".", ",")
    filas = "".join("<tr><td>%s</td><td>%d</td><td>%s</td><td>%d</td><td>%d %%</td></tr>" % (
        k, d.get("tarjetas", 0), n1(d.get("seg_pregunta", 0) / d["tarjetas"]) if d.get("tarjetas") else "-",
        d.get("frenadas", 0), round(100 * d.get("otra_vez", 0) / d["tarjetas"]) if d.get("tarjetas") else 0)
        for k, d in sorted(t.items())[-14:])
    showInfo("<h3>Freno y 2 botones · últimos 14 días</h3><table border=1 cellpadding=4 style='border-collapse:collapse'><tr><th>Día</th><th>Tarjetas</th>"
             "<th>Segundos pensando</th><th>Veces frenado</th><th>Otra vez</th></tr>%s</table>" % filas, textFormat="rich", title="Freno y 2 botones")


def _menu():
    m = QMenu("Freno y 2 botones", mw)
    seg, _, dos = _cfg()
    marcas = {}

    def pon(s):
        _guarda_cfg(freno_segundos=s)
        for k, a in marcas.items():
            a.setChecked(k == s)
        tooltip("Freno: %d segundos" % s if s else "Freno apagado")
        if mw.state == "review" and mw.reviewer.card and mw.reviewer.state == "question":
            _pinta_pregunta()
    for s, txt in ((4, "Esperar 4 segundos"), (6, "Esperar 6 segundos"), (8, "Esperar 8 segundos"), (0, "Sin freno")):
        a = QAction(txt, m)
        a.setCheckable(True)
        a.setChecked(s == seg)
        a.triggered.connect(lambda _=False, s=s: pon(s))
        m.addAction(a)
        marcas[s] = a
    m.addSeparator()
    cuantos = {}

    def pon_botones(n):
        _guarda_cfg(botones=n)
        for k, a in cuantos.items():
            a.setChecked(k == n)
        tooltip("%d botones. Se nota desde la siguiente tarjeta" % n)
    for n, txt in ((2, "2 botones: Otra vez y Bien"), (3, "3 botones: Otra vez, Difícil y Bien"), (4, "Los 4 botones de Anki")):
        a = QAction(txt, m)
        a.setCheckable(True)
        a.setChecked(n == dos)
        a.triggered.connect(lambda _=False, n=n: pon_botones(n))
        m.addAction(a)
        cuantos[n] = a
    m.addSeparator()
    c = QAction("Ver mis datos", m)
    c.triggered.connect(lambda *_: _ver_datos())
    m.addAction(c)
    mw.form.menuTools.addMenu(m)
    _st["menu"] = m


gui_hooks.main_window_did_init.append(_menu)
