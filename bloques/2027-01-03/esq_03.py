L=[('2027-01-03/Lamina_DG_T37_express.png','DG T37 · Disfagia y trastornos motores del esófago',[('DG_T37_fig1_algoritmo_disfagia','[1] Causas de disfagia esofágica (figura 1)'),('DG_T37_fig2_esofagograma_acalasia','[2] Acalasia: pico de pájaro (A) y megaesófago (B) (figura 2)'),('DG_T37_recuerda_triadas','[3] Recuerda: las 3 tríadas de la disfagia'),('DG_T37_tabla1_trastornos_motores','[4] Acalasia, esclerodermia y cáncer (tabla 1)')])]
if __name__=='__main__':
    import subprocess
    for out,t,figs in L:
        a=[]
        for f,lab in figs: a+=['/home/claude/mir-estudio/media/'+f+'.png',lab]
        subprocess.run(['python3','/home/claude/mir-estudio/herramientas/lamina.py','/home/claude/mir-estudio/bloques/'+out,t]+a,check=True)
