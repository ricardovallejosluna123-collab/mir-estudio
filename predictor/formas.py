import json,re,collections
Q=json.load(open('preguntas.json'))
def parte(q):
    t=re.sub(r'-\n(?=[a-zñáéíóú])','',q['txt']).replace('\n',' ')
    m=re.search(r'(?<!\d)1\. ',t);e=t[:m.start()] if m else t[:400]
    r=re.search(r'Respuesta:? ?(?:correcta, la )?(\d)',t);ops=dict(re.findall(r'(?<![\d.])([1-4])\. (.*?)(?=(?<![\d.])[2-4]\. |$)',t[m.start():])) if m else {}
    return e.strip(),(r and r[1]),ops,t
R=collections.defaultdict(lambda:collections.Counter())
for q in Q:
    e,r,o,t=parte(q);y=q['ano'];g=['TODO']+(['CARDIO'] if q['asig'][:4]=='Card' else [])
    f=[]
    if re.search(r'\d+ (años|meses|semanas|días)\b',e) and re.search(r'(?i)hombre|mujer|var[oó]n|paciente|niñ|joven|lactante|neonato|reci[eé]n nacid|chic|gestante|ni[nñ]o',e): f.append('caso')
    if re.search(r'(?i)imagen|figura',e[:160]): f.append('imagen')
    if re.search(r'FALSA|INCORRECT|\bNO\b|EXCEPTO|MENOS',e): f.append('negativa')
    if re.search(r'(?i)tratamiento|actitud|f[aá]rmaco|conducta|manejo|qué haría|administrar|recomendar|indicad|siguiente paso',e[-260:]): f.append('manejo')
    elif re.search(r'(?i)diagn[oó]stic|sospecha|qué tiene|orienta',e[-260:]): f.append('diagnóstico')
    for x in g:
        R[x]['n',y]+=1
        for k in f: R[x][k,y]+=1
for x in R:
    print(x);[print(f'{k:12s}',*(f"{100*R[x][k,y]/R[x]['n',y]:4.0f}" for y in range(2017,2027))) for k in('caso','imagen','negativa','manejo','diagnóstico')]
if __name__=='__main__':
    for q in sorted([q for q in Q if q['asig'][:4]=='Card'],key=lambda q:(q['tema'],-q['ano'])):
        e,r,o,t=parte(q);e=re.sub(r'(?i)pregunta (vinculada|asociada) a la imagen n?\.?º? ?\d+\.? ?','[IMG] ',e)
        s=e if len(e)<130 else e[:65]+'…'+e[-60:]
        print(q['tema'],str(q['ano'])[2:],q['num'],s,'=>',(o.get(r) or '?')[:75])
