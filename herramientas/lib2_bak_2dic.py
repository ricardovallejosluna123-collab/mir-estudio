# -*- coding: utf-8 -*-
# Formato NUEVO de tarjetas (aprobado 2 dic 2026):
# respuesta corta en negrita arriba, como máximo 3 viñetas, 1 línea extra (pista/detección/mnemotecnia/trampa),
# «Recuerda» si el concepto es de otro tema, siglas en una línea pequeña al final.
import json, re
cards = []
BOX = 'font-weight:bold;font-size:1.05em;background:#f4f9d8;border-left:5px solid #a6c000;padding:6px 10px;border-radius:4px;color:#141614'
SIG = 'font-size:0.8em;color:#777;border-top:1px dashed #ccc;margin-top:8px;padding-top:4px'

def esc(s):
    return re.sub(r'<(?=[\s\d=])', '&lt;', s)

def c2(deck, tag, front, short, bullets=(), img=(), pista=None, det=None, mnemo=None, trampa=None, recuerda=None, siglas=(), fimg=()):
    f = esc(front)
    for i in fimg:
        f += '<br><img src="%s">' % i
    b = '<div style="text-align:left"><div style="%s">%s</div>' % (BOX, esc(short))
    if bullets:
        b += '<ul style="margin:8px 0 4px 18px;padding:0">' + ''.join('<li>%s</li>' % esc(x) for x in bullets) + '</ul>'
    if img:
        b += '<div style="text-align:center">' + ''.join('<img src="%s" style="max-width:48%%;margin:4px">' % i for i in img) + '</div>'
    for ico, lab, val in (('🔑', 'Pista del examen', pista), ('⚡', 'Detección rápida', det), ('🧠', 'Mnemotecnia', mnemo), ('⚠️', 'Trampa', trampa)):
        if val:
            b += '<div style="margin-top:6px">%s <b>%s:</b> %s</div>' % (ico, lab, esc(val))
    if recuerda:
        b += '<div style="margin-top:6px">🔁 <b>Recuerda:</b> %s</div>' % esc(recuerda)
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
