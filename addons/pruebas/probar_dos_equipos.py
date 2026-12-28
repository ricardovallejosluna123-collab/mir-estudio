"""PC + laptop + iPhone con la colección real (copia). Uso: probar_dos_equipos.py <collection.anki2> <carpeta> <python con aqt>"""
import json,os,shutil,subprocess,sys,time,urllib.request as U
COL,W,PY=sys.argv[1:4];A=os.path.dirname(os.path.abspath(__file__));P='8791'
shutil.rmtree(W,ignore_errors=True)
for e in 'PC','LAP':
    os.makedirs(f'{W}/{e}/Usuario 1');shutil.copytree(A+'/../anki_viaje',f'{W}/{e}/addons21/anki_viaje');shutil.copy(COL,f'{W}/{e}/Usuario 1/collection.anki2')
gh=subprocess.Popen([sys.executable,A+'/github_falso.py',P]);time.sleep(1);mal=0
def eq(e,x):
    o=subprocess.run([PY,A+'/equipo.py',f'{W}/{e}',P,x],capture_output=True,text=True,timeout=240,env={**os.environ,'QT_QPA_PLATFORM':'offscreen','QTWEBENGINE_DISABLE_SANDBOX':'1'})
    if '\n@@' not in o.stdout:print(o.stdout[-1500:],o.stderr[-3000:]);raise SystemExit('se cayó')
    return json.loads(o.stdout.split('\n@@')[1])
def put(r,**d):U.urlopen(U.Request(f'http://127.0.0.1:{P}/{r}',json.dumps(d).encode(),method='PUT'))
est=lambda:json.load(U.urlopen(f'http://127.0.0.1:{P}/_estado'))
def ok(n,c,x=''):
    global mal;mal+=not c;print('✅' if c else '❌',n,x)
def sinc(a,b):  # AnkiWeb: el último cambio pasa al otro equipo
    for s in '-wal','-shm':
        if os.path.exists(f'{W}/{b}/Usuario 1/collection.anki2'+s):os.remove(f'{W}/{b}/Usuario 1/collection.anki2'+s)
    shutil.copy(f'{W}/{a}/Usuario 1/collection.anki2',f'{W}/{b}/Usuario 1/collection.anki2')
def iphone(eid,ans):put('_pon',n=f'repasos/{eid}.json',t=json.dumps({'format':'anki-viaje-repasos','version':1,'export_id':eid,'deck':'MIR','created':1,'crono':{},'notas':[],'answers':ans}))
try:
    r=eq('PC','manda');e=est();i=e['info'];E=i['export_id'];rg=json.loads(e['archivos'][f'registros/{E}.json'])
    ok('la PC manda mazo y registro',rg['count']==i['n'] and set(rg['expected_reps'])==set(map(str,i['cids'])),f"{i['n']} tarjetas · registro {len(e['archivos'][f'registros/{E}.json'])//1024} KB")
    c=[int(x) for x in i['cids']];t=int(time.time()*1000)-3600000
    L=[{'cid':c[k],'ease':1 if k%5==0 else 3,'ms':9000,'at':t+k*20000} for k in range(20)]+[{'cid':c[0],'ease':3,'ms':9000,'at':t+900000}]
    iphone(E,L);r=eq('LAP','auto');ok('la LAPTOP recoge un mazo que mandó la PC',r['nuevos']==21 and r['reg'][E]==[21,0],r['msgs'][-1][1][:70])
    ok('deja dicho que ya las aplicó',json.loads(est()['archivos'][f'registros/{E}.json'])['hechas']==21 and not r['por_marcar'])
    r=eq('LAP','recoge');ok('volver a mirar no repite',r['nuevos']==0,r['msgs'])
    r=eq('PC','todo');ok('PC SIN sincronizar: avisa, no aplica dos veces ni manda mazo',r['nuevos']==0 and 'Sincronizar' in r['msgs'][0][1] and est()['info']['export_id']==E,r['msgs'][0][1][:95].replace('\n',' '))
    r=eq('PC','auto');ok('no repite el aviso',r['nuevos']==0 and not r['msgs'])
    sinc('LAP','PC');r=eq('PC','todo');j=est()['info'];ok('PC sincronizada: en silencio, y el mazo nuevo ya las cuenta',r['nuevos']==0 and r['reg'][E]==[21,0] and j['export_id']!=E and j['aplicadas'][E]==21,[m[1][:60] for m in r['msgs']])
    L+=[{'cid':c[0],'ease':3,'ms':5000,'at':t+1500000}]+[{'cid':c[k],'ease':3,'ms':5000,'at':t+1500000+k*9000} for k in range(20,26)]
    iphone(E,L);r=eq('PC','auto');ok('siguen llegando: la PC aplica solo las 7 nuevas',r['nuevos']==7 and r['reg'][E]==[28,0],r['reg'][E])
    sinc('PC','LAP');r=eq('LAP','auto');ok('y la laptop las reconoce',r['nuevos']==0 and r['reg'][E]==[28,0])
    # sin internet al marcar
    L+=[{'cid':c[k],'ease':3,'ms':5000,'at':t+2000000+k*9000} for k in range(30,33)];iphone(E,L);r=eq('LAP','auto');ok('3 más en la laptop',r['nuevos']==3)
    # mazo desconocido
    iphone('ffffffffffff',[{'cid':c[40],'ease':3,'ms':5000,'at':t+3000000}]);r=eq('LAP','todo');ok('mazo desconocido: avisa y no toca nada',r['nuevos']==0 and any(m[0]=='aviso' and 'no reconoce' in m[1] for m in r['msgs']),r['msgs'][0][1][:80])
    r=eq('LAP','auto');ok('solo avisa una vez',not [m for m in r['msgs'] if m[0]=='aviso']);r=eq('LAP','recoge');ok('a mano, vuelve a avisar',any(m[0]=='aviso' for m in r['msgs']))
    iphone('eeeeeeeeeeee',L[:20]);put('_borra',n='repasos/ffffffffffff.json');r=eq('LAP','recoge');ok('desconocido pero ya aplicado: silencio',not [m for m in r['msgs'] if m[0]=='aviso'],r['msgs'])
    put('_cae',v=True);r=eq('LAP','auto');ok('GitHub caído: no rompe nada',r['nuevos']==0 and r['ok']=='ok',r['msgs'])
finally:gh.kill()
print('FALLOS:',mal)
