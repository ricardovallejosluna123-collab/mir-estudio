"""python probar_importar.py <collection.anki2> <carpeta media> <trabajo> archivo1.txt …: arranca Anki real con el importador, deja que salga la ventana sola y pulsa Sí."""
import os,sys,shutil,time,json
COL,MED,W,*F=sys.argv[1:];A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
shutil.rmtree(W,ignore_errors=True);os.makedirs(W+'/Usuario 1');os.makedirs(W+'/importar/media');shutil.copy(COL,W+'/Usuario 1/collection.anki2')
for n in ['importador_claude','dos_botones','temporizador_mir']:shutil.copytree(f'{A}/{n}',f'{W}/addons21/{n}',ignore=shutil.ignore_patterns('user_files','meta.json','__pycache__','*_bak*'))
os.makedirs(W+'/addons21/importador_claude/user_files');open(W+'/addons21/importador_claude/user_files/procesados.json','w').write('{}')
for f in F:shutil.copy(f,W+'/importar/')
for f in os.listdir(MED):shutil.copy(MED+'/'+f,W+'/importar/media/')
import aqt
from aqt.profiles import ProfileManager
from pathlib import Path
pm=ProfileManager(Path(W));pm.setupMeta();pm.setLang('es');pm.create('Usuario 1')
app=aqt._run(['anki','-b',W,'-p','Usuario 1'],exec=False)
from aqt import mw
def espera(f,t=30):
    t0=time.time()
    while time.time()-t0<t:
        app.processEvents();time.sleep(.005)
        if f():return True
    return False
import importador_claude as I
from aqt.qt import QMessageBox
assert espera(lambda:I._abiertos,40),'no salió la ventana';b=I._abiertos[0];print(b.text());g0=mw.col.note_count()
I.revisar(manual=True);assert len(I._abiertos)==1,'doble ventana'
b.button(QMessageBox.StandardButton.No).click();espera(lambda:not I._abiertos,3);assert mw.col.note_count()==g0;print('\nNo → no importa nada')
I.revisar(manual=True);b=I._abiertos[0];b.button(QMessageBox.StandardButton.Yes).click()
assert espera(lambda:I._abiertos and 'terminada' in I._abiertos[0].text(),60);print(I._abiertos[0].text());I._abiertos[0].button(QMessageBox.StandardButton.Ok).click();espera(lambda:not I._abiertos,3)
c=mw.col;print('nuevas',c.note_count()-g0,'| con etiqueta',len(c.find_notes('tag:auditoria_29dic')),'| pendientes',len(c.find_notes('tag:auditoria::pendiente')));I.revisar(manual=True);assert not I._abiertos;faltan=[i for f in F for i in I.nucleo.imagenes_de(f) if i.lower() not in {x.lower() for x in os.listdir(c.media.dir())}];print('imágenes que faltan',faltan);assert not faltan;print('no vuelve a preguntar · integridad',c.fix_integrity()[1]);os._exit(0)
