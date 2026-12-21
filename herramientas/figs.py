# figs.py: localiza figuras y tablas de un manual. python3 figs.py CD 39 57 [hoja.png] → lista + hoja de contacto
# from figs import saca; saca('CD',41,3,'nombre') guarda la figura nº 3 de esa página en media/ a 220 ppp
import sys,os,re,fitz
from PIL import Image,ImageDraw
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
_d={}
def doc(m):
    f={'LGI':'libro_gordo/LGIMIR14aED_Int.pdf','LG':'libro_gordo/LIBRO_GORDO_PREGUNTAS.pdf'}.get(m,'manuales/Mn%sMIR20aED_Int.pdf'%m)
    return _d.setdefault(m,fitz.open(R+'/pdfs/'+f))
def cajas(m,p):
    pg=doc(m)[p-1];r=[]
    for i in pg.get_images(full=True):
        for q in pg.get_image_rects(i[0]): r.append(fitz.Rect(q))
    for q in pg.cluster_drawings(x_tolerance=4,y_tolerance=4): r.append(fitz.Rect(q))
    r=[q&pg.rect for q in r if q.width>60 and q.height>38 and q.width*q.height<.85*pg.rect.width*pg.rect.height]
    ch=True
    while ch:
        ch=False
        for a in range(len(r)):
            for b in range(a+1,len(r)):
                if (r[a]+(-3,-3,3,3)).intersects(r[b]): r[a]|=r[b];del r[b];ch=True;break
            if ch: break
    r.sort(key=lambda q:(q.x0>pg.rect.width/2-20,q.y0));o=[]
    for q in r:
        cap=''
        for b in pg.get_text('blocks'):
            t=re.sub(r'\s+',' ',b[4]).strip()
            if re.match(r'(Figura|Tabla|Imagen) \d+',t) and -6<b[1]-q.y1<26 and b[0]<q.x1 and b[2]>q.x0: cap=t[:110];break
        o.append((q,cap,re.sub(r'\s+',' ',pg.get_textbox(q)).strip()[:70]))
    return o
def saca(m,p,n,nombre,mas=(0,0,0,0),ppp=220):
    q=cajas(m,p)[n-1][0] if isinstance(n,int) else fitz.Rect(n)
    q=q+(-mas[0]-2,-mas[1]-2,mas[2]+2,mas[3]+2)
    f=R+'/media/'+nombre+'.png';doc(m)[p-1].get_pixmap(clip=q,dpi=ppp).save(f);return f
if __name__=='__main__':
    m,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);T=[]
    for p in range(a,b+1):
        for k,(q,c,t) in enumerate(cajas(m,p),1):
            print(f'p{p}#{k} {int(q.width)}x{int(q.height)} | {c or "-"} | {t}')
            x=doc(m)[p-1].get_pixmap(clip=q,dpi=60);T.append((f'{p}#{k}',Image.frombytes('RGB',(x.width,x.height),x.samples)))
    if len(sys.argv)>4 and T:
        W=1500;x=y=h=0;o=Image.new('RGB',(W,6000),'white');d=ImageDraw.Draw(o)
        for n,i in T:
            i.thumbnail((360,260))
            if x+i.width>W: x=0;y+=h+18;h=0
            o.paste(i,(x,y+14));d.text((x+2,y),n,fill='red');x+=i.width+10;h=max(h,i.height)
        o.crop((0,0,W,y+h+16)).save(sys.argv[4])
