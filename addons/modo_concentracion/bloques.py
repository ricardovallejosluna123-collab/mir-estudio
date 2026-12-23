# -*- coding: utf-8 -*-
"""Contador de bloques del día (sin Qt ni Windows). Guarda cuándo acabó cada bloque y cuánto duró, sin pausas ni descansos."""
import datetime, json, os


def dia(ahora):
    return (datetime.datetime.fromtimestamp(ahora) - datetime.timedelta(hours=4)).strftime("%Y-%m-%d")


class Bloques:
    def __init__(self, ruta, ahora, meta=None):
        self.ruta = ruta
        try:
            with open(ruta, encoding="utf-8") as f:
                self.todo = json.load(f)
        except Exception:
            self.todo = {}
        # 'parcial': segundos ya dedicados al bloque en curso en sesiones anteriores de hoy
        self.d = self.todo.setdefault(dia(ahora), {"meta": meta or 4, "hechos": [], "parcial": 0})
        if meta:
            self.d["meta"] = meta
        self.base = -self.d["parcial"]      # tiempo activo de la sesión en el que empezó este bloque
        self.ritmo = None

    n = property(lambda self: len(self.d["hechos"]))
    meta = property(lambda self: self.d["meta"])

    def fijar_ritmo(self, segundos):
        """minutos por bloque para llegar a la meta en esta sesión (None si no hay límite)"""
        faltan = self.meta - self.n
        self.ritmo = (segundos + self.d["parcial"]) / faltan if segundos and faltan > 0 else None

    def en_este(self, activo):
        return max(0, activo - self.base)

    def hecho(self, activo, ahora):
        self.d["hechos"].append({"fin": datetime.datetime.fromtimestamp(ahora).strftime("%H:%M"), "seg": int(self.en_este(activo))})
        self.base, self.d["parcial"] = activo, 0
        self.d["meta"] = max(self.meta, self.n)
        self.guardar()

    def quitar(self, activo):
        """Lo marcó por error: el tiempo vuelve al bloque en curso"""
        if self.d["hechos"]:
            self.base -= self.d["hechos"].pop()["seg"]
            self.guardar()

    def cerrar(self, activo):
        self.d["parcial"] = int(self.en_este(activo)) if self.n < self.meta else 0
        self.guardar()

    def media(self):
        h = [x["seg"] for x in self.d["hechos"] if x["seg"] > 0]
        return sum(h) / len(h) if h else 0

    def guardar(self):
        try:
            os.makedirs(os.path.dirname(self.ruta), exist_ok=True)
            with open(self.ruta + ".tmp", "w", encoding="utf-8") as f:
                json.dump(self.todo, f, ensure_ascii=False, indent=1)
            os.replace(self.ruta + ".tmp", self.ruta)
        except Exception:
            pass
