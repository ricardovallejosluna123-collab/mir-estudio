"""Cuántas tarjetas tocan hoy y los próximos días (para el widget «Mi día MIR»).

Solo cuenta: no cambia nada de la colección. No importa aqt, así que se puede
probar sin la aplicación de escritorio.
"""

from __future__ import annotations

import datetime

try:
    from . import core
except ImportError:  # pruebas sin Anki
    import core

DIAS = 8


def _nuevas_futuras(col, deck: str, did: int, gastadas: dict) -> int:
    """Nuevas de mañana: límite diario de cada asignatura, sin pasar de las que quedan ni del límite del mazo."""
    def limite(d: int) -> int:
        n = (col.decks.get(d) or {}).get("newLimit")
        return int(n if n is not None else col.decks.config_dict_for_deck_id(d)["new"].get("perDay", 20))

    total = 0
    for _nombre, hijo in col.decks.children(did):
        if col.decks.name(hijo).count("::") != deck.count("::") + 1:
            continue
        ids = ",".join(str(i) for i in col.decks.deck_and_child_ids(hijo))
        # las que aún quedan por ver hoy ya no estarán mañana si termina el día
        quedan = col.db.scalar(f"select count() from cards where did in ({ids}) and type=0 and queue in (0,-2,-3)")
        total += min(limite(hijo), max(0, quedan - gastadas.get(hijo, 0)))
    return min(total, limite(did))


def contar(col, deck: str = "MIR") -> dict | None:
    did = col.decks.id_for_name(deck)
    if not did:
        return None
    hoy, corte = col.sched.today, col.sched.day_cutoff
    ids = ",".join(str(i) for i in col.decks.deck_and_child_ids(did))
    en = f"(did in ({ids}) or odid in ({ids}))"
    venc = "(case when odue != 0 and odid != 0 then odue else due end)"

    # --- hoy: lo que queda + lo ya hecho = con lo que empezó el día
    quedan = set(col.db.list(
        f"select id from cards where {en} and (queue = 1 or (queue in (2,3) and {venc} <= {hoy}))"))
    ini = (corte - 86400) * 1000
    hechas = set(col.db.list(
        f"select distinct r.cid from revlog r join cards c on c.id=r.cid where r.id >= {ini} and r.type in (0,1,2) "
        f"and (c.did in ({ids}) or c.odid in ({ids}))"))
    estrenadas = {c for c in hechas if not col.db.scalar(
        "select 1 from revlog where cid=? and id<? and type in (0,1,2) limit 1", c, ini)}
    nodo = core._find_node(col.sched.deck_due_tree(), did)
    pendientes = {h.deck_id: h.new_count for h in nodo.children} if nodo else {}
    nuevas_quedan = nodo.new_count if nodo else 0

    # --- mañana y después (las enterradas de hoy vuelven mañana)
    por_dia = dict(col.db.all(
        f"select max({venc}, {hoy}), count() from cards where {en} and queue in (2,3,-2,-3) and type in (1,2,3) "
        f"and {venc} < 1000000 group by 1"))
    aprendiendo = col.db.scalar(
        f"select count() from cards where {en} and (queue = 1 or (queue in (-2,-3) and type in (1,3) and {venc} >= 1000000))")
    base = datetime.datetime.fromtimestamp(corte - 86400).date()
    nuevas = _nuevas_futuras(col, deck, did, pendientes)
    dias = [{"dia": base.isoformat(), "repasos": len((quedan | hechas) - estrenadas), "nuevas": len(estrenadas) + nuevas_quedan}]
    for k in range(1, DIAS):
        n = por_dia.get(hoy + k, 0)
        if k == 1:
            n += por_dia.get(hoy, 0) + aprendiendo
        dias.append({"dia": (base + datetime.timedelta(days=k)).isoformat(), "repasos": n, "nuevas": nuevas})
    return {
        "formato": "mir-pronostico",
        "dia_anki": base.isoformat(),
        "quedan_hoy": len(quedan) + nuevas_quedan,
        "ultimo_repaso": col.db.scalar("select max(id) from revlog") or 0,
        "dias": dias,
    }
