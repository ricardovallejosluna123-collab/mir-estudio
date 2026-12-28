"""Un «equipo» con Anki real. Uso: equipo.py <base> <puerto> <acción> → última línea = JSON con lo que pasó."""
import json,os,sys,time
base,puerto,accion=sys.argv[1:4]
p=base+'/addons21/anki_viaje/nube.py';s=open(p).read()
if 'api.github.com/repos/' in s: open(p,'w').write(s.replace('https://api.github.com/repos/',f'http://127.0.0.1:{puerto}/repos/'))
u=base+'/addons21/anki_viaje/user_files';os.makedirs(u,exist_ok=True)
if not os.path.exists(u+'/nube.json'):json.dump({'repo':'x/y','key':'k','auto':False},open(u+'/nube.json','w'))
import aqt
from aqt.profiles import ProfileManager
from pathlib import Path
nuevo=not os.path.exists(base+'/prefs21.db')
pm=ProfileManager(Path(base));pm.setupMeta()
if nuevo:pm.setLang('es') if hasattr(pm,'setLang') else 0;pm.create('Usuario 1')
app=aqt._run(['anki','-b',base,'-p','Usuario 1'],exec=False)
from aqt import mw
def espera(f,t=60):
    t0=time.time()
    while time.time()-t0<t:
        app.processEvents();time.sleep(.01)
        if f():return True
    return False
assert espera(lambda:mw.col and mw.state=='deckBrowser')
import anki_viaje as V
M=[]
V.showInfo=lambda t,**k:M.append(['info',t]);V.showWarning=lambda t,**k:M.append(['aviso',t]);V.tooltip=lambda t,**k:M.append(['tip',t])
antes=mw.col.db.scalar('select count() from revlog')
if accion=='manda':V._mandar_mazo('MIR',0,5)
elif accion in('recoge','auto'):V.revisar_nube(manual=accion=='recoge')
elif accion=='todo':V.revisar_nube(despues=lambda:V._mandar_mazo('MIR',0,5))
espera(lambda:False,.5);assert espera(lambda:not V._nube_ocupada and not mw.progress.busy());espera(lambda:False,1.5);espera(lambda:not V._nube_ocupada)
r={'nuevos':mw.col.db.scalar('select count() from revlog')-antes,'msgs':M,'reg':{k:[v['applied'],len(v['skipped'])] for k,v in V.core.load_registry(V._registry_path())['exports'].items()},'por_marcar':V.nube.leer(V.NUBE).get('por_marcar',{}),'ok':mw.col.db.scalar('pragma integrity_check')}
mw.col.close();print('\n@@'+json.dumps(r,ensure_ascii=False),flush=True);os._exit(0)
