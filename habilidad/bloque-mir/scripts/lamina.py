import sys
from PIL import Image, ImageDraw, ImageFont
# usage: lamina.py out.png "Titulo" img1 "label1" img2 "label2" ...
out,title=sys.argv[1],sys.argv[2]; a=sys.argv[3:]
pairs=list(zip(a[0::2],a[1::2]))
W=1400
try:
  F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',38)
  Ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',46)
except: F=Ft=ImageFont.load_default()
parts=[]
for p,l in pairs:
  im=Image.open(p).convert('RGB')
  s=min(1.0*(W-60)/im.width, 1.6)
  im=im.resize((int(im.width*s),int(im.height*s)))
  parts.append((im,l))
H=110+sum(im.height+110 for im,_ in parts)
c=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(c)
d.rectangle((0,0,W,90),fill=(19,32,31)); d.text((30,20),title,font=Ft,fill='white')
y=110
for im,l in parts:
  d.rectangle((20,y,W-20,y+64),fill=(215,236,233)); d.text((36,y+10),l,font=F,fill=(13,92,85)); y+=80
  c.paste(im,((W-im.width)//2,y)); y+=im.height+30
c.save(out)
print(c.size)
