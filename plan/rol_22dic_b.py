# 22 dic 12:43: Ricardo aprueba quitar el mini simulacro de HOY (queda el del 23).
import json
h=open('plan/plan_v106_live.html',encoding='utf8').read();dec=json.JSONDecoder()
i=h.index('{"k": "2026-12-22"');o,e=dec.raw_decode(h[i:]);n=len(o['tasks'])
o['tasks']=[t for t in o['tasks'] if t['id']!='2026-12-22-mini'];assert len(o['tasks'])==n-1
new=h[:i]+json.dumps(o,ensure_ascii=False)+h[i+e:]
open('plan/plan_v107_live.html','w',encoding='utf8').write(new);print([t['tx'][:50] for t in o['tasks']])
