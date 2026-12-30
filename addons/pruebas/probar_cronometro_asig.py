"""Anki real + copia de su colección: cronómetro por especialidad + freno 4 s + 3 botones, con su meta.json. Uso: python … <collection.anki2> <carpeta>"""
import os,sys,shutil,time,json
COL,W=sys.argv[1:3];A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
shutil.rmtree(W,ignore_errors=True);os.makedirs(W+'/Usuario 1');shutil.copy(COL,W+'/Usuario 1/collection.anki2')
for n in ['temporizador_mir','cronometro_mir','modo_concentracion','auditoria_mir','mando_ps5','dos_botones','importador_claude','informe_mir']:
    shutil.copytree(f'{A}/{n}',f'{W}/addons21/{n}',ignore=shutil.ignore_patterns('user_files','meta.json','__pycache__'))
json.dump({"config":{"freno_segundos":4,"espera_nota":1,"dos_botones":False}},open(W+'/addons21/dos_botones/meta.json','w'))
os.makedirs(W+'/addons21/cronometro_mir/user_files')
if len(sys.argv)>3: shutil.copy(sys.argv[3],W+'/addons21/cronometro_mir/user_files/cronometro.json')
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
assert espera(lambda:mw.col and mw.state=='deckBrowser',60);seg(5)
for w in app.topLevelWidgets():
    if type(w).__name__=='QMessageBox':w.close()
import dos_botones as D,cronometro_mir as K
mw.isActiveWindow=lambda:True
mw.resize(1150,820);r=mw.reviewer
foto=lambda n:mw.grab().save(W+'/'+n+'.png')
def js(c,web):
    o=[];web.evalWithCallback(c,lambda v:o.append(v));espera(lambda:o,5);return o[0] if o else None
rev=lambda:mw.col.db.first('select id,cid,ease from revlog order by id desc limit 1')
def mazo(pre):
    did=next(d.id for d in mw.col.decks.all_names_and_ids() if d.name.startswith(pre) and d.name.count('::')==1);mw.col.decks.set_current(did);mw.moveToState('overview');seg(.3);mw.moveToState('review');assert espera(lambda:r.card and r.state=='question',10)
print('cfg',D._cfg());assert D._cfg()[0]==4 and D._cfg()[2]==3
def una(e,piensa=0):
    assert espera(lambda:r.state=='question' and D._queda()==0,10);seg(piensa);r._showAnswer();assert espera(lambda:r.state=='answer',3);seg(1.1);x=rev();r._answerCard(e);assert espera(lambda:rev()!=x and r.state=='question',5);return rev()[2]
mazo('MIR::03');r._showAnswer();assert r.state=='question';print('freno 4 s: frena')
t0=time.monotonic();print('nota 2 ->',una(2));print('tardó %.1f'%(time.monotonic()-t0))
print('nota 4 ->',una(4),'| nota 1 ->',una(1),'| nota 3 ->',una(3,3))
assert espera(lambda:r.state=='question' and D._queda()==0,10);r._showAnswer();seg(1.2);b=js("JSON.stringify([...document.querySelectorAll('button[data-ease]')].map(x=>[x.dataset.ease,x.innerText]))",r.bottom.web);print('botones',b);assert [x[0] for x in json.loads(b)]==['1','2','3']
foto('cardio');d=K._day();print('cardio',d['por_asig']);assert d['por_asig']['Cardiologia']['n']==4 and d['por_asig']['Cardiologia']['mal']==1
esp=d['por_asig']['Cardiologia']['s'];assert 20<=esp<=27,esp
r._answerCard(3);seg(.5);n=d['por_asig']['Cardiologia']['n'];mw.undo();seg(1);print('deshacer',n,'->',d['por_asig']['Cardiologia']['n']);assert d['por_asig']['Cardiologia']['n']==n-1
mazo('MIR::17');D._guarda_cfg(freno_segundos=0,espera_nota=0)
for i in range(12):
    r._showAnswer();seg(.25);x=rev();r._answerCard(3);assert espera(lambda:rev()!=x and r.state=='question',5);seg(.1)
seg(1.1);foto('derma');print('overlay',js("document.getElementById('mir-crono').innerText",r.web));assert 'Vas rápido' in js("document.getElementById('mir-crono').innerText",r.web)
# mazo temporal: cuenta en su especialidad
import importador_claude.nucleo as N
f,q=N.repesca(mw.col,'"deck:MIR::06*" is:due');mw.col.decks.set_current(f);mw.moveToState('overview');seg(.3);mw.moveToState('review');assert espera(lambda:r.card and r.state=='question',10);print('repesca en',K._asig_de(r.card));assert K._asig_de(r.card)=='Neumologia'
v=[];K.showInfo=lambda h,**k:v.append(h);K._ver();print(v[0][:1500]);K._save()
D._guarda_cfg(freno_segundos=4,espera_nota=1);print('menú',[(a.text(),a.isChecked()) for a in D._st['menu'].actions() if a.isCheckable()])
print('TODO BIEN');os._exit(0)
