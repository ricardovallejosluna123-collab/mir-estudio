import sys,warnings,shutil;warnings.filterwarnings('ignore');sys.path.insert(0,'/home/claude/mir-estudio/herramientas')
from esquemas import *
from esquemas import R
import pymupdf as fitz
from playwright.sync_api import BrowserType
o=BrowserType.launch
BrowserType.launch=lambda self,**k:o(self,executable_path='/usr/bin/google-chrome',args=['--no-sandbox'],**k)
d=fitz.open(R+'/pdfs/manuales/MnDGMIR20aED_Int.pdf')
def rec(n,p,b): d[p-1].get_pixmap(dpi=230,clip=fitz.Rect(*b)).save(f'{R}/media/{n}.png')
rec('DG_T14_fig1_hepcidina',67,(309,396,556,615));rec('DG_T14_fig2_organos_hemocromatosis',68,(40,320,287,543))
rec('DG_T14_fig3_histologia_hemocromatosis',68,(312,417,553,575));rec('DG_T14_regla_cromosoma6',67,(40,679,287,736))
rec('DG_T14_recuerda_triada',68,(40,568,287,622));rec('DG_T14_recuerda_diagnostico',68,(309,621,556,666))
flujo('DG_T14_flujo_hepcidina','La hepcidina es la que cierra la puerta del hierro',['[g]El hígado fabrica HEPCIDINA',[['[a]**Mucho hierro** o **inflamación**','[a]Hepcidina **ALTA**','[a]Destruye la ferroportina: **puerta cerrada**','[a]**No entra** hierro en la sangre'],['[r]**HEMOCROMATOSIS** (gen HFE)','[r]Hepcidina **BAJA**','[r]Ferroportina siempre activa: **puerta abierta**','[r]Entra hierro **sin parar** → sobrecarga'],['[v]Poco hierro, **hipoxia** o eritropoyesis ineficaz','[v]Hepcidina **BAJA** (normal: hace falta hierro)','[v]**Puerta abierta**','[v]Entra más hierro']]],'Ferroportina = la puerta por la que el hierro sale del enterocito y del macrófago a la sangre · Esquema de Claude con datos del manual')
tabla('DG_T14_cuadro_pruebas_hemocromatosis','Hemocromatosis: para qué sirve cada prueba',['Prueba','Dato','Para qué'],
 [['Saturación de transferrina (IST)','**≥ 45 %** (normal ~30 %)','**CRIBADO**: la más sensible'],['Ferritina','**> 500 µg/l**','Cuánto hierro hay. Sube también con la **inflamación**'],['Gen HFE','**C282Y homocigoto**','**CONFIRMA**. También a los familiares'],['Biopsia','Índice de hierro **> 1,9**','Solo si hay **DUDA** de la causa'],['Elastografía','Rigidez','Ver la **FIBROSIS** (sustituye a la biopsia)'],['Resonancia (RM)','Hierro del hígado','**CUÁNTO** hierro y cuántas sangrías harán falta'],['Ecocardiograma','–','Buscar **miocardiopatía**']],'Cuadro de Claude con datos del manual')
tabla('DG_T14_cuadro_flebotomias','Las sangrías: qué arreglan y qué no',['MEJORA','NO mejora'],[['Cansancio, transaminasas, color de la piel','**ARTROPATÍA**'],['Corazón y diabetes','**HIPOGONADISMO**'],['Fibrosis: revierte en un 30 %','Riesgo de cáncer **si ya hay cirrosis**']],'Objetivo: ferritina alrededor de 50 · Cuadro de Claude con datos del manual')
dibuja()
f=lado('z',['DG_T14_recuerda_triada','DG_T14_recuerda_diagnostico'],170);shutil.copy(f,R+'/media/DG_T14_recuerdas_hemocromatosis.png')
lamina(R+'/bloques/2026-12-30/Lamina_DG_T14_B1.png','DG T14 · Bloque 1/2 · Hemocromatosis',[('DG_T14_flujo_hepcidina','[1] Hepcidina (esquema de Claude)'),('DG_T14_fig1_hepcidina','[2] Figura 1: fisiopatología'),('DG_T14_regla_cromosoma6','[3] Regla mnemotécnica AMIR'),('DG_T14_fig2_organos_hemocromatosis','[4] Figura 2: órganos afectados'),('DG_T14_recuerdas_hemocromatosis','[5] Los dos «Recuerda» del manual'),('DG_T14_cuadro_pruebas_hemocromatosis','[6] Pruebas (cuadro de Claude)'),('DG_T14_cuadro_flebotomias','[7] Qué arreglan las sangrías (cuadro de Claude)'),('DG_T14_fig3_histologia_hemocromatosis','[8] Biopsia de hígado (pregunta 12)')])
