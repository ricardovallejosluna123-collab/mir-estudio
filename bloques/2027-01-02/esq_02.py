L=[('2027-01-02/Lamina_PQ_T10_B1.png','PQ T10 · Bloque 1/4 · Adicciones y alcohol (I)',[('PQ_T10_tabla1_sustancias','[1] Acción y pupilas de cada sustancia (tabla 1)'),('PQ_T10_fig1_clasificacion','[2] Los 3 grupos de sustancias (figura 1)'),('PQ_T10_fig2_etapas_cambio','[3] Etapas del cambio (figura 2)'),('PQ_T10_tabla2_alcoholemia','[4] Alcoholemia y clínica (tabla 2)')]),
('2027-01-02/Lamina_PQ_T10_B2.png','PQ T10 · Bloque 2/4 · Complicaciones del alcohol',[('PQ_T10_tabla3_delirium_alucinosis','[1] Delirium tremens frente a alucinosis alcohólica (tabla 3)')]),
('2027-01-02/Lamina_DG_T24T22T23_express.png','DG T24 + T22 + T23 · Tumores gástricos, gastritis y gastroparesia',[('DG_T24_fig1_localizacion','[1] Dónde aparece el cáncer gástrico (figura 1)'),('DG_T24_fig2_secuencia_intestinal','[2] De gastritis a cáncer de tipo intestinal (figura 2)'),('DG_T24_tabla1_factores_riesgo','[3] Factores de riesgo (tabla 1)'),('DG_T24_MIR2022_17_TC','[4] TC con contraste (pregunta 7)'),('DG_T24_MIR2021_3_pieza','[5] Pieza y microscopía (pregunta 8)'),('DG_T22_tabla1_gastritis','[6] Gastritis autoinmune frente a ambiental (tabla 1)')])]
if __name__=='__main__':
    import subprocess
    for out,t,figs in L:
        a=[]
        for f,lab in figs: a+=['/home/claude/mir-estudio/media/'+f+'.png',lab]
        subprocess.run(['python3','/home/claude/mir-estudio/herramientas/lamina.py','/home/claude/mir-estudio/bloques/'+out,t]+a,check=True)
