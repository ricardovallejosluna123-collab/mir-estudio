"""Nota de auditoría: lo que Ricardo quiere cambiar de una tarjeta, guardado EN la tarjeta.

Va como bloque oculto al final del último campo + etiqueta auditoria::pendiente, así que se
sincroniza por AnkiWeb y no se ve al estudiar. Al corregir la tarjeta se reescribe el campo y
el bloque desaparece. (Copia idéntica en anki_viaje y auditoria_mir.)
"""
import datetime
import html
import re

TAG = "auditoria::pendiente"
_RE = re.compile(
    r'<div class="auditoria-mir" data-fecha="([^"]*)" style="display:none">(.*?)</div>', re.S
)


def leer(note) -> tuple[str, str]:
    """(texto, fecha) de la nota pendiente, o ("", "")."""
    for f in note.fields:
        m = _RE.search(f)
        if m:
            return html.unescape(m.group(2).replace("<br>", "\n")), m.group(1)
    return "", ""


def quitar(texto_html: str) -> str:
    return _RE.sub("", texto_html)


def poner(note, texto: str, fecha: str = "") -> None:
    """Escribe, cambia o (si va vacía) borra la nota. No guarda: usar col.update_note."""
    texto = (texto or "").strip()
    for i, f in enumerate(note.fields):
        note.fields[i] = quitar(f)
    if texto:
        fecha = fecha or datetime.date.today().isoformat()
        cuerpo = html.escape(texto, quote=False).replace("\n", "<br>")
        note.fields[-1] += (
            f'<div class="auditoria-mir" data-fecha="{fecha}" style="display:none">{cuerpo}</div>'
        )
        note.add_tag(TAG)
    else:
        note.remove_tag(TAG)
