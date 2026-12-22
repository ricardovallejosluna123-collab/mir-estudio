# Láminas del 31 dic (registro para revisa.py). Recortes a mano con pdftoppm -r 200 (ver estado.md).
L=[('2026-12-31/Lamina_DG_T50_B1.png','DG T50 · Bloque 1/2 · Hemorroides, fisura, absceso y fístula',[('DG_T50_recuerda_canal_anal','[1] Recuerda: el canal anal y la línea pectínea'),('DG_T50_recuerda_venas_rectales','[2] Recuerda: adónde drenan las venas del recto'),('DG_T50_tabla1_hemorroides','[3] Hemorroides internas y externas (tabla 1)'),('DG_T50_circulo_fisura','[4] El círculo vicioso de la fisura'),('DG_T50_recuerda_absceso_fistula','[5] Recuerda: absceso y fístula'),('DG_T50_tabla2_diagnostico_diferencial','[6] Qué síntoma da cada una (tabla 2)'),('DG_T50_MIR2024_18_fisura','[7] Exploración en genupectoral (pregunta 8)')]),
('2026-12-31/Lamina_DG_T50_B2.png','DG T50 · Bloque 2/2 · Cáncer de ano, incontinencia y dolor anal',[('DG_T50_tabla3_incontinencia','[1] Tratamiento según la lesión (tabla 3)'),('DG_T50_tabla4_dolor_anal','[2] Síndromes de dolor anal (tabla 4)'),('DG_T50_tabla2_diagnostico_diferencial','[3] Repaso del B1: qué síntoma da cada una (tabla 2)')]),
]
if __name__=='__main__':
    import subprocess
    for out,t,figs in L:
        a=[]
        for f,lab in figs: a+=['/home/claude/mir-estudio/media/'+f+'.png',lab]
        subprocess.run(['python3','/home/claude/mir-estudio/herramientas/lamina.py','/home/claude/mir-estudio/bloques/'+out,t]+a,check=True)
