import sys;sys.path.insert(0,'/home/claude/mir-estudio/herramientas')
from esquemas import *; from figs import saca; from anotar import anotar; from PIL import Image
saca('CD',41,3,'CD_T4_fig2_nomenclatura');saca('CD',48,2,'CD_T4_tabla6_ACTP_vs_bypass');saca('CD',52,1,'CD_T4_tabla10_contraindicaciones_fibrinolisis');saca('CD',53,1,'CD_T4_fig10_manejo_SCA')
saca('LGI',65,2,'CD_T4_MIR2022_22_ECG');saca('LGI',43,2,'CD_T4_MIR2023_4_ECG');saca('LGI',89,2,'CD_T4_MIR2020_18_ECG')
flujo('CD_T4_diagnostico_SCC','Angina estable: ¿qué prueba pido?',['[g]¿Qué **PROBABILIDAD** tiene de enfermedad coronaria? (edad, sexo, tipo de dolor, factores de riesgo)',[['[v]**≤ 5 %**','[v]No estudiar más'],['[a]**5-50 %**','[a]**TAC** de coronarias\n(bueno para DESCARTAR)'],['[n]**15-85 %**','[n]Prueba de isquemia **con IMAGEN** (eco o gammagrafía de esfuerzo)'],['[r]**> 85 %**','[r]**CORONARIOGRAFÍA**']]])
tabla('CD_T4_segundo_antiagregante','El SEGUNDO antiagregante (junto al AAS)',['','Cuándo','Cuánto tiempo','Ojo'],[
 ['PRASUGREL','**1.ª elección en el SCA**','12 meses','**Prohibido: ICTUS o AIT previo**. No recomendado con ≥ 75 años ni con fallo hepático'],
 ['TICAGRELOR','SCA si no puedes dar prasugrel','12 meses','Cada **12 HORAS**. Da **DISNEA** y bradicardia'],
 ['CLOPIDOGREL','**SCC con stent** · tras **FIBRINÓLISIS** · si toma **ANTICOAGULANTE** · alto riesgo de sangrado','SCC: 6 meses · SCA: 12 meses','El menos potente']],'Nunca dos a la vez. Mínimo 1 mes si el riesgo de sangrado es muy alto.')
flujo('CD_T4_escalera_LDL','Escalera del LDL tras un infarto: objetivo < 55 mg/dl',['[v]**1. ESTATINA** a dosis máxima: el hígado fabrica menos colesterol','[a]**2. + EZETIMIBA**: el intestino absorbe menos colesterol','[n]**3. + ÁCIDO BEMPEDOICO**: frena la misma vía que la estatina, un paso antes, y no actúa en el músculo','[r]**3. y/o INHIBIDOR DE PCSK9** (inyectable): el hígado conserva más receptores y limpia más LDL'])
tabla('CD_T4_localizacion_ECG','¿Dónde sube el ST? ¿Qué arteria es?',['Derivaciones','Cara','Arteria','Recuerda'],[
 ['V1-V4','**ANTERIOR**','Descendente anterior','El de peor pronóstico'],['II, III, aVF','**INFERIOR**','Coronaria derecha (80 %)','Pide **V3R-V4R**. Bradicardia y bloqueos'],['I, aVL, V5-V6','**LATERAL**','Circunfleja',''],
 ['DESCENSO en V1-V3','**POSTERIOR** (en espejo)','Circunfleja o coronaria derecha','Pide V7-V9'],['V3R-V4R','**VENTRÍCULO DERECHO**','Coronaria derecha proximal','**SUEROS**, no nitratos'],['DESCENSO difuso + aVR ARRIBA','Isquemia extensa','**TRONCO** o 3 vasos','Coronariografía temprana']])
tabla('CD_T4_complicaciones_mecanicas','Complicaciones mecánicas del infarto',['','Cuándo','Soplo','Pista','Qué haces'],[
 ['Rotura de PARED LIBRE','1-4 días','**NO** hay','**Taponamiento**: sin pulso, pero con ritmo en el monitor','Cirugía'],
 ['Rotura de TABIQUE (CIV)','1-4 días','Sí, con **FRÉMITO**, borde esternal','Salto de oxígeno en el ventrículo derecho','Cirugía'],
 ['Rotura de MÚSCULO PAPILAR','Horas-días','Sí, en la punta, **sin frémito**','**EDEMA DE PULMÓN**. Infarto **inferior**','Cirugía inmediata'],
 ['Infarto de VENTRÍCULO DERECHO','Agudo','No','Hipotensión + yugulares + **PULMÓN LIMPIO**','**SUEROS**. No nitratos ni diuréticos'],
 ['ANEURISMA','Semanas-años','No','**ST que no baja**, doble impulso apical, trombos','Cirugía si da síntomas']])
dibuja()
M=R+'/media/'
def an(n,ori,w,marcas):
    k=Image.open(M+n+'.png').width/w
    anotar(M+n+'.png',M+n+'_anotada.png',[(i,c,tuple((a-o)*k for a,o in zip(p,ori)),tuple((a-o)*k for a,o in zip(q,ori)),t) for i,c,p,q,t in marcas])
r,b,g='#dc2626','#2563eb','#ea580c'
an('CD_T4_MIR2022_22_ECG',(653,432),634,[(1,r,(735,590),(710,625),'II, III y aVF: ST ELEVADO = infarto INFERIOR'),(2,r,(905,700),(882,745),'aVF: el ST forma una «lápida»'),(3,b,(1225,540),(1200,500),'V4R: ST elevado = VENTRÍCULO DERECHO'),(4,g,(850,600),(824,640),'aVL: ST descendido, en espejo del inferior')])
an('CD_T4_MIR2020_18_ECG',(653,862),634,[(1,r,(990,1050),(1020,1035),'V2-V3: onda Q profunda, sin R = tejido MUERTO'),(2,b,(1070,1070),(1044,1106),'V3: T negativa = infarto EVOLUCIONADO'),(3,g,(1070,975),(1036,994),'V2-V3: el ST aún está algo elevado')])
an('CD_T4_MIR2023_4_ECG',(655,2),390,[(1,r,(990,262),(966,293),'Con dolor, V5: ST DESCENDIDO'),(2,r,(990,318),(966,343),'Con dolor, V6: ST DESCENDIDO'),(3,b,(790,265),(778,243),'Con dolor, aVR: ST ELEVADO = tronco o 3 vasos')])
D='/home/claude/mir-estudio/bloques/2026-12-21/'
lamina(D+'Lamina_CD_T4_R1.png','CD T4 · Repaso 1 · Angina, SCC y prevención',[('CD_T4_fig2_nomenclatura','[1] ¿Cómo se llama? (figura 2 del manual)'),('CD_T4_diagnostico_SCC','[2] Diagnóstico de la angina estable'),('CD_T4_tabla6_ACTP_vs_bypass','[3] ¿Stent o bypass? (tabla 6 del manual)'),('CD_T4_segundo_antiagregante','[4] El segundo antiagregante'),('CD_T4_escalera_LDL','[5] Escalera del LDL')])
lamina(D+'Lamina_CD_T4_R2.png','CD T4 · Repaso 2 · Síndrome coronario agudo',[('CD_T4_localizacion_ECG','[1] Localizar el infarto'),('CD_T4_fig10_manejo_SCA','[2] Manejo del SCA (figura 10 del manual)'),('CD_T4_tabla10_contraindicaciones_fibrinolisis','[3] Contraindicaciones de la fibrinólisis (tabla 10)'),('CD_T4_complicaciones_mecanicas','[4] Complicaciones del infarto'),('CD_T4_MIR2022_22_ECG','[5] ECG de la pregunta 8'),('CD_T4_MIR2023_4_ECG','[6] ECG de la pregunta 10'),('CD_T4_MIR2020_18_ECG','[7] ECG de la pregunta 11')])
print(lado('v',['CD_T4_MIR2022_22_ECG_anotada','CD_T4_MIR2020_18_ECG_anotada','CD_T4_MIR2023_4_ECG_anotada'],620))
