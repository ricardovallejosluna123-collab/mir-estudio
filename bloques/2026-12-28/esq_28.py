# Láminas del 28 dic (registro para revisa.py). Recortes hechos a mano con pdftoppm -r 200 + convert -crop (ver estado.md).
L=[('2026-12-28/Lamina_PQ_T11_B1.png','PQ T11 · Delirium, demencia y pseudodemencia',[('PQ_T11_tabla1_causas_edad','[1] Causas de delirium por edad (tabla 1)'),('PQ_T11_regla_CAO','[2] Regla del manual: el delirium es un CAOs'),('PQ_T11_tabla2_delirium_demencia','[3] Delirium frente a demencia (tabla 2)'),('PQ_T11_tabla3_pseudodemencia','[4] Pseudodemencia frente a demencia (tabla 3)'),('PQ_T11_esquema_tres_cuadros','[5] Esquema propio: los 3 cuadros de un vistazo')]),
('2026-12-28/Lamina_DG_T18T17_express.png','DG T18 + T17 · Hemorragia digestiva y estómago',[('DG_T18_tabla1_causas_HDA','[1] Causas de hemorragia digestiva alta (tabla 1)'),('DG_T18_regla_Forrest','[2] Regla del manual para el Forrest de alto riesgo'),('DG_T18_tabla2_Forrest','[3] Clasificación de Forrest (tabla 2)'),('DG_T18_flujo_hemorragia','[4] Esquema propio: el orden de los pasos'),('DG_T17_fig1_anatomia_gastrica','[5] Partes del estómago (figura 1)'),('DG_T17_tabla1_secrecion_acida','[6] Quién enciende y quién apaga el ácido (tabla 1)'),('DG_T17_fig2_tronco_celiaco','[7] Tronco celíaco y sus ramas (figura 2)')]),
('2026-12-28/Lamina_PQ_T9_B1.png','PQ T9 · Anorexia y bulimia',[('PQ_T9_tabla1_anorexia_bulimia','[1] Anorexia frente a bulimia (tabla 1)'),('PQ_T9_analitica_conductas','[2] Esquema propio: qué analítica da cada conducta'),('PQ_T9_fig1_alteraciones_dentales','[3] Esmalte gastado por los vómitos (figura 1)')]),
]
if __name__=='__main__':
    import subprocess
    for out,t,figs in L:
        a=[]
        for f,lab in figs: a+=['/home/claude/mir-estudio/media/'+f+'.png',lab]
        subprocess.run(['python3','/home/claude/mir-estudio/herramientas/lamina.py','/home/claude/mir-estudio/bloques/'+out,t]+a,check=True)
