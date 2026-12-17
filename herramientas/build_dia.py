# uso: python3 build_dia.py FECHA cards1.json cards2.json ...  -> outputs/anki/anki_DIA_FECHA_MIR.txt
import json,sys,os,re
fecha=sys.argv[1]; rows=[]
for f in sys.argv[2:]: rows+=json.load(open(f,encoding='utf-8'))
# sus mazos están numerados (2 dic): MIR::03 Cardiologia, 06 Neumologia, 08 Ginecologia, 13 Nefrologia, 14 Psiquiatria, 16 Otorrinolaringologia, 17 Dermatologia
NUM={'Digestivo':'01 Digestivo','Cardiologia':'03 Cardiologia','Neumologia':'06 Neumologia','Ginecologia':'08 Ginecologia','Nefrologia':'13 Nefrologia','Psiquiatria':'14 Psiquiatria','Otorrinolaringologia':'16 Otorrinolaringologia','Dermatologia':'17 Dermatologia'}
for r in rows:
    p=r[3].split('::')
    if len(p)>1 and p[0]=='MIR' and p[1] in NUM: p[1]=NUM[p[1]]; r[3]='::'.join(p)
out='/mnt/user-data/outputs/anki/anki_DIA_%s_MIR.txt'%fecha
with open(out,'w',encoding='utf-8') as o:
    o.write('#separator:tab\n#html:true\n#notetype:Basic\n#deck column:4\n#tags column:3\n')
    for r in rows: o.write('\t'.join(r)+'\n')
imgs=sorted(set(re.findall(r'src="([^"]+)"',' '.join(r[0]+r[1] for r in rows))))
import glob
miss=[i for i in imgs if not any(os.path.exists(d+'/'+i) for d in glob.glob('media_*'))]
print(out,len(rows),'tarjetas;',len(imgs),'imágenes; faltan:',miss)
