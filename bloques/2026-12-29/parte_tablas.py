# Parte las tablas 2 y 4 de DG T50 en trozos de 1-2 enfermedades (petición de Ricardo, 29 dic)
from PIL import Image
M='/home/claude/mir-estudio/media/'
def parte(o,n,filas):
    I=Image.open(M+o).convert('RGB');k=I.width/900
    t=[I.crop((0,int(a*k),I.width,int(b*k))) for a,b in filas]
    r=Image.new('RGB',(I.width,sum(x.height for x in t)),'white');y=0
    for x in t:r.paste(x,(0,y));y+=x.height
    r.save(M+n)
A='DG_T50_tabla4_dolor_anal.png';C=(22,53)
parte(A,'DG_T50_tabla4a_fugaz_elevador.png',[C,(53,55),(233,465),(735,1042)])
parte(A,'DG_T50_tabla4b_cronico_pudendo.png',[C,(465,735),(1042,1248)])
parte(A,'DG_T50_tabla4c_ulcera_solitaria.png',[C,(53,233)])
B='DG_T50_tabla2_diagnostico_diferencial.png';H=(22,56)
parte(B,'DG_T50_tabla2a_hemorroides_fisura.png',[H,(56,111),(201,240)])
parte(B,'DG_T50_tabla2b_absceso_fistula.png',[H,(111,201)])
