"""Imágenes libres de Wikimedia Commons, con autor y licencia.
  python3 commons.py buscar "tension pneumothorax x-ray" [n]     -> lista + hoja /tmp/w/com.png
  python3 commons.py bajar "File:Nombre.jpg" NOMBRE_EN_MEDIA     -> media/NOMBRE_EN_MEDIA.png y apunta el crédito en media/CREDITOS.md
Va despacio a propósito (límite de Wikimedia): si da 429, espera lo que pide."""
import sys,json,re,time,io,urllib.request,urllib.parse,urllib.error
from PIL import Image,ImageDraw
UA={'User-Agent':'EstudioMIR/1.0 (https://github.com/ricardovallejosluna123-collab; uso personal de estudio)'}
M='/home/claude/mir-estudio/media/'
def get(u):
    for i in range(6):
        try: r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read();time.sleep(1.2);return r
        except urllib.error.HTTPError as e:
            if e.code not in(429,503): raise
            time.sleep(int(e.headers.get('retry-after') or 10)+2)
    raise SystemExit('Wikimedia sigue limitando: probar más tarde')
def info(**k):
    q=dict(action='query',format='json',maxlag=5,prop='imageinfo',iiprop='url|size|mime|extmetadata',iiurlwidth=960,**k)
    L=[]
    for i in range(8):
        d=json.loads(get('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(q)))
        if 'error' not in d: break
        time.sleep(6+3*i)
    else: raise SystemExit('Buscador de Commons saturado: probar más tarde')
    for p in sorted(d.get('query',{}).get('pages',{}).values(),key=lambda p:p.get('index',0)):
        if 'imageinfo' not in p: continue
        i=p['imageinfo'][0];m=i.get('extmetadata',{});t=lambda x:re.sub('<[^>]+>|\\s+',' ',m.get(x,{}).get('value','')).strip()
        L.append(dict(titulo=p['title'],url=i['url'],mime=i['mime'],w=i['width'],h=i['height'],bytes=i['size'],lic=t('LicenseShortName'),autor=t('Artist')[:120],desc=t('ImageDescription')[:220],pag=i['descriptionurl']))
    return L
def img(x):
    im=Image.open(io.BytesIO(get(x['url'])));return im.convert('RGB')
if __name__=='__main__':
    if sys.argv[1]=='buscar':
        n=int(sys.argv[3]) if len(sys.argv)>3 else 6;R=[x for x in info(generator='search',gsrsearch=sys.argv[2]+' filetype:bitmap',gsrnamespace=6,gsrlimit=n) if x['bytes']<9e6 and x['mime'] in('image/jpeg','image/png')]
        o=Image.new('RGB',(480*3,400*((len(R)+2)//3) or 10),'white');d=ImageDraw.Draw(o)
        for k,x in enumerate(R):
            print(k,x['titulo'],'|',x['lic'],'|',x['autor'][:40],'|',x['w'],x['h'],'|',x['desc'][:130]);i=img(x);i.thumbnail((470,375));o.paste(i,(k%3*480,k//3*400+16));d.text((k%3*480,k//3*400+2),str(k)+' '+x['titulo'][5:70],fill='red')
        o.save('/tmp/w/com.png')
    else:
        x=info(titles=sys.argv[2])[0];i=img(x);i.thumbnail((1600,1600));i.save(M+sys.argv[3]+'.png');open(M+'CREDITOS.md','a').write(f"- {sys.argv[3]}.png: {x['titulo']} · {x['autor']} · {x['lic']} · {x['pag']}\n");print(i.size,x['lic'],x['autor'])
