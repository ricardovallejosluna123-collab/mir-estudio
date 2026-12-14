# uso: python3 build_import.py salida.txt cards1.json ... (mismo formato que build_dia.py; mazos numerados)
import json,sys,re
NUM={'Cardiologia':'03 Cardiologia','Neumologia':'06 Neumologia','Ginecologia':'08 Ginecologia','Nefrologia':'13 Nefrologia','Psiquiatria':'14 Psiquiatria','Otorrinolaringologia':'16 Otorrinolaringologia','Dermatologia':'17 Dermatologia'}
rows=[]
for f in sys.argv[2:]: rows+=json.load(open(f,encoding='utf-8'))
with open(sys.argv[1],'w',encoding='utf-8') as o:
    o.write('#separator:tab\n#html:true\n#notetype:Basic\n#deck column:4\n#tags column:3\n')
    for r in rows:
        p=r[3].split('::')
        if p[1] in NUM: p[1]=NUM[p[1]]
        o.write('\t'.join([r[0],r[1],r[2],'::'.join(p)])+'\n')
imgs=sorted(set(re.findall(r'src="([^"]+)"',' '.join(r[0]+r[1] for r in rows))))
print(sys.argv[1],len(rows),'tarjetas;',len(imgs),'imágenes')
