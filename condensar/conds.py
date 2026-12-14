# -*- coding: utf-8 -*-
# Ayudas comunes para condensar DM y OR (14 dic). Usa lib2 (formato actual) y añade «Conceptos de esta tarjeta».
import sys, os, json, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'herramientas'))
import lib2
from lib2 import cards, save

SIG_STYLE = lib2.SIG
CONC = 'font-size:0.85em;color:#555;border-top:1px dashed #ccc;margin-top:8px;padding-top:4px'


def _conc(conc):
    if not conc:
        return ''
    return '<div style="%s">📘 <b>Conceptos de esta tarjeta</b>' % CONC + ''.join(
        '<div>• %s</div>' % lib2.esc(x) for x in conc) + '</div>'


def k(deck, tag, front, short, bullets=(), conc=(), **kw):
    """Tarjeta c2 + recuadro de conceptos (antes de las siglas)."""
    lib2.c2(deck, tag, front, short, bullets, **kw)
    _ins(conc)


def kc(deck, tag, front, opts, ans, why, conc=(), **kw):
    """Caso A-D (case) + conceptos."""
    lib2.case(deck, tag, front, opts, ans, why, **kw)
    _ins(conc)


def _ins(conc):
    if not conc:
        return
    f, b, t, d = cards[-1]
    block = _conc(conc)
    sig = '<div style="%s">Siglas:' % SIG_STYLE
    txt = ' '.join(conc)
    have = b.split(sig)[1] if sig in b else ''
    extra = []
    for kk, v in lib2.AUTO.items():
        if re.search(r'(?<![A-Za-zÁÉÍÓÚÑ0-9])' + re.escape(kk) + r'(?![A-Za-zÁÉÍÓÚÑ0-9])', txt) and '<b>%s</b>' % kk not in have:
            extra.append('<b>%s</b> = %s' % (kk, v))
    if sig in b:
        b = b.replace(sig, block + sig, 1)
        if extra:
            b = b[:-len('</div></div>')] + ' · ' + ' · '.join(extra) + '</div></div>'
    else:
        b = b[:-len('</div>')] + block + ('<div style="%s">Siglas: %s</div>' % (SIG_STYLE, ' · '.join(extra)) if extra else '') + '</div>'
    assert '\t' not in b and '\n' not in b
    cards[-1] = (f, b, t, d)


def check(old_json_key, out_json, media_note=''):
    """Revisión: todas las imágenes de las viejas están en las nuevas; siglas sin definir."""
    d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'DM_OR_sin_ver.json'), encoding='utf-8'))
    old = d[old_json_key]
    old_imgs = sorted({i for c in old for i in c['imgs']})
    new_imgs = sorted(set(re.findall(r'src="([^"]+)"', ' '.join(c[0] + c[1] for c in cards))))
    faltan = [i for i in old_imgs if i not in new_imgs]
    print('viejas %d → nuevas %d (%.0f %%); imágenes viejas %d, nuevas %d; faltan: %s' % (
        len(old), len(cards), 100.0 * len(cards) / len(old), len(old_imgs), len(new_imgs), faltan))
    # siglas en mayúsculas (2-6 letras) que no aparecen definidas en la tarjeta
    sospechosas = {}
    for f, b, t, dk in cards:
        txt = re.sub('<[^>]+>', ' ', f + ' ' + b.split('Siglas:')[0])
        sig = b.split('Siglas:')[1] if 'Siglas:' in b else ''
        for s in set(re.findall(r'(?<![A-Za-zÁÉÍÓÚÑ])([A-ZÁÉÍÓÚ]{2,6}\d?)(?![A-Za-zÁÉÍÓÚÑ])', txt)):
            if s in ('MIR', 'AMIR', 'DM', 'II', 'III', 'IV', 'VI', 'VII', 'VIII', 'IX', 'XI', 'NO', 'SÍ', 'Y', 'O') and s != 'DM':
                continue
            STOP = {'MIR','AMIR','II','III','IV','VI','IX','DE','LA','LAS','LOS','SIN','CON','MÁS','MUY','SÍ','NO','Y','O','EN','EL','DEL','AL','UN','UNA','POR','QUE','SOLO','PIEL','DÍA','MAL','VÍA','ZINC','OJOS','AZUL','BEAU','RARA','NOVO','LUZ','ROSA','HEM','SECA','FRÍA','ACRO','SINE','ORAL','VÍAS','ALTA','DEDO','OIDO','OÍDO','CAE','NIÑO','NIÑA','BAJA','ALTO','BAJO','CARA','BOCA','OJO','DOS','TRES','CADA','PERO','NADA','TODO','TODA','UNO','PUS','LADO','UÑAS','PELO','PIES','MANO','ASMA','SUDOR','FIJO','LEVE','LEVES','VIVA','TIPO','RIÑÓN','HUESO','AGUA','SOL','MAPA','TOS','DOLOR','GRAVE','FASE','NUCA','BIEN','ÚNICO','ÚNICA'}
            if len(s) > 4 or s in STOP:
                continue
            if not re.search(r'<b>%s</b>' % re.escape(s), sig):
                sospechosas.setdefault(s, 0)
                sospechosas[s] += 1
    print('siglas sin definir (revisar):', sospechosas)
    save(out_json)
    return faltan
