import sys; sys.path.insert(0, '../herramientas')
from oclusion import fila, guardar
from PIL import Image
M = '../media/'
# 1) ECG: dónde sube el ST (CD T4, estudiado el 21 dic) → se importa ya
ecg = 'CD_T4_IO_localizacion_ECG.png'
Image.open('../bloques/2026-12-21/media_2026-12-21/CD_T4_localizacion_ECG.png').save(M + ecg)
Y = [112, 162, 238, 287, 363, 439, 515]
g = [(i + 1, [(377, Y[i] + 2, 565, Y[i + 1] - Y[i] - 4)]) for i in range(6)]
hoy = [fila(M + ecg, ecg, g,
    '<b>Oclusión · ECG del infarto</b><br>Mira las derivaciones de la fila tapada: ¿qué <b>CARA</b> es y qué <b>ARTERIA</b> la riega?',
    '<b>Truco</b>: anterior = descendente anterior (peor pronóstico) · inferior = coronaria derecha 80 % → pide V3R-V4R · descenso V1-V3 = posterior en espejo → pide V7-V9 · VD = sueros, NO nitratos · descenso difuso + aVR arriba = tronco o 3 vasos → coronariografía temprana.<br><br><b>Siglas</b>: ST = segmento ST · aVR/aVL/aVF = derivaciones aumentadas · VD = ventrículo derecho',
    'CD_T4 R2 oclusion', 'MIR::Cardiologia::(Top 01) T4 Cardiopatia isquemica::Repaso 2 SCA ECG reperfusion y complicaciones')]
guardar('anki_OCLUSION_ECG_21dic.txt', hoy)
# 2) Para el 28 dic (DG T17 y T18): se añaden al archivo de ese día, NO antes de estudiarlo
tc = 'DG_T17_IO_tronco_celiaco.png'
Image.open(M + 'DG_T17_fig2_tronco_celiaco.png').crop((0, 100, 1620, 890)).save(M + tc)
B = {'tronco': (607,134,156,37), 'gastrica_izq': (1031,194,273,36), 'esplenica': (1146,421,182,37), 'hepatica_comun': (521,833,239,37),
     'gastroduodenal': (218,703,232,37),
     'hep_comun_cond': (196,370,254,36), 'cistico': (271,425,179,37), 'hep_propia': (221,481,229,37), 'coledoco': (258,537,192,36), 'porta': (319,592,131,37), 'cistica': (364,194,152,36),
     'gastrica_dcha': (209,648,241,37), 'gep_dcha': (782,833,300,37), 'gep_izq': (1146,507,224,59), 'cortas': (1146,311,243,36)}
r = lambda k: (B[k][0] - 3, B[k][1] - 100 - 3, B[k][2] + 6, B[k][3] + 6)
g = [(1, [r(k) for k in ('tronco', 'gastrica_izq', 'esplenica', 'hepatica_comun')]), (2, [r('gastroduodenal')]),
     (3, [r(k) for k in ('hep_comun_cond', 'cistico', 'hep_propia', 'coledoco', 'porta', 'cistica')]),
     (4, [r(k) for k in ('gastrica_dcha', 'gep_dcha', 'gep_izq', 'cortas')])]
d28 = [fila(M + tc, tc, g,
    '<b>Oclusión · Tronco celíaco</b><br>Nombra las estructuras del grupo tapado.',
    '<b>Grupos</b>:<br>- Tronco celíaco y sus 3 ramas: gástrica izquierda, esplénica, hepática común<br>- Gastroduodenal: la que sangra en la <b>úlcera bulbar posterior</b> (🔑 pista clásica)<br>- Pedículo hepático, de anterior a posterior: conducto hepático común/colédoco → arteria hepática propia → vena porta (+ cístico y arteria cística, de la vesícula)<br>- Curvaturas: menor = gástricas derecha e izquierda; mayor = gastroepiploicas derecha e izquierda + gástricas cortas (de la esplénica)',
    'DG_T17 oclusion', 'MIR::Digestivo::T17 Anatomia y fisiologia gastrica::Oclusion')]
fo = 'DG_T18_IO_Forrest.png'
Image.open(M + 'DG_T18_tabla2_Forrest.png').crop((0, 0, 1620, 560)).save(M + fo)
Y = [100, 190, 278, 337, 395, 455, 542]
g = [(i + 1, [(338, Y[i] + 3, 388, Y[i + 1] - Y[i] - 6)]) for i in range(6)]
d28.append(fila(M + fo, fo, g,
    '<b>Oclusión · Clasificación de Forrest</b><br>Lee la descripción endoscópica de la fila tapada: ¿qué <b>grado de Forrest</b> es?',
    '<b>Regla</b>: Ia chorro · Ib rezuma · IIa vaso visible · IIb coágulo adherido → ALTO riesgo → <b>tratamiento endoscópico</b> (IIb: retirar el coágulo y tratar lo de debajo) · IIc hematina · III base limpia → BAJO riesgo → sin terapia endoscópica, alta precoz.',
    'DG_T18 oclusion', 'MIR::Digestivo::T18 Hemorragia digestiva::Oclusion'))
guardar('anki_OCLUSION_28dic.txt', d28)
print('ok')
