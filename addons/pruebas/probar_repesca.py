"""python probar_repesca.py <collection.anki2> <cards.json> <trabajo>: importa las tarjetas en una copia y prueba el mazo temporal con Anki real."""
import os,sys,shutil,time,json
COL,CJ,W=sys.argv[1:4];A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
shutil.rmtree(W,ignore_errors=True);os.makedirs(W+'/Usuario 1');os.makedirs(W+'/importar/media');shutil.copy(COL,W+'/Usuario 1/collection.anki2')
for n in ['importador_claude','dos_botones','temporizador_mir']:shutil.copytree(f'{A}/{n}',f'{W}/addons21/{n}',ignore=shutil.ignore_patterns('user_files','meta.json','__pycache__','*_bak*'))
shutil.copy('/home/claude/repesca.json',W+'/importar/repesca.json')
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
assert espera(lambda:mw.col and mw.state=='deckBrowser',60);espera(lambda:False,3)
import importador_claude as I;c=mw.col;T=[];I.tooltip=lambda t,**k:T.append(t);I.showInfo=lambda t,**k:T.append('INFO '+t)
I.hacer_repesca();print(T[-1]);mw.moveToState('deckBrowser')
cards=json.load(open(CJ));L=['#separator:tab','#html:true','#notetype:Básico' ,'#deck column:3','#tags column:4']+['\t'.join((f,b,d,t)) for f,b,t,d in cards]
nt=[n.name for n in c.models.all_names_and_ids()];L[2]='#notetype:'+next(n for n in nt if n in('Básico','Basic','Basico'))
p=W+'/importar/x.txt';open(p,'w').write('\n'.join(L)+'\n');print(I.nucleo.importar(c,p)[1])
q='tag:banco::mixto03 OR nid:1795761729750';antes={x:c.get_card(x).did for x in c.find_cards(q)};print(len(antes),'tarjetas')
ot=c.db.scalar('select count() from cards where odid!=0');I.hacer_repesca();print(T[-1],'| ya filtradas antes:',ot)
did=c.decks.id_for_name('Repesca de fallos');n=c.db.scalar('select count() from cards where did=?',did);assert n==len(antes)==12,n
import dos_botones as D;D._guarda_cfg(freno_segundos=0,espera_nota=0)
mw.moveToState('review');r=mw.reviewer;assert espera(lambda:r.card and r.state=='question');v=0
while mw.state=='review' and v<40:
    k=r.card.id;assert r.card.odid,'fuera del mazo temporal';r._showAnswer();espera(lambda:r.state=='answer');a=c.db.scalar('select count() from revlog')
    r._answerCard(3);espera(lambda:c.db.scalar('select count() from revlog')>a and (mw.state!='review' or r.state=='question'),5);v+=1;espera(lambda:False,.05)
print(v,'respuestas; quedan en el temporal',c.db.scalar('select count() from cards where did=?',did),'| estado',mw.state)
mal=[(x,c.decks.name(c.get_card(x).did),c.decks.name(antes[x])) for x in antes if c.get_card(x).odid==0 and c.get_card(x).did!=antes[x]];print('MAL',mal[:4]);assert not mal
print('2.ª vuelta (como el sábado):');I.hacer_repesca();print(T[-1]);assert c.db.scalar('select count() from cards where did=?',did)==12
c.sched.empty_filtered_deck(did);assert {x:c.get_card(x).did for x in antes}==antes;print('todas vuelven a su tema · integridad',c.fix_integrity()[1]);os._exit(0)
