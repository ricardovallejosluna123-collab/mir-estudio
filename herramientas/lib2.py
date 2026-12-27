# -*- coding: utf-8 -*-
# Formato NUEVO de tarjetas (aprobado 2 dic 2026):
# respuesta corta en negrita arriba, como máximo 3 viñetas, 1 línea extra (pista/detección/mnemotecnia/trampa),
# «Recuerda» si el concepto es de otro tema, siglas en una línea pequeña al final.
import json, re
cards = []
AUTO = {}   # siglas que se añaden solas si aparecen y no están definidas (cada script rellena las suyas)
BOX = 'font-weight:bold;font-size:1.05em;background:#f4f9d8;border-left:5px solid #a6c000;padding:6px 10px;border-radius:4px;color:#141614'
SIG = 'font-size:0.8em;color:#777;border-top:1px dashed #ccc;margin-top:8px;padding-top:4px'

def esc(s):
    return re.sub(r'<(?=[\s\d=])', '&lt;', s)


_LAB = r'[A-ZÁÉÍÓÚÑÜ0-9«(¿][^:;.·]{0,48}:\s'
def items(t, frases=True):
    """Parte un texto «de corrido» en puntos clave (uno debajo del otro), pedido el 2 dic:
    1) numeración «1) 2)», 2) varias etiquetas «X: …» separadas por . ; o ·"""
    t = t.strip()
    if len(re.findall(r'(?:^|\s)\d\)\s', t)) >= 2:
        parts = re.split(r'\s+(?=\d\)\s)', t)
        return [x.strip() for x in parts if x.strip()]
    parts = re.split(r'(?<=[.;·])\s+(?=' + _LAB + ')', t)
    parts = [re.sub(r'\s*·$', '', x.strip()).rstrip(';').strip() for x in parts if x.strip()]
    if len(parts) >= 2 and sum(1 for x in parts if re.match(_LAB, x)) >= 2:
        return parts
    if frases and len(t) > 110:
        ss = re.split(r'(?<=[a-záéíóúñA-ZÁÉÍÓÚÑ)»%])[.;]\s+(?=[A-ZÁÉÍÓÚÑ«¿(])', t)
        ss = [x.strip() for x in ss if x.strip()]
        if len(ss) >= 2:
            return ss
    return [t]

def c2(deck, tag, front, short, bullets=(), img=(), pista=None, det=None, mnemo=None, trampa=None, recuerda=None, siglas=(), fimg=()):
    f = esc(front)
    for i in fimg:
        f += '<br><img src="%s">' % i
    it = items(short)
    if len(it) > 1:
        inner = ''.join('<div style="margin:2px 0">• %s</div>' % esc(x) for x in it)
    else:
        inner = esc(short)
    b = '<div style="text-align:left"><div style="%s">%s</div>' % (BOX, inner)
    if bullets:
        bl = [y for x in bullets for y in items(x, frases=False)]
        b += '<ul style="margin:8px 0 4px 18px;padding:0">' + ''.join('<li>%s</li>' % esc(x) for x in bl) + '</ul>'
    if img:
        b += '<div style="text-align:center">' + ''.join('<img src="%s" style="max-width:%d%%;margin:4px">' % (i, 96 if len(img) == 1 else 48) for i in img) + '</div>'
    for ico, lab, val in (('🔑', 'Pista del examen', pista), ('⚡', 'Detección rápida', det), ('🧠', 'Mnemotecnia', mnemo), ('⚠️', 'Trampa', trampa)):
        if val:
            b += '<div style="margin-top:6px">%s <b>%s:</b> %s</div>' % (ico, lab, esc(val))
    if recuerda:
        b += '<div style="margin-top:6px">🔁 <b>Recuerda:</b> %s</div>' % esc(recuerda)
    siglas = list(siglas)
    txt = re.sub('<[^>]+>', ' ', f + ' ' + ' '.join(esc(str(x)) for x in (short,) + tuple(bullets) + (pista, det, mnemo, trampa, recuerda) if x))
    defined = ' '.join(k for k, v in siglas)
    for k, v in AUTO.items():
        if re.search(r'(?<![A-Za-zÁÉÍÓÚÑ0-9])' + re.escape(k) + r'(?![A-Za-zÁÉÍÓÚÑ0-9])', txt) and not re.search(r'(?<![A-Za-z])' + re.escape(k) + r'(?![A-Za-z])', defined):
            siglas.append((k, v)); defined += ' ' + k
    if siglas:
        b += '<div style="%s">Siglas: %s</div>' % (SIG, ' · '.join('<b>%s</b> = %s' % (k, v) for k, v in siglas))
    b += '</div>'
    for s in (f, b):
        assert '\t' not in s and '\n' not in s, s[:80]
    cards.append((f, b, tag + ' formato_nuevo', deck))

def case(deck, tag, front, opts, ans, why, img=(), fimg=(), pista=None, recuerda=None, siglas=()):
    fr = front + '<br>' + '<br>'.join(opts)
    c2(deck, tag, fr, ans, bullets=why, img=img, fimg=fimg, pista=pista, recuerda=recuerda, siglas=siglas)

def save(name):
    json.dump(cards, open(name, 'w', encoding='utf-8'), ensure_ascii=False)
