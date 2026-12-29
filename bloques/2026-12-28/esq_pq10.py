import sys;sys.path.insert(0,'/home/claude/mir-estudio/herramientas')
import playwright.sync_api as ps
from esquemas import *
flujo('PQ_T10_flujo_alcohol_hipoglucemia','Por qué el alcohol baja la glucosa (y sube lactato, úrico y grasa)',
 ['[g]**ETANOL** → (ADH) → acetaldehído → (ALDH) → acetato\nCada paso entrega electrones al NAD+',
  '[n]El NAD+ se GASTA y sobra **NADH** (sube NADH/NAD+)',
  '[a]Para quitarse electrones, el hígado los pasa a:\npiruvato → **lactato**   ·   oxalacetato → **malato**',
  [['[r]Piruvato y oxalacetato eran la MATERIA PRIMA de la glucosa\n**No hay gluconeogénesis**','[r]Si además NO HA COMIDO (sin glucógeno):\n**HIPOGLUCEMIA**'],
   ['[m]Sube el **LACTATO**','[m]Compite con el úrico en el riñón: sube el **ÚRICO** (gota)'],
   ['[v]El NADH sobrante sirve para fabricar **GRASA**','[v]**Hígado graso** (esteatosis)']]],
 'ADH = alcohol deshidrogenasa · ALDH = acetaldehído deshidrogenasa · Esquema de Claude')
import playwright._impl._browser_type as bt
from playwright.sync_api import BrowserType
o=BrowserType.launch
BrowserType.launch=lambda self,**k:o(self,executable_path='/usr/bin/google-chrome',args=['--no-sandbox'],**k)
dibuja()
lamina('/home/claude/mir-estudio/bloques/2026-12-28/Lamina_PQ_T10_B2.png','PQ T10 · Bloque 2/4 · Complicaciones del alcohol',[('PQ_T10_tabla3_delirium_alucinosis','[1] Delirium tremens frente a alucinosis alcohólica (tabla 3)')])
