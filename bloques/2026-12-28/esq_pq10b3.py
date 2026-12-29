import sys;sys.path.insert(0,'/home/claude/mir-estudio/herramientas')
from esquemas import *
from playwright.sync_api import BrowserType
o=BrowserType.launch
BrowserType.launch=lambda self,**k:o(self,executable_path='/usr/bin/google-chrome',args=['--no-sandbox'],**k)
tabla('PQ_T10_cuadro_marcadores','Marcadores del bebedor crónico',['Marcador','Sensible','Específico','Dato clave'],
 [['GGT','**MUCHO**','Poco','La gran red: pesca a todos'],['VCM','Poco','**BASTANTE**','El alcohol es la 1.ª causa de que suba'],['CDT','**MUCHO**','**MUCHO**','El mejor: detecta RECAÍDAS'],['GOT/GPT','–','–','Cociente **> 2**']],
 'GGT = enzima del hígado · VCM = tamaño del glóbulo rojo · CDT = transferrina deficiente en carbohidratos · Cuadro de Claude con datos del manual')
tabla('PQ_T10_cuadro_deshabituacion','Fármacos para no volver a beber',['Fármaco','Cómo actúa','Para qué','NO dar si…'],
 [['Disulfiram','Bloquea la ALDH: se acumula **acetaldehído**','Aversivo: si bebe, se encuentra fatal','**Corazón**, embarazo, **hígado**'],['Cianamida','Igual que el disulfiram','Aversivo','**Corazón**, embarazo (hígado: sí se puede)'],['Naltrexona','**Antagonista opiáceo**: quita el placer','Quitar las ganas','**Hígado**'],['Acamprosato','Frena el **glutamato**','**MANTENER** la abstinencia','Riñón (dato extra)'],['Nalmefeno','Modulador opiáceo','**REDUCIR** el consumo','–']],
 'ALDH = acetaldehído deshidrogenasa · Aversivos: empezar tras 3 días sin beber · Cuadro de Claude con datos del manual')
dibuja()
lamina('/home/claude/mir-estudio/bloques/2026-12-28/Lamina_PQ_T10_B3.png','PQ T10 · Bloque 3/4 · Alcohol: diagnóstico y tratamiento',[('PQ_T10_cuadro_marcadores','[1] Marcadores (cuadro de Claude)'),('PQ_T10_cuadro_deshabituacion','[2] Fármacos para no recaer (cuadro de Claude)')])
