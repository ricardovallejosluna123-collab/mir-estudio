import sys,warnings;warnings.filterwarnings('ignore');sys.path.insert(0,'/home/claude/mir-estudio/herramientas')
from esquemas import *
from esquemas import R
import pymupdf as fitz
from playwright.sync_api import BrowserType
o=BrowserType.launch
BrowserType.launch=lambda self,**k:o(self,executable_path='/usr/bin/google-chrome',args=['--no-sandbox'],**k)
d=fitz.open(R+'/pdfs/manuales/MnPQMIR20aED_Int.pdf')
def rec(n,p,b): d[p-1].get_pixmap(dpi=230,clip=fitz.Rect(*b)).save(f'{R}/media/{n}.png')
rec('PQ_T10_tabla4_tipos_opiaceos',64,(309,419,555,586));rec('PQ_T10_tabla5_opiaceos',65,(40,62,287,277))
rec('PQ_T10_tabla6_pupilas',65,(40,609,287,681));rec('PQ_T10_recuerda_gripe_opiaceos',65,(309,563,555,639))
rec('PQ_T10_recuerda_feto_opiaceos',66,(40,63,287,180));rec('PQ_T10_tabla7_alcohol_vs_opiaceos',66,(309,62,555,322))
rec('PQ_T10_tabla8_bichos',67,(40,621,287,756));rec('PQ_T10_tabla9_tto_cocaina',68,(40,126,287,268))
rec('PQ_T10_fig7_lesion_cocaina',67,(309,222,555,385))
rec('PQ_T10_fig3_heroina',64,(311,138,554,214));rec('PQ_T10_fig5_cocaina',66,(311,408,554,561));rec('PQ_T10_fig6_crack',67,(42,64,285,217))
tabla('PQ_T10_cuadro_tabaco','Dejar de fumar: los 4 fármacos',['Fármaco','Qué es','Truco'],
 [['Nicotina (parche, chicle)','La **misma** nicotina, sin humo','Sustituye'],['Vareniclina','**Agonista parcial** del receptor de nicotina','Quita el mono y quita el placer de fumar'],['Citisina','**Agonista parcial**, como la vareniclina','La **más reciente**; financiada 1 intento al año'],['Bupropión','**Antidepresivo** que sube la dopamina','NO en **epilepsia** (dato extra)']],
 'Siempre con apoyo: entrevista motivacional o terapia cognitivo-conductual · Cuadro de Claude con datos del manual y del Libro Gordo')
tabla('PQ_T10_cuadro_drogas_final','Cada droga y su dato llave',['Droga','Pupila','Dato llave','Qué haces'],
 [['Opiáceos: intoxicación','**Miosis**','Coma + **respira poco**','**Naloxona**'],['Opiáceos: abstinencia','**Midriasis**','**Bostezos**, lagrimeo, «gripe»','**Metadona** o buprenorfina · clonidina'],['Cocaína','**Midriasis**','Tensión alta + **hormigas bajo la piel**','Benzodiacepinas (sintomático)'],['Éxtasis (MDMA)','Midriasis (dato extra)','Fiesta + **hipertermia** (serotonina)','Sueros · carbón si < 1-2 h'],['Cannabis','–','**Ojos rojos**, boca seca, hambre','Psicoterapia (adicción)'],['LSD y alucinógenos','**Midriasis**','**Oye colores**; flashback','Sintomático (dato extra)'],['Fenciclidina (PCP)','–','Violencia + **nistagmo vertical**','Sintomático']],
 'Cuadro de Claude con datos del manual · «dato extra» = no lo dice el manual')
ojo=lambda x,r:f'<g transform="translate({x},0)"><path d="M20 170 Q240 -10 460 170 Q240 340 20 170Z" fill="#fff" stroke="#7c4a2d" stroke-width="7"/><circle cx="240" cy="165" r="92" fill="#6b8e9e" stroke="#33505c" stroke-width="5"/><circle cx="240" cy="165" r="{r}" fill="#0a0a0a"/><circle cx="268" cy="132" r="11" fill="#fff"/><path d="M20 170 Q240 -40 460 170" fill="none" stroke="#5b3420" stroke-width="13"/></g>'
svg('PQ_T10_ojos_caso9','Ojos del paciente en una sala con poca luz',f'<svg width="1290" height="340" viewBox="0 0 1290 340">{ojo(120,9)}{ojo(690,9)}</svg>','Dibujo de Claude')
dibuja()
import shutil
f=lado('x',['PQ_T10_fig3_heroina','PQ_T10_fig5_cocaina','PQ_T10_fig6_crack'],420);shutil.copy(f,R+'/media/PQ_T10_fotos_heroina_cocaina_crack.png')
f=lado('y',['PQ_T10_recuerda_gripe_opiaceos','PQ_T10_recuerda_feto_opiaceos'],330);shutil.copy(f,R+'/media/PQ_T10_recuerdas_opiaceos.png')
lamina(R+'/bloques/2026-12-30/Lamina_PQ_T10_B4.png','PQ T10 · Bloque 4/4 · Tabaco, opiáceos y más',[('PQ_T10_cuadro_tabaco','[1] Fármacos para dejar de fumar (cuadro de Claude)'),('PQ_T10_tabla4_tipos_opiaceos','[2] Tabla 4: tipos de opiáceos'),('PQ_T10_tabla5_opiaceos','[3] Tabla 5: opiáceos, clínica y tratamiento'),('PQ_T10_tabla6_pupilas','[4] Tabla 6: pupilas'),('PQ_T10_recuerdas_opiaceos','[5] Recuerda: la «gripe» y el recién nacido'),('PQ_T10_tabla7_alcohol_vs_opiaceos','[6] Tabla 7: alcohol contra opiáceos'),('PQ_T10_fotos_heroina_cocaina_crack','[7] Figuras 3, 5 y 6: heroína, cocaína y crack'),('PQ_T10_tabla8_bichos','[8] Tabla 8: «bichos» en psiquiatría'),('PQ_T10_fig7_lesion_cocaina','[9] Figura 7: lesión cerebral por cocaína'),('PQ_T10_tabla9_tto_cocaina','[10] Tabla 9: tratamiento de la cocaína'),('PQ_T10_cuadro_drogas_final','[11] Cuadro final de drogas (cuadro de Claude)'),('PQ_T10_ojos_caso9','[12] Ojos del paciente (pregunta 9)')])
