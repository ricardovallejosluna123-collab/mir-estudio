# anotar.py: flechas numeradas + leyenda debajo. anotar(src,out,[(n,color,(x0,y0),(x1,y1),texto)])
from PIL import Image,ImageDraw,ImageFont
import math
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def anotar(src,out,marcas):
    im=Image.open(src).convert('RGB'); s=im.width/1200; f=ImageFont.truetype(B,int(26*s)); fl=ImageFont.truetype(B,int(25*s))
    lh=int(44*s); c=Image.new('RGB',(im.width,im.height+lh*len(marcas)+int(20*s)),'white'); c.paste(im,(0,0)); d=ImageDraw.Draw(c)
    for i,(n,col,a,b,t) in enumerate(marcas):
        ang=math.atan2(b[1]-a[1],b[0]-a[0]); d.line([a,b],fill=col,width=int(5*s)); h=18*s
        d.polygon([b]+[(b[0]-h*math.cos(ang+k),b[1]-h*math.sin(ang+k)) for k in(.45,-.45)],fill=col)
        for (x,y) in (a,(int(30*s),im.height+int(10*s)+lh*i+lh//2)):
            r=int(19*s); d.ellipse((x-r,y-r,x+r,y+r),fill=col,outline='white',width=2); d.text((x,y),str(n),font=f,fill='white',anchor='mm')
        d.text((int(62*s),im.height+int(10*s)+lh*i+lh//2),t,font=fl,fill='#13201f',anchor='lm')
    c.save(out)
