from PIL import Image
im=Image.open('/home/claude/mir-estudio/media/DG_T36_cuadro_esofagitis.png').convert('RGB'); W=im.width
# límites de fila: líneas grises claras en la columna x=W//2
ys=[84,130,249,368,488,606,725,844,963,1083]
head=im.crop((0,ys[0],W,ys[1]))
P={'reflujo_Barrett':(1,3),'eosinofilica_candida':(3,5),'herpes_CMV':(5,7),'pastillas_radioterapia':(7,9)}
for k,(a,b) in P.items():
    body=im.crop((0,ys[a],W,ys[b])); o=Image.new('RGB',(W,head.height+body.height),'white'); o.paste(head,(0,0)); o.paste(body,(0,head.height))
    o.save(f'/home/claude/mir-estudio/media/DG_T36_par_{k}.png')
