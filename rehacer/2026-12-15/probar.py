import sys,shutil,re,json
sys.path.insert(0,'/home/claude/mir-estudio/addons/importador_claude'); import nucleo
from anki.collection import Collection
shutil.copy('/home/claude/t/an.anki2','/home/claude/t/r.anki2'); c=Collection('/home/claude/t/r.anki2')
L=json.load(open('falladas_99.json')); g=lambda x:(lambda k:(k.reps,k.due,k.ivl,k.did,k.queue))(c.get_card(x['cid'])); bef=[g(x) for x in L]; img=lambda h:set(re.findall(r'src="([^"]+)"',h)); ib=[img(x['f']+x['b']) for x in L]
for f in('anki_REHECHAS_tanda1_15dic','anki_REHECHAS_tanda2_15dic'):
    for s in('.txt','_nuevas.txt'): print(f+s,nucleo.importar(c,f+s)[1])
print('susp',nucleo.suspender_marcadas(c)); bad=0
for j,x in enumerate(L):
    n=c.get_note(x['nid'])
    if (g(x)!=bef[j] and 'fusionada_suspender' not in n.tags) or 'rehecha_15dic' not in n.tags or {'leech','marked'}&set(n.tags) or ib[j]-img(n.fields[0]+n.fields[1]): bad+=1; print('REVISAR',j,n.tags,ib[j]-img(n.fields[0]+n.fields[1]))
print('problemas',bad,'total',len(c.find_notes('tag:rehecha_15dic')))
H=''.join('<div class=c>%s<hr>%s</div>'%tuple(c.get_note(L[j]['nid']).fields[:2]) for j in(98,84,79,45,70,29))
open('/home/claude/t/v.html','w').write('<meta charset=utf8><base href="file:///home/claude/mir-estudio/media/"><style>body{columns:3;width:1500px;font:14px sans-serif}.c{break-inside:avoid;border:1px solid #999;padding:10px;margin:6px}img{max-width:100%}</style>'+H)
c.close()
