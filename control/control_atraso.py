"""Control del atraso de nuevas y AVISO DEL PLAN B DE ANKI (pedido de Ricardo, 1 ene 2027: «tenlo siempre presente»).
Uso: python3 control/control_atraso.py <collection.anki2> [AAAA-MM-DD]   (al EMPEZAR cada día y en el análisis del domingo)"""
import sqlite3,sys,datetime as dt,collections as C
H={'2027-01-10':850,'2027-01-17':670,'2027-01-24':545,'2027-01-31':420,'2027-02-07':260,'2027-02-14':200,'2027-02-21':65,'2027-02-28':0}
COL=['2027-02-11','2027-02-18','2027-02-24','2027-02-27'];MIN=180;INI='2027-01-02'
c=sqlite3.connect(sys.argv[1]);c.create_collation('unicase',lambda a,b:(a.lower()>b.lower())-(a.lower()<b.lower()))
hoy=dt.date.fromisoformat(sys.argv[2]) if len(sys.argv)>2 else (dt.datetime.now(dt.timezone(dt.timedelta(hours=-5)))-dt.timedelta(hours=6)).date()
T='(select id from decks where name="MIR" or name like "MIR"||char(31)||"%")'
nue=c.execute(f'select count(*) from cards where queue=0 and did in {T}').fetchone()[0]
m=C.Counter()
for d,s in c.execute(f"select date(r.id/1000-18000-21600,'unixepoch') d,sum(r.time)/60000.0 from revlog r join cards k on k.id=r.cid where r.type<4 and (k.did in {T} or k.odid in {T}) group by d"):m[d]=s
dias=[(hoy-dt.timedelta(k)).isoformat() for k in range(7,0,-1)];dias=[d for d in dias if d>=INI]
comp=sum(m[d]>=MIN for d in dias)
sig=next((k for k in sorted(H) if k>=hoy.isoformat()),None)
print(f'ATRASO · nuevas activas sin ver: {nue}'+(f' · tope del domingo {sig[8:]}/{sig[5:7]}: {H[sig]}' if sig else ''))
print('Anki, últimos días (min):',' · '.join(f'{d[8:]}/{d[5:7]} {m[d]:.0f}' for d in dias) or 'aún sin días del plan')
av=[]
if len(dias)==7 and comp<5:av.append(f'solo {comp} de 7 días con {MIN//60} h o más de Anki (hacen falta 5)')
if hoy.isoformat() in H and nue>H[hoy.isoformat()]+80:av.append(f'{nue-H[hoy.isoformat()]} nuevas por encima del tope de hoy')
if hoy.isoformat()<='2027-02-28':
    if av:print('🔴 RECORDARLE HOY EL PLAN B DE ANKI (control/PLAN_B.md) y que ÉL decida si se aplica:','; '.join(av))
    elif len(dias)<7:print(f'🟡 Semana incompleta ({len(dias)}/7 días): aún no toca decidir el plan B.')
    else:print(f'✅ Plan principal en marcha: {comp}/7 días completos. No hace falta el plan B.')
man=(hoy+dt.timedelta(1)).isoformat()
if man in COL:print(f'🔔 MAÑANA ES COLCHÓN ({man[8:]}/{man[5:7]}): preguntarle HOY si tiene algo importante y si lo usa con 100 nuevas y unas 5 h de Anki. No cambiar nada sin su OK.')
