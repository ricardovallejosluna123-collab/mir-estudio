# -*- coding: utf-8 -*-
"""Cuenta atrás del día. quedan + hechas = total de hoy.
Una tarjeta solo se descuenta cuando ya no te vuelve a salir hoy: si la fallas, sigue contando hasta que la aciertas."""


def _nodo(n, did):
    if n.deck_id == did:
        return n
    for h in n.children:
        x = _nodo(h, did)
        if x is not None:
            return x
    return None


def asignatura(nombre, raiz):
    """«MIR::03 Cardiologia::(Top 01) T4…» → «MIR::03 Cardiologia». Fuera de MIR: el mazo de arriba."""
    p = nombre.split("::")
    return "::".join(p[:2]) if p[0] == raiz else p[0]


def bonito(nombre):
    x = nombre.split("::")[-1]
    p = x.split(" ", 1)
    return p[1] if len(p) == 2 and p[0].isdigit() else x


def cuenta(col, did, arbol=None):
    """(quedan, hechas) de ese mazo y sus submazos, hoy"""
    n = _nodo(arbol or col.sched.deck_due_tree(), did)
    ids = ",".join(str(int(i)) for i in col.decks.deck_and_child_ids(did))
    hoy, ini = col.sched.today, (col.sched.day_cutoff - 86400) * 1000
    # en aprendizaje: todas las que vuelven hoy, aunque aún no les toque (Anki solo enseña las de los próximos minutos)
    apr = col.db.scalar("select count() from cards where did in (%s) and (queue=1 or (queue=3 and due<=?))" % ids, hoy) or 0
    quedan = apr + ((n.new_count + n.review_count) if n is not None else 0)
    hechas = col.db.scalar(
        "select count() from cards where (did in (%s) or odid in (%s)) and id in (select cid from revlog where id>=? and ease>0) "
        "and not (queue in (0,1) or (queue in (2,3) and due<=?))" % (ids, ids), ini, hoy) or 0
    return quedan, hechas


def resumen(col, raiz):
    """{'nombre','quedan','hechas','total_quedan','total_hechas'}; los totales son None si no existe el mazo raíz"""
    arbol = col.sched.deck_due_tree()
    r = col.decks.id_for_name(raiz)
    tq, th = cuenta(col, r, arbol) if r else (None, None)
    nom = asignatura(col.decks.name(col.decks.get_current_id()), raiz)
    d = col.decks.id_for_name(nom)
    q, h = cuenta(col, d, arbol)
    return {"nombre": bonito(nom), "quedan": q, "hechas": h, "total_quedan": tq, "total_hechas": th, "es_total": nom == raiz}


def respuestas(col, desde):
    """Respuestas desde ese momento, leídas del historial de Anki: si retrocedes, Anki borra esa respuesta y aquí también baja"""
    return col.db.scalar("select count() from revlog where id>=? and ease>0", int(desde * 1000)) or 0
