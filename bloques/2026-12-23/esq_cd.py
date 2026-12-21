import sys,math;sys.path.insert(0,'/home/claude/mir-estudio/herramientas')
from esquemas import *; from figs import saca; from anotar import anotar; from PIL import Image
saca('CD',129,2,'CD_T10_tabla2_embolia_trombosis');saca('CD',77,1,'CD_T6_fig4_algoritmo');saca('CD',82,1,'CD_T6_fig8_CHA2DS2VA');saca('CD',86,1,'CD_T6_fig15_ECG_torsades_completo');saca('CD',82,3,'CD_T6_tabla2_respuesta_adenosina')
tabla('CD_T10_cuando_operar_aneurisma','Aneurismas: ¿cuándo se opera?',['','Diámetro','Cómo'],[['AORTA ABDOMINAL','**≥ 55 mm** (mujer ≥ 50), síntomas o ≥ 10 mm/año','Abierta, o **EVAR** si alto riesgo'],['AORTA ASCENDENTE','**≥ 55 mm**','Cirugía: tubo (con válvula si está mal)'],['… con MARFAN','**≥ 50 mm** (45 si alto riesgo)','Cirugía'],['… si ya operas la VÁLVULA AÓRTICA','**≥ 45 mm**','Válvula + aorta'],['AORTA DESCENDENTE','**≥ 55 mm** o síntomas','**TEVAR** (endoprótesis)'],['POPLÍTEA','> 20 mm o síntomas','Cirugía. No se rompe: **TROMBOSA y EMBOLIZA**']])
tabla('CD_T10_claudicacion_donde','¿Dónde duele y dónde está el tapón?',['Duele','Tapón','Pista'],[['GLÚTEO y MUSLO','Aorta-ilíacas = **LERICHE**','**Impotencia** y **SIN pulso femoral**'],['PANTORRILLA','**Femoropoplítea** (la más frecuente)','Femoral sí, poplíteo no'],['PIE','Distal (tibiales)','Diabético o Buerger; peor pronóstico']],'Fontaine: I nada · IIa > 150 m · IIb < 150 m · III dolor en reposo · IV úlceras. Se revasculariza en IIb incapacitante, III y IV.')
def tira(y,t,pista,col,f):
    d='M';x=0
    while x<=760: d+=f'{x+15:.0f},{y+f(x):.1f} L';x+=2
    return f'<rect x="10" y="{y-55}" width="770" height="100" fill="#fff5f5" stroke="#fecaca"/><path d="{d[:-2]}" fill="none" stroke="#111" stroke-width="2.4"/><text x="800" y="{y-14}" font-size="25" font-weight="bold" fill="{col}">{t}</text><text x="800" y="{y+18}" font-size="19">{pista}</text>'
def g(x,c,w,a): return a*math.exp(-((x-c)/w)**2)
def qs(x,ps,w=3,a=-45,T=-9): return sum(g(x,p,w,a)+g(x,p+w*2.2,w,10)+g(x,p+30,10,T) for p in ps)
fa=[30,85,175,235,345,400,500,545,650,720]
def FA(x): return qs(x,fa)+2.5*math.sin(x/3.1)+2*math.sin(x/4.7)
def FL(x): return qs(x,range(40,780,96),T=0)+9*(((x+20)%48)/48*2-1)
def TP(x): return qs(x,range(30,780,58),T=-8)
def TV(x): return -34*math.sin(x*2*math.pi/62)+6*math.sin(x*4*math.pi/62)
def TO(x): return -42*math.sin(x*math.pi/250)*math.sin(x*2*math.pi/42)
wp=[25,62,130,165,240,275,312,400,436,520,556,600,690,725]
def WP(x): return sum(g(x,p,9+(k%3)*3,-40+(k%3)*8)+g(x,p+18,7,10) for k,p in enumerate(wp))
s=''.join(tira(65+i*112,*a) for i,a in enumerate([('FIBRILACIÓN AURICULAR','Estrecha e IRREGULAR, sin ondas P','#b91c1c',FA),('FLÚTER','Estrecha y regular: DIENTES DE SIERRA','#1d4ed8',FL),('PAROXÍSTICA (TPSV)','Estrecha y REGULAR, sin P visible','#15803d',TP),('VENTRICULAR (TV)','ANCHA y REGULAR','#c2410c',TV),('TORSADES','ANCHA y se RETUERCE: QT largo','#7e22ce',TO),('WPW + FA','ANCHA, IRREGULAR y > 200: no frenar','#be185d',WP)]))
svg('CD_T6_seis_taquicardias','Las 6 taquicardias, de un vistazo','<div class="r"><div class="k"><div class="c"><svg width="1260" height="690" viewBox="0 0 1260 690">'+s+'</svg></div></div></div>','Dibujos simplificados. Antes de mirar el nombre: si está INESTABLE → cardioversión eléctrica (sin pulso → desfibrilar).')
flujo('CD_T6_FA_cardiovertir','FA estable: ¿puedo cardiovertir ya?',['[g]¿Cuánto tiempo lleva?',[['[v]**MENOS de 24 h**','[v]Cardiovertir ya'],['[r]**24 h o más, o NO SE SABE**',[['[a]Anticoagular **3 SEMANAS**'],['[a]Eco **TRANSESOFÁGICA** sin trombos']],'[v]Cardiovertir']],'[m]Después: anticoagular **4 SEMANAS** más. Y para siempre si CHA₂DS₂-VA ≥ 2'],'Corazón sano: flecainida o propafenona. Corazón enfermo: amiodarona. Inestable: eléctrica sin esperar.')
dibuja();M=R+'/media/';D='/home/claude/mir-estudio/bloques/2026-12-23/'
r,b,o='#dc2626','#2563eb','#ea580c'
def an(n,L):
    w,h=Image.open(M+n+'.png').size
    anotar(M+n+'.png',M+n+'_anotada.png',[(i+1,c,(x*w,y*h),(X*w,Y*h),t) for i,(c,x,y,X,Y,t) in enumerate(L)])
an('CD_T10_MIR2024_11_TC',[(r,.70,.30,.555,.47,'Línea oscura DENTRO del cayado: separa las DOS LUCES'),(b,.15,.85,.30,.66,'Líquido en la pleura')])
an('CD_T10_MIR2021_13_TC',[(b,.10,.30,.395,.36,'Aorta ascendente: una sola luz, sana'),(r,.90,.62,.550,.52,'Aorta DESCENDENTE: línea que separa dos luces = TIPO B')])
an('CD_T10_MIR2020_12_TC',[(r,.30,.25,.48,.52,'AORTA muy dilatada, con contraste'),(o,.85,.45,.60,.62,'SANGRE fuera de la aorta: hematoma en el retroperitoneo')])
an('CD_T6_MIR2026_11_ECG',[(r,.20,.97,.225,.86,'Ondas F: DIENTES DE SIERRA (II, III y aVF)'),(b,.50,.30,.55,.20,'QRS ESTRECHO')])
an('CD_T6_MIR2021_22_ECG',[(r,.13,.32,.21,.47,'Distancias entre QRS todas DISTINTAS'),(b,.90,.98,.93,.90,'Sin ondas P; QRS ESTRECHO')])
an('CD_T6_fig18_Brugada',[(r,.22,.62,.075,.50,'V2: ST elevado que BAJA en pendiente («aleta de tiburón»)'),(b,.22,.08,.07,.20,'V1: lo mismo')])
lamina(D+'Lamina_CD_T10_R1.png','CD T10 · Repaso · Aorta y arterias',[('CD_T10_cuando_operar_aneurisma','[1] ¿Cuándo se opera?'),('CD_T10_MIR2024_11_TC','[2] TC de la pregunta 7'),('CD_T10_MIR2021_13_TC','[3] TC de la pregunta 8'),('CD_T10_tabla2_embolia_trombosis','[4] Embolia o trombosis (tabla 2)'),('CD_T10_claudicacion_donde','[5] ¿Dónde duele?'),('CD_T10_MIR2020_12_TC','[6] TC de la pregunta 9')])
lamina(D+'Lamina_CD_T6_R1.png','CD T6 · Repaso 1 · FA y flúter',[('CD_T6_seis_taquicardias','[1] Las 6 taquicardias'),('CD_T6_fig4_algoritmo','[2] Algoritmo (figura 4)'),('CD_T6_MIR2021_22_ECG','[3] ECG de la pregunta 8'),('CD_T6_FA_cardiovertir','[4] ¿Puedo cardiovertir?'),('CD_T6_fig8_CHA2DS2VA','[5] CHA₂DS₂-VA (figura 8)'),('CD_T6_MIR2026_11_ECG','[6] ECG de la pregunta 7')])
lamina(D+'Lamina_CD_T6_R2.png','CD T6 · Repaso 2 · TPSV, WPW, TV y QT',[('CD_T6_seis_taquicardias','[1] Las 6 taquicardias'),('CD_T6_tabla2_respuesta_adenosina','[2] Qué hace la adenosina (tabla 2)'),('CD_T6_fig13_ECG_FA_preexcitada_sinpie','[3] ECG de la pregunta 7'),('CD_T6_tabla3_QT_largo_adquirido','[4] QT largo adquirido (tabla 3)'),('CD_T6_fig15_ECG_torsades_completo','[5] ECG de la pregunta 11'),('CD_T6_fig18_Brugada','[6] ECG de la pregunta 13')])
def pega(F,out,w):
    I=[Image.open(f).convert('RGB') for f in F];I=[i.resize((w,i.height*w//i.width)) for i in I]
    x=Image.new('RGB',(len(I)*(w+10),max(i.height for i in I)),'white')
    for q,i in enumerate(I): x.paste(i,(q*(w+10),0))
    x.save(out)
pega([D+f'Lamina_{n}.png' for n in('CD_T10_R1','CD_T6_R1','CD_T6_R2')],'/tmp/w/v.png',660)
pega([M+n+'_anotada.png' for n in('CD_T10_MIR2024_11_TC','CD_T10_MIR2021_13_TC','CD_T10_MIR2020_12_TC')],'/tmp/w/v1.png',600)
pega([M+n+'_anotada.png' for n in('CD_T6_MIR2026_11_ECG','CD_T6_MIR2021_22_ECG','CD_T6_fig18_Brugada')],'/tmp/w/v2.png',700)
