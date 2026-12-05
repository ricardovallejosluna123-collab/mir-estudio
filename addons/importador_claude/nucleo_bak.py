# -*- coding: utf-8 -*-
"""Núcleo del importador (sin interfaz, se puede probar aparte)."""
import os, re, shutil
from anki.collection import ImportCsvRequest
import anki.import_export_pb2 as ie

SUSPENDER = ('fusionada_suspender', 'suspender_claude')
IMG = re.compile(r'<img[^>]+src="([^"]+)"', re.I)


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
