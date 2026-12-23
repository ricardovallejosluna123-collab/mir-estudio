# -*- coding: utf-8 -*-
"""Reglas del modo concentración, sin Qt ni Windows (así se pueden probar con un reloj simulado)."""
import re

OK, WHATSAPP, DISTRACCION = "ok", "whatsapp", "distraccion"


def _hay(palabra, titulo):
    return re.search(r"(?<!\w)" + re.escape(palabra.lower()) + r"(?!\w)", titulo) is not None


SISTEMA = ("taskmgr.exe", "consent.exe", "lockapp.exe", "logonui.exe", "searchhost.exe", "startmenuexperiencehost.exe",
           "shellexperiencehost.exe", "shellhost.exe", "textinputhost.exe")


def es_escritorio(exe, titulo):
    return (exe or "").lower() == "explorer.exe" and (titulo or "").strip().lower() in ("", "program manager")


def clasificar(exe, titulo, cfg, solo_anki=False, bloques=False):
    """Anki no pasa por aquí. solo_anki: solo se permiten Anki y WhatsApp (y lo propio de Windows)."""
    exe, t = (exe or "").lower(), (titulo or "").lower()
    if "whatsapp" in exe:
        return WHATSAPP
    if exe in SISTEMA:
        return OK
    if es_escritorio(exe, titulo):
        return DISTRACCION      # quedarse en el escritorio también cuenta: se vuelve a Anki
    if exe in [x.lower() for x in cfg["navegadores"]]:
        if any(_hay(p, t) for p in cfg["paginas_bloqueadas"]):
            return DISTRACCION
        if _hay("whatsapp", t):
            return WHATSAPP
        if bloques and ".pdf" in t:
            return OK
        return OK if not solo_anki and any(_hay(p, t) for p in cfg["paginas_permitidas"]) else DISTRACCION
    if exe == "applicationframehost.exe" and _hay("whatsapp", t):
        return WHATSAPP
    if exe in [x.lower() for x in cfg["programas_bloqueados"]]:
        return DISTRACCION
    if not exe:
        return OK      # no se pudo saber qué es: se deja en paz
    if bloques:      # Claude y lo que hace falta para un bloque; una carpeta abierta también vale
        return OK if exe == "explorer.exe" or exe in [x.lower() for x in cfg["programas_bloques"]] else DISTRACCION
    return DISTRACCION if solo_anki else OK


class Sesion:
    """estado: estudio | descanso | pausa | fin"""

    def __init__(self, cfg, ahora, minutos, con_descanso=True):
        self.cfg, self.inicio = cfg, ahora
        self.d = cfg["descanso_minutos"] * 60 if con_descanso and minutos >= 60 else 0
        self.total = minutos * 60
        self.fin = ahora + self.total if minutos else float("inf")      # 0 = sin límite
        m = ahora + (self.total - self.d) / 2.0
        self.desc = (m, m + self.d) if self.d else None
        self.mal_desde = None
        self.ultimo = ahora
        self.wa_hasta = None        # visita en curso
        self.wa_libre = ahora       # desde cuándo se puede volver a entrar
        self.pase_hasta = 0         # música
        self.r = {"fugas": 0, "seg_fuera": 0.0, "seg_whatsapp": 0.0, "visitas_whatsapp": 0, "seg_estudio": 0.0,
                  "pausas": 0, "seg_pausa": 0.0}
        self.p_desde = self.p_hasta = None      # pausa corta en curso (el reloj se detiene)

    def estado(self, ahora):
        if self.p_desde is not None:
            return "pausa"
        if ahora >= self.fin:
            return "fin"
        if self.desc and self.desc[0] <= ahora < self.desc[1]:
            return "descanso"
        return "estudio"

    def activo(self, ahora):
        """segundos de sesión sin contar pausas ni descanso"""
        x = ahora - self.inicio - self.r["seg_pausa"]
        if self.p_desde is not None:
            x -= ahora - self.p_desde
        if self.desc:
            x -= max(0, min(ahora, self.desc[1]) - self.desc[0])
        return max(0, x)

    def queda(self, ahora):
        """segundos hasta el próximo cambio"""
        e = self.estado(ahora)
        if e == "pausa":
            return max(0, self.p_hasta - ahora)
        if e == "descanso":
            return self.desc[1] - ahora
        if self.desc and ahora < self.desc[0]:
            return self.desc[0] - ahora
        return max(0, self.fin - ahora)

    def pase_musica(self, ahora):
        self.pase_hasta = ahora + self.cfg["musica_segundos"]

    def ampliar_whatsapp(self, ahora):
        base = self.wa_hasta if self.wa_hasta and self.wa_hasta > ahora else ahora
        self.wa_hasta = base + self.cfg["whatsapp_ampliacion_minutos"] * 60

    def abrir_whatsapp(self, ahora):
        """True si se puede entrar ya; False si hay que esperar"""
        if self.wa_hasta is not None and self.wa_hasta > ahora:
            return True
        if ahora < self.wa_libre:
            return False
        self.wa_hasta = ahora + self.cfg["whatsapp_minutos"] * 60
        self.r["visitas_whatsapp"] += 1
        return True

    def cerrar_whatsapp(self, ahora):
        if self.wa_hasta is not None:
            self.wa_hasta = None
            self.wa_libre = ahora + self.cfg["whatsapp_espera_minutos"] * 60

    def espera_whatsapp(self, ahora):
        return 0 if self.wa_hasta is not None else max(0, self.wa_libre - ahora)

    def pausa(self, ahora, segundos):
        """Pausa pedida al llegar al aviso de tarjetas: sustituye al descanso de la mitad si aún no llegó"""
        if self.estado(ahora) != "estudio":
            return
        if self.desc and ahora < self.desc[0]:
            self.fin -= self.desc[1] - self.desc[0]
        self.desc = (ahora, ahora + segundos)
        self.fin += segundos

    def pausa_corta(self, ahora):
        """Botón «Pausa 5 min»: detiene el reloj. Si ya está en pausa, da otros 5."""
        seg = self.cfg.get("pausa_corta_minutos", 5) * 60
        if self.estado(ahora) == "pausa":
            self.p_hasta = max(self.p_hasta, ahora) + seg
            return True
        if self.estado(ahora) != "estudio":
            return False
        self.p_desde, self.p_hasta = ahora, ahora + seg
        self.r["pausas"] += 1
        return True

    def pasada(self, ahora):
        """segundos de más desde que se acabó la pausa"""
        return max(0, ahora - self.p_hasta) if self.p_desde is not None else 0

    def reanudar(self, ahora):
        """Todo lo que quedaba (sesión, descanso, WhatsApp) sigue donde estaba"""
        if self.p_desde is None:
            return
        d = ahora - self.p_desde
        self.p_desde = self.p_hasta = None
        self.r["seg_pausa"] += d
        self.fin += d
        if self.desc and self.desc[0] >= ahora - d:
            self.desc = (self.desc[0] + d, self.desc[1] + d)
        if self.wa_hasta is not None:
            self.wa_hasta += d
        self.mal_desde, self.ultimo = None, ahora

    def acabar_descanso(self, ahora):
        """vuelve antes: el tiempo que sobra se quita del final"""
        if self.estado(ahora) == "descanso":
            sobra = self.desc[1] - ahora
            self.desc = (self.desc[0], ahora)
            self.fin -= sobra

    def paso(self, ahora, clase):
        """Devuelve (orden, segundos): nada | aviso | volver | whatsapp"""
        dt = min(5.0, max(0.0, ahora - self.ultimo))
        self.ultimo = ahora
        if self.estado(ahora) != "estudio":
            self.mal_desde = None
            return "nada", 0
        # visita de WhatsApp caducada: empieza la espera
        if self.wa_hasta is not None and ahora >= self.wa_hasta:
            self.wa_hasta = None
            self.wa_libre = ahora + self.cfg["whatsapp_espera_minutos"] * 60
        if clase == WHATSAPP:
            if self.wa_hasta is None and ahora >= self.wa_libre:
                self.wa_hasta = ahora + self.cfg["whatsapp_minutos"] * 60
                self.r["visitas_whatsapp"] += 1
            if self.wa_hasta is not None:
                self.r["seg_whatsapp"] += dt
                self.mal_desde = None
                return "whatsapp", self.wa_hasta - ahora
        elif clase == OK or ahora < self.pase_hasta:
            self.mal_desde = None
            self.r["seg_estudio"] += dt if clase == OK else 0
            return "nada", 0
        self.r["seg_fuera"] += dt
        if self.mal_desde is None:
            self.mal_desde = ahora
        g = self.cfg["segundos_de_aviso"] - (ahora - self.mal_desde)
        if g > 0:
            return "aviso", g
        self.mal_desde = None
        self.r["fugas"] += 1
        return "volver", 0


def mmss(s):
    s = int(round(max(0, s)))
    return "%d:%02d:%02d" % (s // 3600, s % 3600 // 60, s % 60) if s >= 3600 else "%d:%02d" % (s // 60, s % 60)
