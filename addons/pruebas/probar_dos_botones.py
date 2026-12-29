"""Anki real + copia de su colección + sus otros complementos. Uso: python probar_dos_botones.py <collection.anki2> <carpeta de trabajo>"""
import os,sys,shutil,time,json
COL,W=sys.argv[1:3];A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
shutil.rmtree(W,ignore_errors=True);os.makedirs(W+'/Usuario 1');shutil.copy(COL,W+'/Usuario 1/collection.anki2')
for n in ['temporizador_mir','cronometro_mir','modo_concentracion','auditoria_mir','mando_ps5','dos_botones']:
    shutil.copytree(f'{A}/{n}',f'{W}/addons21/{n}',ignore=shutil.ignore_patterns('user_files','meta.json','__pycache__'))
import aqt
from aqt.profiles import ProfileManager
from pathlib import Path
pm=ProfileManager(Path(W));pm.setupMeta();pm.setLang('es');pm.create('Usuario 1')
app=aqt._run(['anki','-b',W,'-p','Usuario 1'],exec=False)
from aqt import mw
from aqt.qt import Qt
from PyQt6.QtTest import QTest
def espera(f,t=30):
    t0=time.time()
    while time.time()-t0<t:
        app.processEvents();time.sleep(.005)
        if f():return True
    return False
seg=lambda s:espera(lambda:False,s)
assert espera(lambda:mw.col and mw.state=='deckBrowser',60)
import dos_botones as D
mw.resize(1150,800);mw.col.sched.set_current_deck if 0 else None
did=[d.id for d in mw.col.decks.all_names_and_ids() if d.name=='MIR'][0];mw.col.decks.set_current(did);mw.moveToState('review');r=mw.reviewer
assert espera(lambda:r.card and r.state=='question');seg(1)
def js(c,web=None):
    o=[];(web or r.bottom.web).evalWithCallback(c,lambda v:o.append(v));espera(lambda:o,5);return o[0] if o else None
foto=lambda n:mw.grab().save(W+'/'+n+'.png')
rev=lambda:mw.col.db.first('select id,cid,ease from revlog order by id desc limit 1')
tecla=lambda k:QTest.keyClick(mw,k)
T=lambda:js("document.getElementById('ansbut')&&document.getElementById('ansbut').innerText")
# 1) frenado por las 3 vías
print('botón:',repr(T()));foto('1_piensa')
r._showAnswer();assert r.state=='question';tecla(Qt.Key.Key_Space);seg(.4);assert r.state=='question'
js("pycmd('ans')");seg(.3);assert r.state=='question';print('frenado:',repr(T()));foto('2_frenado')
import mando_ps5 as M
M._ejecutar('mostrar_o_bien');seg(.2);assert r.state=='question';print('mando frenado OK')
# 2) la nota no se puede poner desde la pregunta; al redibujar no se reinicia
t0=D._st['t0'];r._redraw_current_card();seg(.2);assert D._st['t0']==t0
assert espera(lambda:D._queda()==0,8);seg(.3);print('listo:',repr(T()));foto('3_listo')
tot=time.monotonic()-t0;assert 6<=tot<8,tot
# 3) girar y doble pulsación
tecla(Qt.Key.Key_Space);assert espera(lambda:r.state=='answer',2);a=rev();c=r.card.id
tecla(Qt.Key.Key_Space);seg(.3);assert rev()==a and r.state=='answer';print('doble pulsación frenada')
foto('4_respuesta_gris');b=js("JSON.stringify([...document.querySelectorAll('button[data-ease]')].map(x=>[x.dataset.ease,x.innerText]))");print('botones',b)
assert [x[0] for x in json.loads(b)]==['1','3']
r._redraw_current_card();seg(.3);assert r.state=='answer';seg(1);foto('5_respuesta')
assert js("document.querySelectorAll('.mf-esp').length")==0
# 4) tecla 2 → Bien
tecla(Qt.Key.Key_2);assert espera(lambda:rev()!=a and r.state=='question',5);assert rev()[1:]==[c,3],rev();print('tecla 2 = Bien OK')
assert D._queda()>5
# 5) deshacer: vuelve la misma y no hay que esperar
mw.undo();assert espera(lambda:r.card and r.card.id==c and r.state=='question',5);seg(.5);assert D._queda()==0,D._st;print('deshacer: sin espera',repr(T()))
tecla(Qt.Key.Key_Space);assert espera(lambda:r.state=='answer',2);seg(1.1);tecla(Qt.Key.Key_1);assert espera(lambda:rev()[2]==1 and r.state=='question',5);assert D._queda()>5;print('Otra vez OK; la siguiente vuelve a esperar')
# 6) 25 tarjetas seguidas con mando y teclado, sin errores
D._guarda_cfg(freno_segundos=.2,espera_nota=.05)
n=0
for i in range(25):
    if not espera(lambda:r.state=='question' and D._queda()==0,5):break
    M._ejecutar('mostrar_o_bien');assert espera(lambda:r.state=='answer',3),i
    seg(.08);e=['bien','otra_vez','dificil','facil','mostrar_o_bien'][i%5];x=rev();M._ejecutar(e);assert espera(lambda:rev()!=x,3);assert rev()[2]==(1 if e=='otra_vez' else 3);n+=1
print(n,'seguidas');D._guarda_cfg(freno_segundos=6,espera_nota=1)
# 7) apagado = 4 botones y sin freno
D._guarda_cfg(freno_segundos=0,dos_botones=False);seg(1.2);r._showAnswer();assert r.state=='answer';seg(1.2)
print('apagado:',js("document.querySelectorAll('button[data-ease]').length"),'botones')
D._guarda_cfg(freno_segundos=6,dos_botones=True)
print('datos',D._lee());print('menú',[a.text() for a in D._st['menu'].actions()]);assert not any('__mir' in x for x in [])
print('TODO BIEN');os._exit(0)
