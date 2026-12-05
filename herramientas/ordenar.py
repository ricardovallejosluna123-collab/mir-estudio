# -*- coding: utf-8 -*-
# 2 dic: tarjetas ANTIGUAS con varios conceptos de corrido → uno debajo del otro (mismo guid: conserva el progreso)
# + rehacer «Taquicardia sinusal y taquicardia auricular monofocal».
import json, sqlite3
from lib2 import c2, cards
old = json.load(open('old_runon.json', encoding='utf-8'))
db = sqlite3.connect('../ankidb/c.db')
NID = 1792105637831
front = db.execute("select flds from notes where id=?", (NID,)).fetchone()[0].split('\x1f')[0]
c2("x", "x", front,
 "Taquicardia SINUSAL: el marcapasos NORMAL (nodo sinusal) va rápido. Taquicardia AURICULAR MONOFOCAL: UN solo foco de la aurícula, fuera del nodo sinusal, dispara más rápido y toma el mando.",
 ["SINUSAL: P normales delante de cada QRS, FC > 100 lpm, empieza y acaba de forma GRADUAL; es una RESPUESTA a algo → se trata la CAUSA (fiebre, dolor, ansiedad, anemia, hipovolemia, hipertiroidismo, TEP).",
  "MONOFOCAL: P de forma DISTINTA a la sinusal pero TODAS IGUALES entre sí (un solo foco); la ADENOSINA NO la corta (el foco está en la aurícula, no usa el nodo AV), pero al bloquear el nodo deja ver las P → ayuda al diagnóstico.",
  "Tratamiento de la monofocal: BB o CA no DHP (verapamilo, diltiazem); si recurre → ABLACIÓN del foco."],
 recuerda="MULTIfocal = ≥ 3 morfologías distintas de P, típica de la EPOC descompensada; se trata la causa.",
 det="P distintas pero todas iguales + la adenosina no la corta = auricular monofocal.",
 siglas=[("QRS / FC", "complejo QRS del ECG / frecuencia cardiaca"), ("lpm", "latidos por minuto"), ("TEP", "tromboembolismo pulmonar"), ("AV", "auriculoventricular"),
         ("BB / CA no DHP", "betabloqueantes / calcioantagonistas no dihidropiridínicos"), ("EPOC", "enfermedad pulmonar obstructiva crónica"), ("ECG", "electrocardiograma")])
nb = cards[-1][1]
rows = [[o['guid'], o['front'], nb if o['nid'] == NID else o['back'], o['tags'], o['deck']] for o in old]
assert any(o['nid'] == NID for o in old)
with open('/mnt/user-data/outputs/anki/anki_ORDENAR_tarjetas_antiguas_MIR.txt', 'w', encoding='utf-8') as f:
    f.write('#separator:tab\n#html:true\n#notetype:Basic\n#guid column:1\n#tags column:4\n#deck column:5\n')
    for r in rows:
        assert all('\t' not in x and '\n' not in x for x in r)
        f.write('\t'.join(r) + '\n')
print(len(rows))
