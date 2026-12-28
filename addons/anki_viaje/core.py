"""Anki Viaje - núcleo sin interfaz (exportar tarjetas / aplicar repasos).

No importa aqt, así que se puede probar sin la aplicación de escritorio.
"""

from __future__ import annotations

import base64
import datetime
import json
import mimetypes
import os
import random
import re
import time
import uuid
from urllib.parse import unquote

from anki.collection import Collection, SearchNode
from anki.scheduler.v3 import CardAnswer
from anki.sound import SoundOrVideoTag

try:
    from . import nota
except ImportError:  # pruebas sin Anki
    import nota

FORMAT_DECK = "anki-viaje-mazo"
FORMAT_RESULTS = "anki-viaje-repasos"
VERSION = 1

RATINGS = {
    1: CardAnswer.AGAIN,
    2: CardAnswer.HARD,
    3: CardAnswer.GOOD,
    4: CardAnswer.EASY,
}

# Cola de la tarjeta en Anki
QUEUE_NEW, QUEUE_LRN, QUEUE_REV, QUEUE_DAY_LRN = 0, 1, 2, 3


class ViajeError(Exception):
    """Error con mensaje listo para mostrar al usuario."""


# ---------------------------------------------------------------------------
# Registro de exportaciones (para detectar conflictos y no importar dos veces)
# ---------------------------------------------------------------------------


def load_registry(path: str) -> dict:
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return {"exports": {}}


def save_registry(path: str, reg: dict) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # limpiar exportaciones de hace más de 30 días
    cutoff = time.time() * 1000 - 30 * 86400 * 1000
    reg["exports"] = {
        k: v for k, v in reg["exports"].items() if v.get("created", 0) >= cutoff
    }
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(reg, f)
    os.replace(tmp, path)


# ---------------------------------------------------------------------------
# Exportar
# ---------------------------------------------------------------------------


def _search(col: Collection, deck_name: str, *extra: str) -> list[int]:
    query = col.build_search_string(
        SearchNode(deck=deck_name), "-is:suspended", "-is:buried", *extra
    )
    return list(col.find_cards(query))


def _delay_secs(state) -> int | None:
    """Segundos hasta que la tarjeta vuelve HOY, o None si sale de la sesión."""
    if state.HasField("filtered"):
        f = state.filtered
        if f.HasField("rescheduling"):
            normal = f.rescheduling.original_state
        else:
            # vista previa de mazo filtrado: vuelve tras unos segundos
            secs = f.preview.scheduled_secs
            return secs if 0 < secs < 86400 else None
    else:
        normal = state.normal
    kind = normal.WhichOneof("kind")
    if kind == "learning":
        secs = normal.learning.scheduled_secs
    elif kind == "relearning":
        secs = normal.relearning.learning.scheduled_secs
    else:
        return None
    return secs if secs < 86400 else None


def _conf_steps(col: Collection, did: int, cache: dict) -> str:
    conf = col.decks.config_dict_for_deck_id(did)
    key = str(conf["id"])
    if key not in cache:
        cache[key] = {
            "learn": [float(x) for x in conf["new"]["delays"]],
            "relearn": [float(x) for x in conf["lapse"]["delays"]],
        }
    return key


_SRC_RE = re.compile(r"""(\bsrc\s*=\s*)(["'])(.*?)\2""", re.I | re.S)
_SRC_BARE_RE = re.compile(r"""(\bsrc\s*=\s*)([^\s"'>]+)""", re.I)
_URL_RE = re.compile(r"""(url\(\s*)(["']?)([^"')]+)\2(\s*\))""", re.I)
_AV_RE = re.compile(r"\[anki:play:([qa]):(\d+)\]")
_TYPE_RE = re.compile(r"\[\[type:[^\]]*\]\]")


class _MediaCollector:
    def __init__(self, media_dir: str, shrink=None):
        self.media_dir = media_dir
        self.shrink = shrink  # función opcional (bytes, mime) -> (bytes, mime)
        self.missing: set[str] = set()
        self.by_name: dict[str, str] = {}
        self.items: dict[str, dict] = {}
        self.total_bytes = 0

    def token(self, ref: str) -> str | None:
        name = unquote(ref.strip())
        if not name or "://" in name or name.startswith("data:"):
            return None
        name = os.path.basename(name)
        if name in self.by_name:
            return self.by_name[name]
        path = os.path.join(self.media_dir, name)
        if not os.path.isfile(path):
            self.missing.add(name)
            return None
        with open(path, "rb") as f:
            data = f.read()
        key = f"__AVM{len(self.items)}__"
        mime = mimetypes.guess_type(name)[0] or "application/octet-stream"
        if self.shrink and mime in ("image/png", "image/jpeg", "image/webp", "image/bmp"):
            try:
                data, mime = self.shrink(data, mime)
            except Exception:  # noqa: BLE001  (si falla, va la imagen original)
                pass
        self.items[key] = {
            "name": name,
            "mime": mime,
            "b64": base64.b64encode(data).decode("ascii"),
        }
        self.total_bytes += len(data)
        self.by_name[name] = key
        return key

    def rewrite(self, html: str) -> str:
        def rep_q(m):
            tok = self.token(m.group(3))
            return f"{m.group(1)}{m.group(2)}{tok}{m.group(2)}" if tok else m.group(0)

        def rep_bare(m):
            tok = self.token(m.group(2))
            return f'{m.group(1)}"{tok}"' if tok else m.group(0)

        def rep_url(m):
            tok = self.token(m.group(3))
            return f"{m.group(1)}{m.group(2)}{tok}{m.group(2)}{m.group(4)}" if tok else m.group(0)

        html = _SRC_RE.sub(rep_q, html)
        html = _SRC_BARE_RE.sub(rep_bare, html)
        html = _URL_RE.sub(rep_url, html)
        return html


def _av_to_html(html: str, side: str, tags, media: _MediaCollector) -> str:
    def rep(m):
        if m.group(1) != side and side == "q":
            return ""
        idx = int(m.group(2))
        lst = tags[m.group(1)]
        if idx >= len(lst):
            return ""
        tag = lst[idx]
        if isinstance(tag, SoundOrVideoTag):
            tok = media.token(tag.filename)
            if tok:
                return f'<audio controls preload="none" src="{tok}"></audio>'
        return ""

    return _AV_RE.sub(rep, html)


def _card_kind(card) -> str:
    if card.queue == QUEUE_NEW:
        return "new"
    if card.queue in (QUEUE_LRN, QUEUE_DAY_LRN):
        return "relearn" if card.type == 3 else "learn"
    return "review"


def count_candidates(col: Collection, deck_name: str, days_ahead: int) -> dict:
    """Cuántas tarjetas se exportarían (para mostrar antes de exportar)."""
    today = col.sched.today
    rev = _search(col, deck_name, "is:review", "-is:learn", f"prop:due<={days_ahead}")
    lrn = 0
    for cid in _search(col, deck_name, "is:learn"):
        c = col.get_card(cid)
        if c.queue == QUEUE_LRN or c.due <= today + days_ahead:
            lrn += 1
    new = len(_search(col, deck_name, "is:new"))
    return {"review": len(rev), "learn": lrn, "new_available": new}


def default_new_limit(col: Collection, deck_name: str) -> int:
    did = col.decks.id_for_name(deck_name)
    if not did:
        return 20
    conf = col.decks.config_dict_for_deck_id(did)
    return int(conf["new"].get("perDay", 20))


def asignatura(deck_name: str) -> str:
    """«MIR::06 Neumologia::…» -> «Neumologia» (igual que el Cronómetro MIR)."""
    p = deck_name.split("::")
    if p[0] == "MIR" and len(p) > 1:
        x = p[1].strip()
        return x.split(" ", 1)[1] if x[:2].isdigit() and " " in x else x
    return p[0]


def _grupo(deck_name: str) -> str:
    """Clave para estudiar por asignatura, una tras otra, en el orden de Anki."""
    return "::".join(deck_name.split("::")[:2])


def _find_node(node, did: int):
    if node.deck_id == did:
        return node
    for ch in node.children:
        r = _find_node(ch, did)
        if r:
            return r
    return None


def new_quotas(col: Collection, deck_name: str, days_ahead: int) -> dict[str, int]:
    """Nuevas por asignatura según los límites de Anki («Este mazo» incluido).

    Hoy = lo que aún queda hoy; cada día extra suma el límite diario del mazo.
    """
    did = col.decks.id_for_name(deck_name)
    if not did:
        return {}
    node = _find_node(col.sched.deck_due_tree(), did)
    if node is None:
        return {}
    children = list(node.children) or [node]
    out = {}
    for ch in children:
        full = col.decks.name(ch.deck_id)
        n = ch.new_count
        if days_ahead > 0:
            d = col.decks.get(ch.deck_id) or {}
            per = d.get("newLimit")
            if per is None:
                per = col.decks.config_dict_for_deck_id(ch.deck_id)["new"].get("perDay", 20)
            n += int(per) * days_ahead
        if n > 0:
            out[full] = n
    return out


def _pick_new(col: Collection, deck_name: str, days_ahead: int, limit: int) -> list:
    """Elige las nuevas respetando el reparto por asignatura."""
    if limit <= 0:
        return []
    pools = []
    for full, quota in new_quotas(col, deck_name, days_ahead).items():
        cards = [col.get_card(c) for c in _search(col, full, "is:new")]
        names = {c.did: col.decks.name(c.did) for c in cards}
        cards.sort(key=lambda c: (names[c.did], c.due, c.ord))
        if cards:
            pools.append((min(quota, len(cards)), cards))
    total = sum(q for q, _ in pools)
    if not total:
        return []
    limit = min(limit, total)
    # si se piden menos que la suma, se recortan todas en proporción
    raw = [limit * q / total for q, _ in pools]
    take = [int(x) for x in raw]
    for i in sorted(range(len(raw)), key=lambda i: take[i] - raw[i])[: limit - sum(take)]:
        take[i] += 1
    out = []
    for n, (_, cards) in zip(take, pools):
        out.extend(cards[:n])
    return out


def export_deck(
    col: Collection,
    deck_name: str,
    days_ahead: int,
    new_limit: int,
    progress=None,
    shrink=None,
) -> tuple[dict, dict]:
    """Devuelve (paquete para el iPhone, registro para el PC)."""
    today = col.sched.today
    media = _MediaCollector(col.media.dir(), shrink)
    conf_cache: dict = {}
    styles: dict[str, str] = {}

    # --- elegir tarjetas -------------------------------------------------
    rev_ids = _search(col, deck_name, "is:review", "-is:learn", f"prop:due<={days_ahead}")
    lrn_ids = []
    for cid in _search(col, deck_name, "is:learn"):
        c = col.get_card(cid)
        if c.queue == QUEUE_LRN or c.due <= today + days_ahead:
            lrn_ids.append(cid)
    new_cards = _pick_new(col, deck_name, days_ahead, new_limit)

    # reviews: más atrasadas primero, aleatorio dentro del mismo día
    rev_cards = [col.get_card(cid) for cid in rev_ids]
    random.shuffle(rev_cards)
    rev_cards.sort(key=lambda c: c.due)

    ordered = [col.get_card(cid) for cid in lrn_ids] + rev_cards + new_cards
    # por asignatura, una tras otra (sort estable: conserva el orden de dentro)
    deck_of = {c.id: col.decks.name(c.odid or c.did) for c in ordered}
    ordered.sort(key=lambda c: _grupo(deck_of[c.id]))
    if not ordered:
        raise ViajeError(
            "No hay tarjetas para exportar en ese mazo con esas opciones."
        )

    # --- renderizar -------------------------------------------------------
    out_cards = []
    expected = {}
    total = len(ordered)
    for i, card in enumerate(ordered):
        if progress and i % 25 == 0:
            progress(i, total)
        ro = card.render_output(reload=True, browser=False)
        tags = {"q": ro.question_av_tags, "a": ro.answer_av_tags}
        q = nota.quitar(_TYPE_RE.sub("", ro.question_text))
        a = nota.quitar(_TYPE_RE.sub("", ro.answer_text))
        q = _av_to_html(q, "q", tags, media)
        a = _av_to_html(a, "a", tags, media)
        q = media.rewrite(q)
        a = media.rewrite(a)
        ntid = str(card.note_type()["id"])
        if ntid not in styles:
            styles[ntid] = media.rewrite(ro.css)

        states = col._backend.get_scheduling_states(card.id)
        try:
            labels = list(col.sched.describe_next_states(states))
        except Exception:
            labels = ["", "", "", ""]
        delays = [
            _delay_secs(states.again),
            _delay_secs(states.hard),
            _delay_secs(states.good),
            _delay_secs(states.easy),
        ]
        conf_key = _conf_steps(col, card.odid or card.did, conf_cache)
        kind = _card_kind(card)
        cur_step = 0
        if kind in ("learn", "relearn"):
            steps = conf_cache[conf_key]["learn" if kind == "learn" else "relearn"]
            remaining = card.left % 1000
            cur_step = max(0, min(len(steps) - 1, len(steps) - remaining)) if steps else 0

        out_cards.append(
            {
                "cid": card.id,
                "kind": kind,
                "g": asignatura(deck_of[card.id]),
                "q": q,
                "a": a,
                "nt": ntid,
                "ord": card.ord,
                "labels": labels,
                "delays": delays,
                "conf": conf_key,
                "step": cur_step,
            }
        )
        aud = nota.leer(card.note())[0]
        if aud:
            out_cards[-1]["aud"] = aud
        expected[str(card.id)] = card.reps

    export_id = uuid.uuid4().hex[:12]
    created = int(time.time() * 1000)
    bundle = {
        "format": FORMAT_DECK,
        "version": VERSION,
        "export_id": export_id,
        "created": created,
        "deck": deck_name,
        "styles": styles,
        "confs": conf_cache,
        "media": media.items,
        "cards": out_cards,
    }
    record = {
        "created": created,
        "deck": deck_name,
        "count": len(out_cards),
        "expected_reps": expected,
        "applied": 0,
        "skipped": [],
        "crono": {},
        "missing_media": sorted(media.missing),
    }
    if progress:
        progress(total, total)
    return bundle, record


# ---------------------------------------------------------------------------
# Importar
# ---------------------------------------------------------------------------


def read_results(path: str) -> dict:
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except Exception as e:  # noqa: BLE001
        raise ViajeError(f"No pude leer el archivo: {e}") from e
    return parse_results(text)


def parse_results(text: str) -> dict:
    text = (text or "").strip()
    # WhatsApp a veces añade texto alrededor: quedarse con el bloque {...}
    a, b = text.find("{"), text.rfind("}")
    if a < 0 or b <= a:
        raise ViajeError("No encontré repasos de Anki Viaje en ese texto.")
    try:
        data = json.loads(text[a : b + 1])
    except Exception as e:  # noqa: BLE001
        raise ViajeError(
            f"El texto de repasos está incompleto o dañado ({e}). "
            "Cópialo de nuevo desde la app del iPhone."
        ) from e
    if not isinstance(data, dict):
        raise ViajeError("Ese archivo no es un archivo de repasos de Anki Viaje.")
    if data.get("format") == FORMAT_DECK:
        raise ViajeError(
            "Ese archivo es el MAZO que exportaste para el iPhone, no los repasos.\n"
            "En el iPhone pulsa «Enviar repasos al PC» y elige el archivo que empieza por «repasos_»."
        )
    if data.get("format") != FORMAT_RESULTS:
        raise ViajeError("Ese archivo no es un archivo de repasos de Anki Viaje.")
    if not isinstance(data.get("answers"), list):
        raise ViajeError("El archivo de repasos está incompleto.")
    return data


def pending_answers(results: dict, record: dict) -> list[dict]:
    return results["answers"][record.get("applied", 0):]


def ya_en_anki(col: Collection, answers: list[dict]) -> set:
    """Respuestas que esta colección ya tiene (las recogió este equipo u otro sincronizado).

    Al aplicarlas se guardan con su hora real, así que se reconocen por tarjeta y hora.
    """
    out = set()
    for a in answers:
        cid, at = int(a["cid"]), int(a.get("at", 0) or 0)
        if at and col.db.scalar("select 1 from revlog where id = ? and cid = ?", at, cid):
            out.add((cid, at))
    return out


def registro_para_nube(record: dict) -> dict:
    """Lo que otro equipo necesita para recoger los repasos de este mazo."""
    return {k: record[k] for k in ("created", "deck", "count", "expected_reps")}


def registro_de_nube(reg: dict | None) -> dict | None:
    if not isinstance(reg, dict) or not isinstance(reg.get("expected_reps"), dict):
        return None
    return {
        "created": int(reg.get("created", 0)),
        "deck": reg.get("deck", "MIR"),
        "count": int(reg.get("count", len(reg["expected_reps"]))),
        "expected_reps": dict(reg["expected_reps"]),
        "applied": 0,
        "skipped": [],
        "crono": {},
        "missing_media": [],
    }


def dar_por_hechas(results: dict, record: dict, hechas: set) -> bool:
    """Si TODO lo pendiente ya está en Anki, pone el registro al día sin aplicar nada."""
    todo = pending_answers(results, record)
    if any((int(a["cid"]), int(a.get("at", 0) or 0)) not in hechas for a in todo):
        return False
    exp = record["expected_reps"]
    for a in todo:
        if str(a["cid"]) in exp:
            exp[str(a["cid"])] += 1
    record["applied"] = max(record.get("applied", 0), len(results["answers"]))
    return True


def apply_results(col: Collection, results: dict, record: dict, progress=None) -> dict:
    """Aplica las respuestas con el planificador de Anki (FSRS/SM-2).

    Modifica `record` (applied, expected_reps, skipped). Devuelve un resumen.
    """
    expected = record["expected_reps"]
    skipped = set(record.get("skipped", []))
    start = record.get("applied", 0)
    answers = results["answers"]
    todo = answers[start:]
    now_ms = int(time.time() * 1000)
    summary = {
        "applied": 0,
        "conflict_cards": 0,
        "missing_cards": 0,
        "skipped_answers": 0,
        "by_rating": {1: 0, 2: 0, 3: 0, 4: 0},
    }
    newly_skipped_conflict = set()
    newly_missing = set()
    hechas = ya_en_anki(col, todo)

    # si acabas de repasar en el PC, Anki guarda la cola de ese mazo y rechaza
    # respuestas de otras tarjetas («not at top of queue»): guardar una tarjeta
    # sin cambios la vacía
    for ans in todo:
        try:
            col.update_card(col.get_card(int(ans["cid"])))
            break
        except Exception:  # noqa: BLE001
            continue

    for i, ans in enumerate(todo):
        if progress and i % 20 == 0:
            progress(i, len(todo))
        # avance guardado respuesta a respuesta: si algo falla a mitad,
        # reintentar no repite lo ya aplicado
        record["applied"] = start + i
        record["skipped"] = sorted(skipped)
        cid = int(ans["cid"])
        key = str(cid)
        ease = int(ans["ease"])
        if key in skipped or key not in expected or ease not in RATINGS:
            summary["skipped_answers"] += 1
            continue
        if (cid, int(ans.get("at", 0) or 0)) in hechas:
            # ya la aplicó otro equipo (o este, antes de un corte): nunca dos veces
            expected[key] += 1
            continue
        try:
            card = col.get_card(cid)
        except Exception:  # noqa: BLE001
            skipped.add(key)
            newly_missing.add(key)
            summary["skipped_answers"] += 1
            continue
        if card.reps != expected[key] or card.queue < 0:
            # repasada/suspendida en el PC mientras estaba en el iPhone
            skipped.add(key)
            newly_skipped_conflict.add(key)
            summary["skipped_answers"] += 1
            continue

        states = col._backend.get_scheduling_states(cid)
        card.timer_started = time.time()
        answer = col.sched.build_answer(card=card, states=states, rating=RATINGS[ease])
        ms = int(ans.get("ms", 0) or 0)
        answer.milliseconds_taken = max(0, min(ms, card.time_limit() or ms))
        # fecha real del repaso (para tus estadísticas), solo si es razonable
        at = int(ans.get("at", 0) or 0)
        last = col.db.scalar("select max(id) from revlog where cid = ?", cid) or 0
        if now_ms - 7 * 86400 * 1000 < at < now_ms and at > last + 1000:
            answer.answered_at_millis = at
        col.sched.answer_card(answer)
        card.load()
        expected[key] = card.reps
        summary["applied"] += 1
        summary["by_rating"][ease] += 1

    record["applied"] = max(start, len(answers))
    record["skipped"] = sorted(skipped)
    summary["conflict_cards"] = len(newly_skipped_conflict)
    summary["missing_cards"] = len(newly_missing)
    if progress:
        progress(len(todo), len(todo))
    return summary


# ---------------------------------------------------------------------------
# Tiempos del viaje -> Temporizador MIR y Cronómetro MIR
# ---------------------------------------------------------------------------


def _dia_anki(ms: int) -> str:
    # el día de Anki cambia a las 4:00
    t = datetime.datetime.fromtimestamp(ms / 1000) - datetime.timedelta(hours=4)
    return t.strftime("%Y-%m-%d")


def merge_temporizador(data: dict, answers: list[dict], limite: int = 25, tope: int = 120) -> int:
    """Suma respuestas del iPhone a estadisticas.json (mismo formato). Devuelve cuántas."""
    n = 0
    for a in answers:
        if not a.get("at"):
            continue
        el = min(int(a.get("ms", 0) or 0) / 1000, tope)
        d = data.setdefault(_dia_anki(int(a["at"])), {})
        d["n"] = d.get("n", 0) + 1
        d["t"] = round(d.get("t", 0) + el, 1)
        if el > limite:
            d["over"] = d.get("over", 0) + 1
        if a.get("nw"):
            d["nuevas"] = d.get("nuevas", 0) + 1
            d["t_nuevas"] = round(d.get("t_nuevas", 0) + el, 1)
        elif el > limite:
            d["over_repasos"] = d.get("over_repasos", 0) + 1
        if int(a["ease"]) == 1:
            d["otra_vez"] = d.get("otra_vez", 0) + 1
        d["viaje"] = d.get("viaje", 0) + 1
        n += 1
    return n


def merge_cronometro(data: dict, results: dict, record: dict) -> float:
    """Suma a cronometro.json SOLO lo nuevo desde la última importación. Devuelve segundos."""
    seen = record.setdefault("crono", {})
    added = 0.0
    for day, c in (results.get("crono") or {}).items():
        old = seen.get(day, {})
        d = data.setdefault(day, {})
        d.setdefault("total_s", 0.0)
        d.setdefault("asignaturas", {})
        d.setdefault("tramos", [])
        delta = max(0.0, float(c.get("total_s", 0)) - float(old.get("total_s", 0)))
        d["total_s"] += delta
        added += delta
        for k, v in (c.get("asignaturas") or {}).items():
            dv = max(0.0, float(v) - float((old.get("asignaturas") or {}).get(k, 0)))
            d["asignaturas"][k] = d["asignaturas"].get(k, 0.0) + dv
        for k in ("pausas_inactividad", "avisos_descanso", "tarjetas"):
            d[k] = d.get(k, 0) + max(0, int(c.get(k, 0)) - int(old.get(k, 0)))
        for i, t in enumerate(c.get("tramos") or []):
            tid = f"{results.get('export_id')}-{i}"
            nuevo = {"inicio": t["inicio"], "fin": t["fin"], "s": t["s"], "viaje": tid}
            for j, x in enumerate(d["tramos"]):
                if x.get("viaje") == tid:
                    d["tramos"][j] = nuevo
                    break
            else:
                d["tramos"].append(nuevo)
        seen[day] = c
    return added


# ---------------------------------------------------------------------------
# Notas de auditoría escritas en el iPhone
# ---------------------------------------------------------------------------


def pending_notas(results: dict, record: dict) -> list[dict]:
    hechas = record.get("notas", {})
    return [n for n in results.get("notas") or [] if hechas.get(str(n["cid"])) != n["at"]]


def notas_ya_en_anki(col: Collection, results: dict, record: dict) -> None:
    """Da por guardadas las notas que ya están, con el mismo texto, en la tarjeta."""
    for x in pending_notas(results, record):
        try:
            if nota.leer(col.get_card(int(x["cid"])).note())[0] == (x["t"] or "").strip():
                record.setdefault("notas", {})[str(x["cid"])] = x["at"]
        except Exception:  # noqa: BLE001
            continue


def apply_notas(col: Collection, results: dict, record: dict) -> int:
    hechas = record.setdefault("notas", {})
    n = 0
    for x in pending_notas(results, record):
        try:
            note = col.get_card(int(x["cid"])).note()
        except Exception:  # noqa: BLE001
            continue
        fecha = datetime.date.fromtimestamp(x["at"] / 1000).isoformat()
        nota.poner(note, x["t"], fecha)
        col.update_note(note)
        hechas[str(x["cid"])] = x["at"]
        n += 1
    return n
