"""Anki Viaje - núcleo sin interfaz (exportar tarjetas / aplicar repasos).

No importa aqt, así que se puede probar sin la aplicación de escritorio.
"""

from __future__ import annotations

import base64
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
    def __init__(self, media_dir: str):
        self.media_dir = media_dir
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
            return None
        with open(path, "rb") as f:
            data = f.read()
        key = f"__AVM{len(self.items)}__"
        mime = mimetypes.guess_type(name)[0] or "application/octet-stream"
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


def export_deck(
    col: Collection,
    deck_name: str,
    days_ahead: int,
    new_limit: int,
    progress=None,
) -> tuple[dict, dict]:
    """Devuelve (paquete para el iPhone, registro para el PC)."""
    today = col.sched.today
    media = _MediaCollector(col.media.dir())
    conf_cache: dict = {}
    styles: dict[str, str] = {}

    # --- elegir tarjetas -------------------------------------------------
    rev_ids = _search(col, deck_name, "is:review", "-is:learn", f"prop:due<={days_ahead}")
    lrn_ids = []
    for cid in _search(col, deck_name, "is:learn"):
        c = col.get_card(cid)
        if c.queue == QUEUE_LRN or c.due <= today + days_ahead:
            lrn_ids.append(cid)
    new_ids: list[int] = []
    if new_limit > 0:
        cands = [col.get_card(cid) for cid in _search(col, deck_name, "is:new")]
        deck_names = {d.id: d.name for d in col.decks.all_names_and_ids()}
        cands.sort(key=lambda c: (deck_names.get(c.did, ""), c.due, c.ord))
        new_ids = [c.id for c in cands[:new_limit]]

    # reviews: más atrasadas primero, aleatorio dentro del mismo día
    rev_cards = [col.get_card(cid) for cid in rev_ids]
    random.shuffle(rev_cards)
    rev_cards.sort(key=lambda c: c.due)

    ordered = [col.get_card(cid) for cid in lrn_ids] + rev_cards + [
        col.get_card(cid) for cid in new_ids
    ]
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
        q = _TYPE_RE.sub("", ro.question_text)
        a = _TYPE_RE.sub("", ro.answer_text)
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

    record["applied"] = len(answers)
    record["skipped"] = sorted(skipped)
    summary["conflict_cards"] = len(newly_skipped_conflict)
    summary["missing_cards"] = len(newly_missing)
    if progress:
        progress(len(todo), len(todo))
    return summary
