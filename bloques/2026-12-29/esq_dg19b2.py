# -*- coding: utf-8 -*-
import sys;R='/home/claude/mir-estudio';sys.path[:0]=[R+'/herramientas']
from esquemas import *
H=['','Cuándo','La pista','Qué haces']
tabla('DG_T19_post_dumping','Tras la gastrectomía: los 2 DUMPING',H,[['DUMPING PRECOZ','**< 1 hora**','Mareo y sudor **+ DIARREA** (agua al intestino)','Comer poco, sin azúcares'],['DUMPING TARDÍO','**2-4 horas**','**HIPOGLUCEMIA**, sin diarrea (exceso de insulina)','Igual; análogos de somatostatina']])
tabla('DG_T19_post_bilis','Tras la gastrectomía: los 2 de la BILIS',H,[['ASA AFERENTE','Tras comer','Dolor que **CEDE al VOMITAR BILIS**','Pasar a Y de Roux'],['GASTRITIS ALCALINA','Continuo','Ardor; el vómito **NO** alivia','Pasar a Y de Roux']])
tabla('DG_T19_post_gastrina','Tras la gastrectomía: los 2 de la GASTRINA (vuelven las úlceras)',H,[['ANTRO RETENIDO','Meses','Secretina: la gastrina **NO sube**','Quitar el antro'],['GASTRINOMA','Meses-años','Úlceras múltiples y diarrea. Secretina: la gastrina **SUBE**','Buscar el tumor']])
dibuja()
