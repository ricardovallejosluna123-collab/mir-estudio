L=[('2027-01-02/Lamina_PQ_T10_B1.png','PQ T10 · Bloque 1/4 · Adicciones y alcohol (I)',[('PQ_T10_tabla1_sustancias','[1] Acción y pupilas de cada sustancia (tabla 1)'),('PQ_T10_fig1_clasificacion','[2] Los 3 grupos de sustancias (figura 1)'),('PQ_T10_fig2_etapas_cambio','[3] Etapas del cambio (figura 2)'),('PQ_T10_tabla2_alcoholemia','[4] Alcoholemia y clínica (tabla 2)')]),
('2027-01-02/Lamina_PQ_T10_B2.png','PQ T10 · Bloque 2/4 · Complicaciones del alcohol',[('PQ_T10_tabla3_delirium_alucinosis','[1] Delirium tremens frente a alucinosis alcohólica (tabla 3)')])]
if __name__=='__main__':
    import subprocess
    for out,t,figs in L:
        a=[]
        for f,lab in figs: a+=['/home/claude/mir-estudio/media/'+f+'.png',lab]
        subprocess.run(['python3','/home/claude/mir-estudio/herramientas/lamina.py','/home/claude/mir-estudio/bloques/'+out,t]+a,check=True)
