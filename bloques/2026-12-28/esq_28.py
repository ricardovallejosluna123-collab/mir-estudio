# Láminas del 28 dic (registro para revisa.py). Recortes hechos a mano con pdftoppm -r 200 + convert -crop (ver estado.md).
L=[('2026-12-28/Lamina_PQ_T11_B1.png','PQ T11 · Delirium, demencia y pseudodemencia',[('PQ_T11_tabla1_causas_edad','[1] Causas de delirium por edad (tabla 1)'),('PQ_T11_regla_CAO','[2] Regla del manual: el delirium es un CAOs'),('PQ_T11_tabla2_delirium_demencia','[3] Delirium frente a demencia (tabla 2)'),('PQ_T11_tabla3_pseudodemencia','[4] Pseudodemencia frente a demencia (tabla 3)'),('PQ_T11_esquema_tres_cuadros','[5] Esquema propio: los 3 cuadros de un vistazo')]),
]
if __name__=='__main__':
    import subprocess
    for out,t,figs in L:
        a=[]
        for f,lab in figs: a+=['/home/claude/mir-estudio/media/'+f+'.png',lab]
        subprocess.run(['python3','/home/claude/mir-estudio/herramientas/lamina.py','/home/claude/mir-estudio/bloques/'+out,t]+a,check=True)
