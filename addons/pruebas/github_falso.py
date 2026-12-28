"""GitHub simulado (contents + git) para las pruebas de Anki Viaje. Uso: github_falso.py <puerto>"""
import base64,json,sys,hashlib
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
F={};O={};R={};S={'cae':False}
class H(BaseHTTPRequestHandler):
    def log_message(s,*a):pass
    def out(s,c,b,raw=False):
        b=b if raw else json.dumps(b).encode();s.send_response(c);s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b)
    def body(s):return json.loads(s.rfile.read(int(s.headers.get('Content-Length') or 0)) or b'{}')
    def do_GET(s):
        if s.path=='/_estado':return s.out(200,{'archivos':{k:v.decode() for k,v in F.items()},'info':info(),'ramas':list(R)})
        if S['cae']:return s.out(500,{})
        p,_,q=s.path.partition('?');raw='raw' in (s.headers.get('Accept') or '')
        if '/contents/' not in p:return s.out(200,{'private':True})
        n=p.split('/contents/')[1]
        if 'ref=' in q:return s.out(404,{})
        if n in F:
            return s.out(200,F[n],True) if raw else s.out(200,{'sha':sha(F[n]),'content':base64.encodebytes(F[n]).decode()})
        L=[{'name':k.split('/')[-1],'sha':sha(v)} for k,v in F.items() if k.startswith(n+'/')]
        return s.out(200,L) if L else s.out(404,{})
    def do_PUT(s):
        b=s.body()
        if s.path=='/_pon':F[b['n']]=b['t'].encode();return s.out(200,{})
        if s.path=='/_borra':F.pop(b['n'],None);return s.out(200,{})
        if s.path=='/_cae':S['cae']=b['v'];return s.out(200,{})
        if S['cae']:return s.out(500,{})
        n=s.path.split('/contents/')[1]
        if n in F and b.get('sha')!=sha(F[n]):return s.out(409,{})
        F[n]=base64.b64decode(b['content']);s.out(200,{})
    def do_POST(s):
        b=s.body()
        if S['cae']:return s.out(500,{})
        if s.path.endswith('/git/refs'):R[b['ref'].split('/')[-1]]=b['sha'];return s.out(201,{})
        k='o%d'%len(O);O[k]=b;s.out(201,{'sha':k})
    def do_PATCH(s):
        b=s.body();r=s.path.split('/')[-1]
        if r not in R:return s.out(422,{})
        R[r]=b['sha'];s.out(200,{})
sha=lambda b:hashlib.sha1(b).hexdigest()
def info():
    if 'mazo' not in R:return None
    t={x['path']:x['sha'] for x in O[O[R['mazo']]['tree']]['tree']};g=lambda n:json.loads(base64.b64decode(O[t[n]]['content']))
    m=g('mazo.json');return {**g('info.json'),'cids':[c['cid'] for c in m['cards']],'media':len(m['media'])}
ThreadingHTTPServer(('127.0.0.1',int(sys.argv[1])),H).serve_forever()
