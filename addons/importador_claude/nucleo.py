# -*- coding: utf-8 -*-
"""Núcleo del importador (sin interfaz, se puede probar aparte)."""
import os, re, shutil
from anki.collection import ImportCsvRequest
import anki.import_export_pb2 as ie

SUSPENDER = ('fusionada_suspender', 'suspender_claude')
IMG = re.compile(r'<img[^>]+?src="+([^"]+)"', re.I)   # «"+»: en los archivos con comillas dobladas pone src=""foto.png""


def imagenes_de(path):
    with open(path, encoding='utf-8') as f:
        return sorted(set(IMG.findall(f.read())))


def preparar_imagenes(col, path, media_dir):
    """Copia a collection.media las imágenes que pide el archivo y aún no están. Devuelve (copiadas, faltan)."""
    copiadas, faltan = [], []
    for name in imagenes_de(path):
        if col.media.have(name):
            continue
        src = os.path.join(media_dir, name)
        if os.path.exists(src):
            with open(src, 'rb') as f:
                col.media.write_data(name, f.read())
            copiadas.append(name)
        else:
            faltan.append(name)
    return copiadas, faltan


def importar(col, path):
    md = col.get_csv_metadata(path=path, delimiter=None)
    md.dupe_resolution = ie.CsvMetadata.DupeResolution.UPDATE   # mismo identificador → se actualiza (conserva el progreso)
    res = col.import_csv(ImportCsvRequest(path=path, metadata=md))
    L = res.log
    return res, dict(nuevas=len(L.new), actualizadas=len(L.updated), duplicadas=len(L.duplicate),
                     conflictos=len(L.conflicting), sin_tipo=len(L.missing_notetype), sin_mazo=len(L.missing_deck),
                     primer_campo_vacio=len(L.empty_first_field))


def suspender_marcadas(col):
    q = '(' + ' OR '.join('tag:%s' % t for t in SUSPENDER) + ') -is:suspended'
    cids = col.find_cards(q)
    if cids:
        col.sched.suspend_cards(cids)
    return len(cids)


def unificar_mazos(col, raiz='MIR'):
    """Si Ricardo numeró sus mazos («MIR::03 Cardiologia») y un archivo trae el nombre sin número
    («MIR::Cardiologia::…»), mueve esas tarjetas a la rama numerada (misma subcarpeta) y borra los
    mazos sin número que queden vacíos. Devuelve (tarjetas_movidas, mazos_borrados)."""
    names = {d.name: d.id for d in col.decks.all_names_and_ids()}
    mapa = {}
    for n in names:
        p = n.split('::')
        if len(p) == 2 and p[0] == raiz and re.match(r'^\d+\s+\S', p[1]):
            mapa[re.sub(r'^\d+\s+', '', p[1])] = p[1]
    movidas, origen = 0, []
    for n, did in sorted(names.items(), key=lambda x: -x[0].count('::')):
        p = n.split('::')
        if len(p) >= 2 and p[0] == raiz and p[1] in mapa:
            dest = '::'.join([raiz, mapa[p[1]]] + p[2:])
            cids = col.db.list('select id from cards where did=?', did)
            if cids:
                col.set_deck(cids, col.decks.id(dest))
                movidas += len(cids)
            origen.append((n, did))
    borrados = 0
    for n, did in sorted(origen, key=lambda x: -x[0].count('::')):
        if col.decks.get(did, default=False) is None:
            continue
        if col.db.scalar('select count() from cards where did=? or odid=?', did, did) == 0 and not col.decks.children(did):
            col.decks.remove([did])
            borrados += 1
    return movidas, borrados


MAZO_REPESCA = 'Repesca de fallos'


def repesca(col, busca):
    """Mazo TEMPORAL (filtrado, con «reprogramar») con los fallos que diga la búsqueda. Cada tarjeta vuelve sola a su
    tema al acertarla. Si ya existía, se vacía y se rellena. Devuelve (id del mazo, nº de tarjetas)."""
    from anki.scheduler import FilteredDeckForUpdate  # noqa: F401  (solo para comprobar la versión)
    did = next((d.id for d in col.decks.all_names_and_ids() if d.name == MAZO_REPESCA), 0)
    if did and not col.decks.is_filtered(did):
        raise Exception('Ya hay un mazo normal que se llama «%s»' % MAZO_REPESCA)
    if did:
        col.sched.empty_filtered_deck(did)
    n = len(col.find_cards('(%s) -is:suspended -is:buried' % busca))
    if not n:
        if did:
            col.decks.remove([did])
        return 0, 0
    fd = col.sched.get_or_create_filtered_deck(did)
    fd.name = MAZO_REPESCA
    fd.config.reschedule = True
    del fd.config.search_terms[:]
    fd.config.search_terms.add(search='(%s)' % busca, limit=60, order=1)   # 1 = al azar
    did = col.sched.add_or_update_filtered_deck(fd).id
    return did, col.db.scalar('select count() from cards where did=?', did)
