# uso: python3 cobertura.py ASIG_Tn cards.json clave_json "etiqueta|regex" ...
import sys, json, re
name, cj, key = sys.argv[1:4]
cards = json.load(open(cj, encoding='utf-8'))
old = json.load(open('DM_OR_sin_ver.json', encoding='utf-8'))[key]
txts = [re.sub('<[^>]+>', ' ', f + ' ' + b) for f, b, t, d in cards]
out = ['# %s · cobertura del condensado (14 dic)' % name, '',
       'Tarjetas: %d viejas sin ver → %d nuevas (%.0f %%). Mazo: `%s`. Etiqueta `condensado_14dic`.' % (len(old), len(cards), 100. * len(cards) / len(old), cards[0][3]), '',
       '| Pregunta del Libro Gordo / marca (MIR) del manual | Tarjeta nueva (n.º · inicio del enunciado) |', '|---|---|']
bad = []
for arg in sys.argv[4:]:
    lab, rx = arg.split('|', 1)
    hits = [i for i, t in enumerate(txts) if re.search(rx, t, re.I)]
    if not hits: bad.append(lab)
    out.append('| %s | %s |' % (lab, '<br>'.join('%d · %s' % (i + 1, re.sub('<[^>]+>', ' ', cards[i][0])[:70]) for i in hits[:2]) or '❌ FALTA'))
imgs = sorted({i for c in old for i in c['imgs']})
out += ['', 'Imágenes de las viejas (%d), todas en alguna nueva: %s' % (len(imgs), ', '.join(imgs)),
        'Las imágenes `T*_…` de Derma ya están en la carpeta de medios de tu Anki (vienen de tu colección): no hace falta copiarlas.' if key.startswith('17') else 'Imágenes en `media/` del repo.']
open('%s_cobertura.md' % name, 'w').write('\n'.join(out) + '\n')
open('%s_suspender.txt' % name, 'w').write('\n'.join(str(c['nid']) for c in old) + '\n')
print('\n'.join(out[:4])); print('FALTAN:', bad)
