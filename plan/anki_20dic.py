import re,json
h=open('plan/plan_v100_live.html').read();dec=json.JSONDecoder();new=h;n=0
V='Plan aprobado el 20 dic (retención 80 %, 7 tarjetas activas por bloque y el resto en reserva). '
R=' Sin tope de repasos. Por especialidad, empezando por el mazo más pesado.'
def f(k,t):
    i=t['id'][11:]
    if i=='ankivac' and k=='2026-12-19': return 'Anki: desde mañana, retención al 80 %, 0 nuevas el 20 y 20 al día desde el 21',V.strip()
    if i=='ankivuelta': return 'Anki: desde mañana, 50 nuevas','Fin de las vacaciones AMIR. '+V.strip()
    if i=='control' and 'nuevas' in t['sub']:
        return t['tx'],t['sub'].replace('(60 en diciembre, 65 desde enero)','(50 desde el 7 ene)').replace('Si el Anki pasó de 4 h 30 al día, la semana siguiente las nuevas bajan a 40.','Si el Anki pasó de 5 h 30 al día, la semana siguiente las nuevas bajan a 40 (el mínimo).')
    if i!='anki' or k in('2026-12-19','2026-12-25','2027-03-12'): return None
    P='Anki · todas las vencidas + '
    if k=='2026-12-20': return 'Anki · todas las vencidas (0 nuevas)',V+'Hoy solo limpiar el atraso.'+R
    if k<='2026-12-26': return P+'20 nuevas',V+('Hoy se mira si se sube a 40 desde mañana: 0 vencidas y menos de 4 h al día.' if k=='2026-12-26' else 'Digestivo 8 · Cardio 5 · Neumo 3 · Gine 3 · Nefro 1.')+R
    if k<='2027-01-06': return P+'40 nuevas',V+'40 si el 26 dic no había vencidas y el Anki bajó de 4 h al día; si no, se sigue en 20.'+R
    if k<='2027-02-19': return P+'50 nuevas',V+'Si pasa de 5 h 30 al día, 40 (el mínimo). Atraso de nuevas a cero: hacia el 19 feb (26 feb en el peor caso).'+R
    return P+'las nuevas del día anterior',V+'El atraso de nuevas llega a cero hacia el 19 feb (26 feb en el peor caso). Desde entonces solo entran las activas del día anterior (≈ 25). Si el control del viernes dice que aún queda atraso, sigue en 50.'+R
for m in re.finditer(r'\{"k": "(20\d\d-\d\d-\d\d)"',h):
    k=m.group(1)
    if k<'2026-12-19':continue
    o,e=dec.raw_decode(h[m.start():]);raw=h[m.start():m.start()+e]
    for t in o['tasks']:
        r=f(k,t)
        if r and (t['tx'],t['sub'])!=r: t['tx'],t['sub']=r;n+=1
    s=json.dumps(o,ensure_ascii=False)
    if s!=raw: assert new.count(raw)==1;new=new.replace(raw,s)
i=new.index('<b>Anki</b><p>Todas las vencidas');j=new.index('</p>',i)
new=new[:i]+'<b>Anki</b><p>Desde el 20 dic: retención al 80 % y todas las vencidas, sin tope. Nuevas: 0 el 20 dic, 20 al día hasta el 26 (0 el 25), 40 del 27 dic al 6 ene (20 si hay vencidas o pasa de 4 h) y 50 desde el 7 ene (40 si pasa de 5 h 30) hasta quitar el atraso, hacia el 19 feb; después, solo las del día anterior. 7 tarjetas activas por bloque; el resto queda en reserva para la fase de repaso, desde junio.'+new[j:]
a='Sin bloques (el 25 y el 31 dic, 1-2 bloques). Anki normal: vencidas + 90 nuevas.';assert new.count(a)==1
new=new.replace(a,'Sin bloques (el 25 y el 31 dic, 1-2 bloques). Anki normal: vencidas + las nuevas del día.')
open('plan/plan_v101_live.html','w').write(new)
left=set(re.findall(r'[^."]{0,30}\b(?:75|65|90|60) nuevas[^."]{0,20}',new));print(n,left)
ids=re.findall(r'"id": "([^"]+)"',new);print(len(ids),ids==re.findall(r'"id": "([^"]+)"',h),sum(json.loads('['+','.join(re.findall(r'"bn": (\d+)',new))+']'))==sum(json.loads('['+','.join(re.findall(r'"bn": (\d+)',h))+']')))
