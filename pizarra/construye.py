import json,shutil,os,glob
os.chdir('/home/claude/mir-estudio/pizarra')
j=json.dumps(json.load(open('casos.json')),ensure_ascii=False).replace('<','\\u003c')
os.makedirs('/home/claude/pub/piz/img',exist_ok=True)
open('/home/claude/pub/piz/index.html','w').write(open('plantilla.html').read().replace('/*CASOS*/',j))
for f in glob.glob('img/*.jpg'): shutil.copy(f,'/home/claude/pub/piz/img/')
print(len(os.listdir('/home/claude/pub/piz/img')))
