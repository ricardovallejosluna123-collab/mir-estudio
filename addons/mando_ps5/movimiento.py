# -*- coding: utf-8 -*-
"""Palanca izquierda → desplaza la tarjeta. Touchpad → mueve el ratón y hace clic. (v2, 21 dic 2026)"""
import sys, time, ctypes
from . import hid_sony

MOVER, IZQ_ABAJO, IZQ_ARRIBA = 0x0001, 0x0002, 0x0004

_user32 = None
if sys.platform.startswith("win"):
    _user32 = ctypes.WinDLL("user32")
    _user32.mouse_event.argtypes = [ctypes.c_uint32, ctypes.c_int32, ctypes.c_int32, ctypes.c_uint32, ctypes.c_size_t]
    _user32.mouse_event.restype = None


def _raton(que, dx=0, dy=0):
    if _user32 is not None:
        _user32.mouse_event(que, dx, dy, 0, 0)


_m = {"rx": 0.0, "ry": 0.0, "clic": False, "clic_visto": False, "vel": (0, 0), "enviado": 0.0, "cfg": None, "cfg_t": 0.0}

# El desplazamiento lo anima la propia página: aquí solo se le dice la velocidad (px/s).
# Si deja de recibir órdenes 0,3 s (mando apagado), se para sola.
JS = """(function(vx,vy){
var m=window.__mandoPS5;
if(!m){m=window.__mandoPS5={x:0,y:0,rx:0,ry:0,t:0,l:0,on:false,b:{}};
 var mueve=function(e,h,d){var p=h?'scrollLeft':'scrollTop',a=e[p];
  e.scrollBy(h?{left:d,top:0,behavior:'instant'}:{left:0,top:d,behavior:'instant'});return e[p]!==a;};
 var dentro=function(h,t){var c=m.b[h];if(c&&t-c.t<400)return c.e;
  var r=null,s=0,q=document.querySelectorAll('#qa *');
  for(var i=0;i<q.length&&i<3000;i++){var e=q[i],f=h?e.scrollWidth-e.clientWidth:e.scrollHeight-e.clientHeight;
   if(f>1&&e.clientHeight>0){var o=getComputedStyle(e)[h?'overflowX':'overflowY'];
    if(o==='auto'||o==='scroll'){var k=e.getBoundingClientRect();
     if(k.bottom>0&&k.top<innerHeight&&k.width*k.height>s){s=k.width*k.height;r=e;}}}}
  m.b[h]={t:t,e:r};return r;};
 var eje=function(h,d,t){if(!d)return;var p=document.scrollingElement||document.documentElement;
  if(mueve(p,h,d))return;var e=dentro(h,t);if(e)mueve(e,h,d);};
 m.paso=function(){var t=performance.now();
  if(t-m.t>300||(!m.x&&!m.y)){m.on=false;return;}
  var s=Math.min(50,t-m.l)/1000;m.l=t;m.rx+=m.x*s;m.ry+=m.y*s;
  var ix=Math.trunc(m.rx),iy=Math.trunc(m.ry);m.rx-=ix;m.ry-=iy;
  eje(true,ix,t);eje(false,iy,t);requestAnimationFrame(m.paso);};}
m.x=vx;m.y=vy;m.t=performance.now();
if(!m.on&&(vx||vy)){m.on=true;m.l=m.t;m.rx=m.ry=0;requestAnimationFrame(m.paso);}
})(%d,%d);"""


def olvidar_config():
    _m["cfg"] = None


def _config(leer):
    ahora = time.monotonic()
    if _m["cfg"] is None or ahora - _m["cfg_t"] > 2:      # no leer el archivo 100 veces por segundo
        _m["cfg"], _m["cfg_t"] = leer(), ahora
    return _m["cfg"]


def _curva(v, muerta):
    a = abs(v)
    if a <= muerta:
        return 0.0
    f = min(1.0, (a - muerta) / (1.0 - muerta))
    return (f * f) * (1 if v > 0 else -1)                 # poco inclinada = lento y preciso


def _soltar_clic():
    if _m["clic"]:
        _m["clic"] = False
        _raton(IZQ_ARRIBA)


def _desplazar(mw, vel):
    ahora = time.monotonic()
    if vel == _m["vel"] and (vel == (0, 0) or ahora - _m["enviado"] < 0.1):
        return
    _m["vel"], _m["enviado"] = vel, ahora
    mw.web.eval(JS % vel)


def tick(mw, leer_cfg, anki_activo, ventana_activa):
    e = hid_sony.ESTADO
    dx, dy = hid_sony.tomar_movimiento()
    clic = e["pad_clic"]
    nuevo_clic = clic and not _m["clic_visto"]
    _m["clic_visto"] = clic
    if e["bits"] is None and _m["vel"] == (0, 0) and not _m["clic"]:
        return
    c = _config(leer_cfg)
    activo = e["bits"] is not None and c.get("activado", True) and anki_activo(c)

    # --- touchpad: ratón ---
    pad = activo and c.get("touchpad_mueve_raton", True)
    if pad and (dx or dy):
        s = float(c.get("sensibilidad_touchpad", 1.0))
        _m["rx"] += dx * s
        _m["ry"] += dy * s
        ix, iy = int(_m["rx"]), int(_m["ry"])
        _m["rx"] -= ix
        _m["ry"] -= iy
        if ix or iy:
            _raton(MOVER, ix, iy)
    if pad and nuevo_clic:
        _m["clic"] = True
        _raton(IZQ_ABAJO)
    elif not clic or e["bits"] is None:
        _soltar_clic()

    # --- palanca izquierda: tarjeta ---
    vel = (0, 0)
    if activo and c.get("palanca_desplaza_tarjeta", True) and ventana_activa() is mw:
        muerta = min(0.9, max(0.05, float(c.get("zona_muerta_palanca", 0.18))))
        tope = float(c.get("velocidad_palanca", 1500))
        x, y = e["palanca"]
        vel = (int(_curva(x, muerta) * tope), int(_curva(y, muerta) * tope))
    _desplazar(mw, vel)
