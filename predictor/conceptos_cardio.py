"""Conceptos de Cardio codificados a mano (años en que cayeron, 2017-2026). Prueba: predecir 2022-2026 con lo anterior."""
C={ # concepto: (tema, años con al menos una pregunta)
'Infarto/síndrome coronario: ECG, urgencia y complicaciones':('T4',[17,18,19,20,21,22,23,24,26]),
'Tratamiento tras el infarto (antiagregante, tabaco, LDL)':('T4',[18,19,22,23,25,26]),
'Insuf. cardiaca con FEVI baja: qué fármaco o dispositivo añadir':('T5',[17,18,19,20,21,22,23,24]),
'Insuf. cardiaca: diagnóstico y fisiopatología (BNP, congestión)':('T5',[18,19,21,22,25]),
'Edema agudo de pulmón y shock cardiogénico':('T5',[19,24,26]),
'Estenosis aórtica (diagnóstico, cirugía o TAVI)':('T8',[19,20,21,22,23,24,25,26]),
'Válvula mitral y tricúspide':('T8',[17,18,20,24]),
'FA y flúter (ECG, anticoagular, cardiovertir)':('T6',[21,24,25,26]),
'QT largo y torsades':('T6',[19,20,21,22,23]),
'Taquicardia ventricular y DAI':('T6',[17,21,24,26]),
'Taquicardia supraventricular y WPW':('T6',[18,22]),
'Bloqueos y marcapasos':('T7',[19,21,22,24,25]),
'Hipertensión: MAPA, secundaria, seguimiento':('T9',[17,18,19,20,21,22,24]),
'Disección y síndrome aórtico agudo':('T10',[19,21,24,25]),
'Aneurisma de aorta (cuándo operar, rotura)':('T10',[18,20,22,25]),
'Isquemia crónica de piernas (ITB, Leriche)':('T10',[17,19,20,21,24]),
'Isquemia arterial aguda (embolia o trombosis)':('T10',[20,22,26]),
'Miocardiopatía hipertrófica':('T11',[17,22,23,26]),
'Otras miocardiopatías (Tako-Tsubo, amiloide, restrictiva)':('T11',[18,19,22,26]),
'Taponamiento y derrame pericárdico':('T12',[18,19,20,23,24,25,26]),
'Pericarditis aguda':('T12',[17,19,20,21]),
'Cardiopatías congénitas':('T13',[17,19,22,24,25]),
'Trombosis venosa profunda y venas':('T14',[18,19,23,24,26]),
'RCP y parada':('T15',[18,19,20,26]),
'Síncope':('T16',[18,23,24,26]),
'Fisiología cardiaca (ciclo, potencial, flujo)':('T1',[17,19,20,21,24,26]),
'Fármacos de Cardio (efectos adversos)':('T3',[17,20,21,23]),
}
def p(a,y,h=5,k=2,m=.45):   # frecuencia con más peso a lo reciente, encogida hacia la media
    A=range(17,y);w={x:.5**((y-1-x)/h) for x in A};W=sum(w.values());n=len(A)
    return (n*sum(w[x] for x in a if x<y)/W+k*m)/(n+k)
if __name__=='__main__':
    for nom,f in {'frecuencia simple':dict(h=999),'peso a lo reciente':{}}.items():
        b=b0=0;n=0;g=[]
        for y in range(21,27):
            base=sum(x in a for _,a in C.values() for x in range(17,y))/(len(C)*(y-17))
            for t,a in C.values():
                q=p(a,y,**f);r=y in a;b+=(q-r)**2;b0+=(base-r)**2;n+=1;g.append((q,r))
        g.sort();c=len(g)//3
        print(f'{nom}: error {b/n:.3f} (sin saber nada {b0/n:.3f}); tercio bajo cae {sum(r for q,r in g[:c])/c:.0%}, medio {sum(r for q,r in g[c:2*c])/c:.0%}, alto {sum(r for q,r in g[2*c:])/len(g[2*c:]):.0%}')
    print('acierto por año del tercio alto:')
    for y in range(21,27):
        L=sorted(C,key=lambda n:-p(C[n][1],y))[:9];print(20*100+y,sum(y in C[n][1] for n in L),'/9  | del tercio bajo cayeron',sum(y in C[n][1] for n in sorted(C,key=lambda n:-p(C[n][1],y))[18:]),'/9')
    for n in sorted(C,key=lambda n:-p(C[n][1],27)): print(f'{p(C[n][1],27):.0%} {C[n][0]:4s}{n}  ({len(C[n][1])}/10)')
