import sys;sys.path.insert(0,'/home/claude/mir-estudio/herramientas')
from anotar import anotar
from PIL import Image
M='/home/claude/mir-estudio/media/';s=M+'PQ_T10_ojos_caso9.png';print(Image.open(s).size)
anotar(s,M+'PQ_T10_ojos_caso9_anotada.png',[(1,'#dc2626',(640,130),(392,238),'Pupila puntiforme (miosis), aunque hay poca luz: debería estar grande'),(2,'#2563eb',(640,330),(870,270),'Iris normal: se ve casi entero porque la pupila es mínima'),(3,'#16a34a',(1240,120),(970,238),'Los dos ojos igual: causa tóxica (opiáceos), no una lesión de un lado')])
