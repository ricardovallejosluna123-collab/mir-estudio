"""Recoge del repositorio privado de GitHub los repasos que sube el iPhone.

La clave se guarda solo en este PC (user_files/nube.json). No usa nada de Anki,
para poder probarlo por separado.
"""

from __future__ import annotations

import json
import os
import re

import requests

API = "https://api.github.com/repos/"


class NubeError(Exception):
    pass


def leer(path: str) -> dict:
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:  # noqa: BLE001
        return {}


def guardar(path: str, conf: dict) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(conf, f)
    os.replace(tmp, path)


def limpiar_repo(t: str) -> str:
    t = re.sub(r"^https?://github\.com/", "", (t or "").strip(), flags=re.I)
    t = re.sub(r"(\.git)?/*$", "", t)
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", t):
        raise NubeError("Escribe el repositorio como usuario/nombre.")
    return t


def _get(conf: dict, path: str, raw: bool = False):
    try:
        r = requests.get(
            API + conf["repo"] + path,
            headers={
                "Authorization": "Bearer " + conf["key"],
                "Accept": "application/vnd.github.raw+json" if raw else "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
            },
            timeout=25,
        )
    except requests.RequestException as e:
        raise NubeError("No hay conexión con GitHub.") from e
    if r.status_code == 404:
        return None
    if r.status_code == 401:
        raise NubeError("La clave de GitHub no vale o caducó.")
    if r.status_code != 200:
        raise NubeError(f"GitHub respondió con el error {r.status_code}.")
    return r


def probar(conf: dict) -> None:
    r = _get(conf, "")
    if r is None:
        raise NubeError("No encuentro ese repositorio con esa clave.")
    if not r.json().get("private"):
        raise NubeError("Ese repositorio es PÚBLICO. Cámbialo a privado.")


def novedades(conf: dict, exports: dict) -> list[tuple[str, str, str]]:
    """(export_id, sha, texto) de los repasos que cambiaron y salieron de ESTE PC."""
    r = _get(conf, "/contents/repasos")
    if r is None:
        # carpeta aún sin crear, o repositorio inaccesible: distinguirlo
        probar(conf)
        return []
    out = []
    for f in r.json():
        eid, ext = os.path.splitext(f.get("name", ""))
        if ext != ".json" or eid not in exports or conf.get("vistos", {}).get(eid) == f["sha"]:
            continue
        c = _get(conf, f"/contents/repasos/{eid}.json", raw=True)
        if c is not None:
            out.append((eid, f["sha"], c.content.decode("utf-8")))
    return sorted(out, key=lambda x: exports[x[0]].get("created", 0))
