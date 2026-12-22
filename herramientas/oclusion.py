"""Tarjetas de oclusión de imagen (tipo nativo de Anki «Oclusión de imagen»).
grupos = [(n_cloze, [(x, y, w, h), ...]), ...] en píxeles de la imagen."""
from PIL import Image
def fila(img_path, img_name, grupos, header, extra, tags, deck, oi=1):
    W, H = Image.open(img_path).size
    occ = []
    for n, rects in grupos:
        for x, y, w, h in rects:
            occ.append('{{c%d::image-occlusion:rect:left=%.4f:top=%.4f:width=%.4f:height=%.4f%s}}'
                       % (n, x / W, y / H, w / W, h / H, ':oi=1' if oi else ''))
    return ['<br>'.join(occ), '<img src="%s">' % img_name, header, extra, '', tags, deck]
def guardar(path, filas):
    with open(path, 'w', encoding='utf-8') as f:
        f.write('#separator:tab\n#html:true\n#notetype:Oclusión de imagen\n#tags column:6\n#deck column:7\n')
        for r in filas:
            f.write('\t'.join(c.replace('\t', ' ').replace('\n', '<br>') for c in r) + '\n')
