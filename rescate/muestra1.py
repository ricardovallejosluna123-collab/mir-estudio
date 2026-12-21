"""Rescate de tarjetas atascadas, muestra 1. Actualiza la MISMA tarjeta (mismo identificador): cambia la pregunta por UNA sola y deja todo lo demás debajo."""
import json,re,sqlite3,sys
T=json.load(open('/tmp/w/top40.json'));c=sqlite3.connect('/tmp/w/col.db')
N=[ # pregunta nueva, respuesta corta, clave para no volver a fallar
('Cáncer de pulmón DERECHO con un ganglio SUBCARINAL enfermo. ¿Qué N es?','N2','Cuenta los pasos: 1 = dentro del pulmón (hilio) · 2 = centro del tórax · 3 = cruza al otro lado o sube al cuello.'),
('Fumador con debilidad de piernas que MEJORA al repetir el esfuerzo, arreflexia y boca seca. ¿Qué síndrome es?','EATON-LAMBERT (busca un cáncer microcítico)','Mejora con el uso = Eaton-Lambert. Empeora con el uso = miastenia.'),
('Disnea de esfuerzo. FVC 60 % (normal ≥ 80), FEV1/FVC 0,85 (normal ≥ 0,70) y DLCO 40 % (normal ≥ 80). ¿Qué patrón es?','RESTRICTIVO con DLCO BAJA → enfermedad INTERSTICIAL','Mira primero el cociente: ≥ 0,70 = no es obstructivo. Luego la FVC: baja = restrictivo.'),
('Cáncer de pulmón MICROCÍTICO que cabe en UN SOLO campo de radioterapia. ¿Es enfermedad limitada o diseminada?','LIMITADA','Solo hay una pregunta: ¿cabe en un campo? SÍ = limitada. NO = diseminada.'),
('SARCOIDOSIS con infiltrados en los pulmones y SIN adenopatías hiliares. ¿Qué estadio es?','ESTADIO III','I = solo ganglios · II = los dos · III = solo pulmón · IV = fibrosis.'),
('¿Qué MELANOMA crece en VERTICAL desde el inicio y tiene el PEOR pronóstico?','NODULAR','Nodular = hacia abajo desde el primer día. Los demás se extienden antes en horizontal.'),
('Sobredosis de un ANTIDEPRESIVO: QRS ANCHO, arritmias y convulsiones. ¿Qué grupo tomó?','TRICÍCLICOS (se trata con bicarbonato)','QRS ancho = tricíclico. Queso y crisis hipertensiva = IMAO.'),
('Joven alto y delgado, NO fumador, con neumotórax y BULLAS SUBPLEURALES en los vértices. ¿Qué tipo de enfisema es?','PARASEPTAL','Pegado a la pleura = paraseptal: se rompe y da neumotórax. Fumador = centroacinar. Déficit de alfa-1 = panacinar.'),
('Dolor torácico con ST elevado en II, III y aVF y PULSOS ASIMÉTRICOS. ¿Qué descartas antes de dar fibrinólisis?','DISECCIÓN DE AORTA TIPO A','Infarto inferior + pulsos distintos = la disección tapó la coronaria derecha.'),
('Anemia hemolítica con esquistocitos, plaquetas 20.000 (normal > 150.000), FIEBRE y CONFUSIÓN, con creatinina casi normal. ¿Qué microangiopatía es?','PTT (púrpura trombótica trombocitopénica)','Cerebro y fiebre = PTT. Riñón y niño = SHU.'),
('Persona SANA que en días tiene insuficiencia respiratoria grave, como un SDRA, pero SIN ninguna causa. ¿Qué neumonitis idiopática es?','NEUMONITIS INTERSTICIAL AGUDA (Hamman-Rich)','«Hamman-RICH: se pone malo RÁPIDO y sin motivo».'),
('Asmático con TAPONES MARRONES en el esputo y BRONQUIECTASIAS CENTRALES. ¿Qué enfermedad es?','ASPERGILOSIS BRONCOPULMONAR ALÉRGICA','Asma + tapones marrones + bronquiectasias centrales: siempre esta.'),
('Raspas una placa de PSORIASIS y al final aparecen PUNTITOS DE SANGRE. ¿Cómo se llama ese signo?','ROCÍO HEMORRÁGICO DE AUSPITZ','El orden: vela → lámina → sangre. Auspitz es la sangre.'),
('Nefropatía diabética: ¿qué arteriola del glomérulo CIERRA el iSGLT2?','La AFERENTE (la de entrada)','iSGLT2 cierra la entrada. IECA abre la salida. Los dos bajan la presión del glomérulo.'),
('Enfermedad del pulmón con patrón RESTRICTIVO pero DLCO ALTA. ¿En qué piensas?','HEMORRAGIA ALVEOLAR','La sangre dentro del alvéolo atrapa el monóxido de carbono: por eso la DLCO sube.'),
('Neumonía intersticial DESCAMATIVA: ¿qué célula llena el lavado broncoalveolar?','MACRÓFAGOS cargados de pigmento','DEscamativa = DEl fumador: macrófagos «sucios» de humo.'),
('Toma SERTRALINA y le añaden LINEZOLID. A las horas: agitación, temblor, FIEBRE y confusión. ¿Qué síndrome es?','SÍNDROME SEROTONINÉRGICO','El linezolid actúa como un IMAO. Si el culpable es un antipsicótico → neuroléptico maligno.'),
('¿Qué antidepresivo puede subir la TENSIÓN ARTERIAL: la sertralina o la venlafaxina?','VENLAFAXINA (inhibe también la noradrenalina)','Más NORadrenalina = más acelerado: tensión y sudor.'),
('Mujer de 30 años con fiebre, dolor de tobillos, ERITEMA NODOSO y ADENOPATÍAS HILIARES bilaterales. ¿Qué síndrome es?','LÖFGREN (sarcoidosis aguda, buen pronóstico)','FAENA: Fiebre, Artritis, Eritema Nodoso, Adenopatías.'),
('NIÑO con síndrome NEFRÓTICO puro y microscopio óptico NORMAL. ¿Qué glomerulonefritis es?','CAMBIOS MÍNIMOS (corticoides)','Niño + nefrótico + óptico normal. Lo único que se ve es el borramiento de los pedicelos, con el electrónico.'),
('¿La DISNEA PAROXÍSTICA NOCTURNA es un criterio MAYOR o MENOR de Framingham?','MAYOR','Izquierdo = pulmón: crepita, despierta, encharca y galopa. Los cuatro son mayores.'),
('Enfisema COMPENSADOR, LOBAR CONGÉNITO, VALVULAR y de McLEOD: ¿destruyen la pared del alvéolo?','NO, solo la hiperinsuflan','Enfisema verdadero = destrucción de la pared. Estos cuatro solo llevan el nombre.'),
('EPOC con cianosis, PaCO₂ ALTA (normal 35-45 mmHg) y POLIGLOBULIA. ¿Predomina la bronquitis crónica o el enfisema?','BRONQUITIS CRÓNICA','Azul = bronquitis: retiene CO₂ y espesa la sangre. Rosado = enfisema: sopla.'),
('Acidosis con anión GAP ALTO, glucemia y cetonas normales, y OSMOL GAP de 30 (normal < 15). ¿Qué sospechas?','METANOL o ETILENGLICOL','Osmol gap alto = hay algo de más en la sangre: un alcohol tóxico.'),
('Radiografía: ATELECTASIA del lóbulo superior derecho con el borde en forma de «S» invertida. ¿Qué debes sospechar?','CÁNCER DE PULMÓN que tapa el bronquio (signo de GOLDEN)','La curva de la «S» es la masa.'),
('Masa costal indolora, diagnosticada de CONDROMA (benigno). ¿La vigilas o la extirpas?','SE EXTIRPA entera, con márgenes','Benigno, pero puede confundirse con un condrosarcoma. No se vigila.'),
('SCASEST con dolor que NO CEDE a pesar del tratamiento. ¿Qué riesgo tiene?','MUY ALTO → coronariografía en menos de 2 horas','Muy alto = se está muriendo ahora: tensión, pulmón, ritmo o dolor que no cede.'),
('Hipertensa que toma ATENOLOL y se queda EMBARAZADA. ¿Lo mantienes?','NO: se evita en el embarazo','Atenolol: cuidado con el embarazo y con la insuficiencia renal.'),
('Antidepresivo TRICÍCLICO que da mucho SUEÑO: ¿amitriptilina o nortriptilina?','AMITRIPTILINA','Sedantes: amitriptilina, clomipramina y doxepina. Las que llevan «nor» o «des» activan.'),
('Síndrome de LÖFGREN típico: fiebre, artralgias, eritema nodoso y adenopatías hiliares. ¿Hace falta BIOPSIA?','NO suele hacer falta','El cuadro completo ya da el diagnóstico de sarcoidosis aguda.')]
S='<div style="font-weight:bold;font-size:1.05em;background:#f4f9d8;border-left:5px solid #a6c000;padding:6px 10px;border-radius:4px;color:#141614">%s</div><div style="margin:8px 0">🧠 <b>Para no volver a fallarla:</b> %s</div>'
def fila(o,n):
    f,g,t,=c.execute('select flds,guid,tags from notes where id=?',(o['nid'],)).fetchone();p,b=f.split('\x1f')
    m=re.match(r'<div style="text-align:left"><div style="font-weight:bold[^"]*">(.*?)</div>(?=<(?:ul|div|br|img))(?!<div style="margin:2px)(.*)</div>\s*$',b,re.S)
    if m and m[1].count('<div')!=m[1].count('</div>'):
        i=b.index('>',b.index('font-weight:bold'))+1;d=1;j=i
        while d: 
            a=re.search(r'<div|</div>',b[j:]);j+=a.end();d+=1 if a[0]=='<div' else -1
        cab,rest=b[i:j-6],b[j:]
    elif m: cab,rest=m[1],m[2]+'</div>'
    else:
        i=b.index('>',b.index('font-weight:bold'))+1;d=1;j=i
        while d:
            a=re.search(r'<div|</div>',b[j:]);j+=a.end();d+=1 if a[0]=='<div' else -1
        cab,rest=b[i:j-6],b[j:]
    nuevo='<div style="text-align:left">'+S%(n[1],n[2])+'<hr><div style="font-size:.92em"><b>Lo demás de esta tarjeta</b><div style="margin:2px 0 6px;color:#666">Antes te la preguntaba así: '+re.sub(r'<img[^>]+>','',p)+'</div>'+cab+rest
    im=lambda x:sorted(re.findall(r'src="([^"]+)"',x));img=''.join(re.findall(r'<img[^>]+>',p))
    assert im(p+b)==im(img+nuevo),(o['preg'][:40],im(p+b),im(nuevo)); nuevo+='</div>' if nuevo.count('<div')>nuevo.count('</div>') else ''
    assert nuevo.count('<div')==nuevo.count('</div>'),(o['preg'][:50],nuevo.count('<div'),nuevo.count('</div>'))
    tg=' '.join([x for x in t.split() if x!='leech']+['rescate1']);return [n[0]+img,nuevo.replace('\n',' ').replace('\t',' '),tg,o['mazo'],g]
R=[fila(o,n) for o,n in zip(T[:30],N)]
if __name__=='__main__':
    q='"'
    with open('anki_RESCATE_1_30_tarjetas.txt','w',encoding='utf-8') as w:
        w.write('#separator:tab\n#html:true\n#notetype:Basic\n#deck column:4\n#tags column:3\n#guid column:5\n')
        for r in R: w.write('\t'.join('"'+x.replace('"','""')+'"' for x in r)+'\n')
    print(len(N),len(R))
