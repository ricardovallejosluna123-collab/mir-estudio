# -*- coding: utf-8 -*-
# Reglas aprobadas el 2 dic (tras el borrador de Nefro): al convertir NO se pierde
#  - ningún valor numérico (umbrales, cortes, valores normales)
#  - Detección rápida, Pista del examen, Mnemotecnia, aportes del profesor/clase (🎓)
#  - Conceptos de esta tarjeta (definiciones)
#  - imágenes
# y los casos llevan los valores normales de los parámetros que aparecen.
import re, html as H

def txt(s):
    s = re.sub(r'<br\s*/?>|</li>|</div>|<hr>', ' ', s)
    s = re.sub(r'<[a-zA-Z/!][^<>]*>', '', s)
    return re.sub(r'\s+', ' ', H.unescape(s)).strip()

def norm(s):
    s = txt(s).lower()
    s = re.sub(r'mir \d{2,4}(,? ?#? ?\d+)?', ' ', s)
    return s

NUM = re.compile(r'(?<![\w#])\d+(?:[.,]\d+)?')
def nums(s):
    s = norm(s)
    s = re.sub(r'\b(t|b|g|a|tipo|top|estadio|fase|grado)\s?\d+\w?', ' ', s)
    return set(NUM.findall(s)) - {'1', '2', '3', '0'}

def toks(s):
    return set(w[:6] for w in re.findall(r'[a-záéíóúñü]{5,}', norm(s)))

def covered(seg, newtxt, thr=0.75):
    t = toks(seg)
    if nums(seg) - nums(newtxt):
        return False
    if not t:
        return True
    return len(t & toks(newtxt)) / len(t) >= thr

LAB = {'⚡': 'Detección rápida', '🔑': 'Pista del examen', '🧠': 'Mnemotecnia'}
def fixlt(s):
    return re.sub(r'<(?![a-zA-Z/!])', '&lt;', s)

def parse_old(back):
    back = fixlt(back)
    body, _, conc = back.partition('<hr>')
    out = {'⚡': [], '🔑': [], '🧠': [], '🎓': [], 'conc': [], 'sig': [], 'vals': []}
    for ico, lab in LAB.items():
        for m in re.finditer(re.escape(ico) + r'\s*<b>\s*' + lab + r':?\s*</b>:?(.*?)(?=<br>|<hr>|$)', body, re.S):
            v = m.group(1).strip()
            if v: out[ico].append(v)
    for m in re.finditer(r'🎓(.*?)(?=<br>|</li>|<hr>|$)', body, re.S):
        v = m.group(1).strip()
        if len(txt(v)) > 3: out['🎓'].append(v)
    # body sentences (sin extras) para valores
    core = re.split(r'(?:🧠|⚡|🔑)\s*<b>', body)[0]
    for piece in re.split(r'<li>|<br>|</li>', core):
        for sent in re.split(r'(?<=[.;])\s+(?=[A-ZÁÉÍÓÚ¿(])', piece):
            if nums(sent) and len(txt(sent)) > 6:
                out['vals'].append(sent.strip())
    for li in re.findall(r'<li>(.*?)</li>', conc, re.S):
        if re.match(r'\s*<b>\s*Siglas', li):
            for k, v in re.findall(r'<b>([^<]+)</b>\s*=\s*([^;<]+)', li):
                out['sig'].append((k.strip(), v.strip()))
        else:
            out['conc'].append(li.strip())
    return out

NORMALS = [
    (r'Na (?:en )?orina|Na urinario|NaU', 'Na orina: prerrenal < 20 · parenquimatoso > 30 mEq/l'),
    (r'EFNa|excreción fraccional de sodio', 'EFNa: prerrenal < 1 % · parenquimatoso (NTA) > 1 %'),
    (r'Osm(?:olaridad)? (?:urinaria|en orina|orina)', 'Osm orina: prerrenal > 500 · NTA < 350 mOsm/kg (plasma 280-295)'),
    (r'densidad urinaria', 'Densidad urinaria: prerrenal > 1.018 · NTA < 1.018'),
    (r'Cr(?:eatinina)? orina ?/ ?(?:Cr(?:eatinina)? )?plasma', 'Cr orina/plasma: prerrenal > 40 · NTA < 20'),
    (r'urea orina ?/ ?(?:urea )?plasma', 'Urea orina/plasma: prerrenal > 10 · NTA < 5'),
    (r'BUN ?/ ?Cr', 'BUN/Cr plasma: prerrenal > 20 · NTA < 10'),
    (r'\bcreatinina\b|\bCr\b(?! orina)', 'Creatinina 0,6-1,2 mg/dl'),
    (r'\burea\b(?! orina)', 'Urea 15-45 mg/dl'),
    (r'\bFGe?\b|filtrado glomerular', 'FG normal ≥ 90 ml/min/1,73 m² (hiperfiltración > 130)'),
    (r'\bK\b(?=\s?[\d<>=,])|potasio|hiperK|hipoK|hiperpotas|hipopotas', 'K 3,5-5 mEq/l'),
    (r'\bNa\b(?=\s?[\d<>=])|hiponatremia|hipernatremia|natremia', 'Na 135-145 mEq/l'),
    (r'\bCl\b(?=\s?[\d<>=])|cloro', 'Cl 98-106 mEq/l'),
    (r'anion gap|anión gap|hiato aniónico|\bAG\b', 'Anión gap 8-12 mEq/l'),
    (r'HCO3|HCO₃|bicarbonato', 'HCO₃⁻ 22-26 mEq/l'),
    (r'\bpH\b', 'pH 7,35-7,45'),
    (r'pCO2|pCO₂', 'pCO₂ 35-45 mmHg'),
    (r'calcio|\bCa\b(?=\s?[\d<>=])|hipocalcemia|hipercalcemia', 'Ca 8,5-10,5 mg/dl'),
    (r'fósforo|\bP\b(?=\s?[\d<>=])|fosforemia', 'P 2,5-4,5 mg/dl'),
    (r'magnesio|\bMg\b(?=\s?[\d<>=])', 'Mg 1,7-2,4 mg/dl'),
    (r'\bHb\b|hemoglobina', 'Hb ♂ 13-17 · ♀ 12-16 g/dl'),
    (r'plaquetas|trombopenia', 'Plaquetas 150.000-400.000/µl'),
    (r'leucocitos|leucocitosis', 'Leucocitos 4.000-11.000/µl'),
    (r'\bCK\b|\bCPK\b', 'CK < 200 U/l'),
    (r'\bLDH\b', 'LDH < 250 U/l (según laboratorio)'),
    (r'bilirrubina', 'Bilirrubina total 0,3-1,2 mg/dl'),
    (r'haptoglobina', 'Haptoglobina 30-200 mg/dl'),
    (r'albúmina sérica|albuminemia|hipoalbumin|albúmina (?:de |en )?\d', 'Albúmina 3,5-5 g/dl'),
    (r'proteinuria', 'Proteinuria normal < 150 mg/24 h (nefrótica > 3,5 g/24 h)'),
    (r'albuminuria|albúmina/creatinina', 'Albuminuria normal < 30 mg/g'),
    (r'colesterol', 'Colesterol total < 200 mg/dl'),
    (r'triglicéridos|\bTG\b', 'Triglicéridos < 150 mg/dl'),
    (r'HbA1c|hemoglobina glicada', 'HbA1c < 5,7 %'),
    (r'glucemia|glucosa (?:en )?(?:sangre|plasm)', 'Glucemia en ayunas 70-100 mg/dl'),
    (r'\bC3\b', 'C3 90-180 mg/dl'),
    (r'\bC4\b', 'C4 10-40 mg/dl'),
    (r'\bTA\b|\bPA\b|tensión arterial|presión arterial', 'TA normal < 120/80 (HTA ≥ 140/90)'),
    (r'ferritina', 'Ferritina 30-300 ng/ml'),
    (r'\bIST\b|saturación de (?:la )?transferrina', 'IST 20-45 %'),
    (r'\bPTH\b', 'PTH 15-65 pg/ml'),
    (r'diuresis|oliguria|anuria', 'Diuresis normal ~1-1,5 l/día · oliguria < 400 ml/día · anuria < 100 ml/día'),
    (r'ácido úrico|uricemia', 'Ácido úrico ♂ 3,5-7 · ♀ 2,5-6 mg/dl'),
]
def normals(front_text):
    seen = []
    for rx, val in NORMALS:
        if re.search(rx, front_text, re.I) and val not in seen:
            seen.append(val)
    return seen

SIG = 'font-size:0.8em;color:#777;border-top:1px dashed #ccc;margin-top:8px;padding-top:4px'
EXT = 'font-size:0.92em;border-top:1px dashed #ccc;margin-top:8px;padding-top:4px'

def restore(card, olds, is_case=None):
    front, back, tag, deck = card
    newtxt = txt(front + ' ' + back)
    if is_case is None:
        is_case = ' caso' in tag
    P = [parse_old(o['back']) for o in olds]
    add = []   # (ico,label,html)
    def atoks(x):
        return set(re.findall(r'[<>=+→]|\d+(?:[.,]\d+)?|[a-záéíóúñü]{2,}', norm(x)))
    def same_line(ico, v):
        lines = re.findall(r'(?:🔑|⚡|🧠|🎓|⚠️|🔁)(.*?)(?=</div>|</li>|<br>|$)', back + ' ' + extra_html().replace('🔑', '<br>🔑').replace('⚡', '<br>⚡').replace('🧠', '<br>🧠').replace('🎓', '<br>🎓'))
        a = atoks(v)
        return any(a and len(a & atoks(l)) / len(a) >= 0.8 for l in lines)
    def extra_html():
        return ' '.join('%s %s' % (i, v) for i, _, v in add)
    def push(ico, lab, v):
        nonlocal newtxt
        if ico == '🎓':
            if len(atoks(v) & atoks(newtxt)) / max(1, len(atoks(v))) >= 0.85:
                return
        elif same_line(ico, v) or same_line('🎓', v) and ico == '🧠':
            return
        elif ico in ('🔑', '🧠') and len(toks(v)) >= 3 and covered(v, newtxt, 0.8):
            return
        add.append((ico, lab, v))
        newtxt += ' ' + txt(v)
    for p in P:
        for v in p['🎓']: push('🎓', 'Profesor/clase', re.sub(r'^\s*(Profesor( añade)?|Clase)\s*:\s*', '', v))
    for p in P:
        for v in p['⚡']: push('⚡', 'Detección rápida', v)
    for p in P:
        for v in p['🔑']: push('🔑', 'Pista del examen', v)
    for p in P:
        for v in p['🧠']: push('🧠', 'Mnemotecnia', v)
    vals = []
    for p in P:
        for v in p['vals']:
            miss = nums(v) - nums(newtxt)
            if miss:
                if len(txt(v).split()) > 22:
                    parts = [x for x in re.split(r';\s*|\s*\.\s+', v) if nums(x) & miss]
                    v = '; '.join(parts) if parts else v
                v = H.escape(txt(re.sub(r'</t[dh]>', ' | ', v)).strip(' |'), quote=False)
                vals.append(v); newtxt += ' ' + v
    conc = []
    seen_terms = set()
    for p in P:
        for li in p['conc']:
            m = re.match(r'\s*<b>([^<]+)</b>', li)
            term = (m.group(1) if m else txt(li)[:30]).strip(' :').lower()
            if term in seen_terms: continue
            seen_terms.add(term)
            if covered(li, newtxt, 0.85): continue
            conc.append(li); newtxt += ' ' + txt(li)
    extra = ''
    for ico, lab, v in add:
        extra += '<div style="margin-top:5px">%s <b>%s:</b> %s</div>' % (ico, lab, v)
    if vals:
        extra += '<div style="margin-top:5px">📏 <b>Valores y cortes:</b><ul style="margin:2px 0 2px 18px;padding:0">' + ''.join('<li>%s</li>' % v for v in vals) + '</ul></div>'
    if is_case:
        nv = normals(txt(front))
        if nv:
            extra += '<div style="margin-top:5px">📏 <b>Valores normales:</b> ' + H.escape(' · '.join(nv), quote=False) + '</div>'
    if conc:
        extra += '<div style="margin-top:5px">📘 <b>Conceptos:</b><ul style="margin:2px 0 2px 18px;padding:0">' + ''.join('<li>%s</li>' % c for c in conc) + '</ul></div>'
    # siglas: añadir las antiguas que aparezcan en el texto final y falten
    m = re.search(r'<div style="%s">Siglas: (.*?)</div>' % re.escape(SIG), back)
    have = set(x.strip() for k in (re.findall(r'<b>([^<]+)</b> =', m.group(1)) if m else []) for x in k.split('/'))
    full = txt(front + back + extra)
    newsig = []
    for p in P:
        for k, v in p['sig']:
            if k in have or k in ('LG', 'MIR') or k in [x for x, _ in newsig]: continue
            have.add(k)
            if re.search(r'(?<![\w])' + re.escape(k) + r'(?![\w])', full):
                newsig.append((k, v))
    sigh = ' · '.join('<b>%s</b> = %s' % kv for kv in newsig)
    if extra:
        extra = '<div style="%s">%s</div>' % (EXT, extra)
    if m:
        inner = m.group(1) + (' · ' + sigh if sigh else '')
        back = back.replace(m.group(0), extra + '<div style="%s">Siglas: %s</div>' % (SIG, inner))
    else:
        tail = extra + ('<div style="%s">Siglas: %s</div>' % (SIG, sigh) if sigh else '')
        back = back[:-6] + tail + '</div>' if back.endswith('</div>') else back + tail
    return (front, back, tag, deck)
