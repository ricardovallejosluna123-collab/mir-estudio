import sqlite3,re,collections,json,sys
db=sqlite3.connect('ankidb/c.db')
decks={r[0]:r[1].replace('\x1f','::') for r in db.execute("select id,name from decks")}
nd={}
for nid,did in db.execute("select nid,did from cards"): nd[nid]=decks.get(did,'')
LAB=r'(?:<b>[A-ZÁÉÍÓÚÑ0-9«¿(][^<:]{1,45}</b>\s*:|<b>[A-ZÁÉÍÓÚÑ0-9«¿(][^<:]{1,45}:</b>|[A-ZÁÉÍÓÚÑ][^:.;<>()]{1,35}:)(?=\s)'
SPL=r'(<br\s*/?>|<li>|</li>|<ul[^>]*>|</ul>|<div[^>]*>|</div>|<p[^>]*>|</p>|<tr>|</tr>|<td[^>]*>|</td>|<th[^>]*>|</th>|<hr>)'
LED=r'(?:^\s*|(?<=[.;])\s*)('+LAB+')'
def fix(back):
    parts=re.split(SPL,back); ch=False
    for i,p in enumerate(parts):
        if i%2==1 or 'Conceptos de esta tarjeta' in p or 'Siglas' in p[:30]: continue
        led=re.findall(LED,p)
        if len(led)>=2:
            q=re.sub(r'(?<=[.;])\s*('+LAB+')', r'<br>• \1', p)
            q=re.sub(r'^\s*('+LAB+')', r'• \1', q)
            if q!=p: parts[i]=q; ch=True
    return ''.join(parts), ch
out=[]
for nid,guid,flds,tags in db.execute("select id,guid,flds,tags from notes"):
    d=nd.get(nid,'')
    if not d.startswith('MIR::'): continue
    f=flds.split('\x1f')
    if len(f)!=2: continue
    nb,ch=fix(f[1])
    if ch: out.append(dict(nid=nid,guid=guid,deck=d,tags=tags.strip(),front=f[0],back=nb,old=f[1]))
print(len(out), collections.Counter(o['deck'].split('::')[1] for o in out))
json.dump(out,open('ankior/old_runon.json','w',encoding='utf-8'),ensure_ascii=False)
