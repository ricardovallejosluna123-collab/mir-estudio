import sys;sys.path.insert(0,'/home/claude/mir-estudio/herramientas')
from esquemas import *
from playwright.sync_api import BrowserType
o=BrowserType.launch
BrowserType.launch=lambda self,**k:o(self,executable_path='/usr/bin/google-chrome',args=['--no-sandbox'],**k)
tabla('PQ_T10_cuadro_wernicke_korsakoff','Wernicke frente a Korsakoff: la misma falta de tiamina (vitamina B1)',['','WERNICKE','KORSAKOFF'],
 [['Cuándo','**AGUDO**','**CRÓNICO** (lo que queda después)'],['Qué ves','**Confusión**\n**Ojos**: oftalmoplejía, nistagmo\n**Ataxia**: anda como borracho','**No graba** recuerdos nuevos\n**INVENTA** (confabula)\n**No se da cuenta** (anosognosia)\nPerdido en el tiempo'],['Se cura','Suele responder, si es **rápido**','Irreversible en el **50 %**'],['Tratamiento','**TIAMINA** a dosis altas','**TIAMINA** a dosis altas'],['Pista','Problema de **CUERPO** (ojos y marcha)','Problema de **MEMORIA**']],
 'Los dos dañan los tubérculos mamilares. Cuadro de Claude; Korsakoff, del manual; tríada de Wernicke, dato extra.')
dibuja()
