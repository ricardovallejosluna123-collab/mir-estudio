"""Recoge del repositorio privado de GitHub los repasos que sube el iPhone.

La clave se guarda solo en este PC (user_files/nube.json). No usa nada de Anki,
para poder probarlo por separado.
"""

from __future__ import annotations

import base64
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


def _fecha(texto: str) -> int:
    try:
        return max((int(a.get("at", 0)) for a in json.loads(texto)["answers"]), default=0)
    except (ValueError, KeyError, TypeError):
        return 0


def novedades(conf: dict) -> list[tuple[str, str, str, dict | None]]:
    """(export_id, sha, texto, registro) de los repasos que cambiaron, sea cual sea
    el equipo que mandó el mazo."""
    r = _get(conf, "/contents/repasos")
    if r is None:
        # carpeta aún sin crear, o repositorio inaccesible: distinguirlo
        probar(conf)
        return []
    out = []
    for f in r.json():
        eid, ext = os.path.splitext(f.get("name", ""))
        if ext != ".json" or conf.get("vistos", {}).get(eid) == f["sha"]:
            continue
        c = _get(conf, f"/contents/repasos/{eid}.json", raw=True)
        if c is not None:
            out.append((eid, f["sha"], c.content.decode("utf-8"), leer_registro(conf, eid)))
    return sorted(out, key=lambda x: _fecha(x[2]))


# --- registro compartido ----------------------------------------------------
# registros/<export_id>.json: lo sube el equipo que manda el mazo, para que
# cualquier otro pueda recoger los repasos. «hechas» = cuántas respuestas aplicó
# ya un equipo: si a otro le faltan, es que aún no ha sincronizado.


def leer_registro(conf: dict, eid: str) -> dict | None:
    r = _get(conf, f"/contents/registros/{eid}.json", raw=True)
    if r is None:
        return None
    try:
        d = json.loads(r.content.decode("utf-8"))
        return d if isinstance(d, dict) else None
    except ValueError:
        return None


def subir_registro(conf: dict, eid: str, datos: dict, hechas: int = 0, espera: int = 60) -> None:
    path = f"/contents/registros/{eid}.json"
    for _ in range(3):
        g = _get(conf, path)
        cuerpo, sha = dict(datos), None
        if g is not None:
            j = g.json()
            sha = j["sha"]
            try:
                antes = json.loads(base64.b64decode(j.get("content", "")).decode("utf-8"))
                cuerpo = {**cuerpo, **antes}
                hechas = max(hechas, int(antes.get("hechas", 0)))
            except (ValueError, TypeError):
                pass
        cuerpo["hechas"] = hechas
        b = {
            "message": f"Registro del mazo {eid}",
            "content": base64.b64encode(json.dumps(cuerpo).encode("utf-8")).decode("ascii"),
        }
        if sha:
            b["sha"] = sha
        r = _post(conf, path, b, "PUT", espera)
        if r.status_code in (200, 201):
            return
        if r.status_code not in (409, 422):
            break
    raise NubeError(f"GitHub no aceptó el registro del mazo (error {r.status_code}).")


# --- mazo hacia el iPhone -------------------------------------------------
# Va en una rama aparte («mazo») con un solo commit, que se sustituye cada vez:
# así el repositorio no crece con cada envío.


def _post(conf: dict, path: str, body: dict, metodo: str = "POST", espera: int = 60) -> requests.Response:
    try:
        return requests.request(
            metodo,
            API + conf["repo"] + path,
            headers={
                "Authorization": "Bearer " + conf["key"],
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
            },
            json=body,
            timeout=(15, espera),
        )
    except requests.RequestException as e:
        raise NubeError("Se cortó la conexión con GitHub.") from e


def _crear(conf: dict, path: str, body: dict, espera: int = 60) -> str:
    r = _post(conf, path, body, espera=espera)
    if r.status_code == 401:
        raise NubeError("La clave de GitHub no vale o caducó.")
    if r.status_code != 201:
        raise NubeError(f"GitHub no aceptó el mazo (error {r.status_code}).")
    return r.json()["sha"]


def subir_mazo(conf: dict, mazo: str, info: dict) -> None:
    def blob(texto: str, espera: int) -> str:
        c = base64.b64encode(texto.encode("utf-8")).decode("ascii")
        return _crear(conf, "/git/blobs", {"content": c, "encoding": "base64"}, espera)

    archivos = [("mazo.json", blob(mazo, 600)), ("info.json", blob(json.dumps(info, ensure_ascii=False), 60))]
    tree = _crear(conf, "/git/trees", {"tree": [{"path": n, "mode": "100644", "type": "blob", "sha": h} for n, h in archivos]})
    commit = _crear(conf, "/git/commits", {"message": f"Mazo para el iPhone: {info['n']} tarjetas", "tree": tree, "parents": []})
    r = _post(conf, "/git/refs/heads/mazo", {"sha": commit, "force": True}, "PATCH")
    if r.status_code in (404, 422):
        r = _post(conf, "/git/refs", {"ref": "refs/heads/mazo", "sha": commit})
    if r.status_code not in (200, 201):
        raise NubeError(f"GitHub no aceptó el mazo (error {r.status_code}).")


# --- cuenta de tarjetas para el widget --------------------------------------
# Rama aparte («widget») con un solo commit y un solo archivo, pronostico.json.


def subir_pronostico(conf: dict, datos: dict, espera: int = 25) -> bool:
    """Deja la cuenta en la nube. False si otro equipo ya dejó una más nueva."""
    r = _get(conf, "/contents/pronostico.json?ref=widget", raw=True)
    if r is not None:
        try:
            otro = json.loads(r.content.decode("utf-8"))
            if (otro.get("dia_anki", ""), otro.get("ultimo_repaso", 0)) > (datos["dia_anki"], datos["ultimo_repaso"]):
                return False
        except (ValueError, AttributeError, TypeError):
            pass
    texto = json.dumps(datos, ensure_ascii=False, indent=1)
    tree = _crear(conf, "/git/trees", {"tree": [{"path": "pronostico.json", "mode": "100644", "type": "blob", "content": texto}]}, espera)
    commit = _crear(conf, "/git/commits", {"message": "Tarjetas para el widget", "tree": tree, "parents": []}, espera)
    r = _post(conf, "/git/refs/heads/widget", {"sha": commit, "force": True}, "PATCH", espera)
    if r.status_code in (404, 422):
        r = _post(conf, "/git/refs", {"ref": "refs/heads/widget", "sha": commit}, espera=espera)
    if r.status_code not in (200, 201):
        raise NubeError(f"GitHub no aceptó la cuenta del widget (error {r.status_code}).")
    return True
