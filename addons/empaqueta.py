"""Rehace todos los .ankiaddon desde el código (addons/<nombre>/) y arma el paquete para otro equipo.
Uso: python3 addons/empaqueta.py salida.zip   · nunca incluye user_files, meta.json, copias _bak ni claves."""
import os,sys,zipfile,json
A=os.path.dirname(os.path.abspath(__file__));P=A+'/paquetes/'
ORDEN=['importador_claude','anki_viaje','temporizador_mir','cronometro_mir','modo_concentracion','auditoria_mir','informe_mir','mando_ps5']+[x for x in ['dos_botones'] if os.path.isdir(A+'/dos_botones')]
def vale(f): return f.endswith(('.py','.json','.md','.html','.css','.js','.png')) and f!='meta.json' and '_bak' not in f
def paquete(n):
    s=A+'/'+n;assert json.load(open(s+'/manifest.json'))['package']==n
    fs=sorted(f for f in os.listdir(s) if os.path.isfile(s+'/'+f) and vale(f))
    with zipfile.ZipFile(P+n+'.ankiaddon','w',zipfile.ZIP_DEFLATED) as z:
        for f in fs: z.write(s+'/'+f,f)
    return P+n+'.ankiaddon'
if __name__=='__main__':
    with zipfile.ZipFile(sys.argv[1],'w',zipfile.ZIP_DEFLATED) as z:
        for i,n in enumerate(ORDEN,1): z.write(paquete(n),f'{i}_{n}.ankiaddon')
        z.write(A+'/LEEME_instalar.txt','LEEME - instalar.txt')
    print(len(ORDEN),'complementos')
