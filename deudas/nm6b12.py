# -*- coding: utf-8 -*-
import sys,re,os; RAIZ='/home/claude/mir-estudio'; sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"TEP":"tromboembolismo pulmonar","TVP":"trombosis venosa profunda","ETEV":"enfermedad tromboembólica venosa","VD":"ventrículo derecho","VI":"ventrículo izquierdo","HNF":"heparina no fraccionada (sódica)","HBPM":"heparina de bajo peso molecular","EPOC":"enfermedad pulmonar obstructiva crónica","TC":"tomografía computarizada","ECG":"electrocardiograma","TTPA":"tiempo de tromboplastina parcial activada","V/Q":"ventilación/perfusión","HTP":"hipertensión pulmonar","IAM":"infarto agudo de miocardio","SCASEST":"síndrome coronario agudo sin elevación del ST","PCR":"proteína C reactiva","SatO2":"saturación de oxígeno"})
P="MIR::Neumologia::(Top 05) T6 Tromboembolismo pulmonar::";D1=P+"B1 Factores de riesgo y primeras pruebas";D2=P+"B2 Pruebas de imagen y algoritmo";RS=" reserva suspender_claude"
T="NM_T6 B1 deuda"
# ===== B1 activas 7
c2(D1,T+" fallo","TEP: ¿cuál es el trastorno HEREDITARIO de la coagulación más frecuente y qué CÁNCER se asocia más?","FACTOR V LEIDEN y ADENOCARCINOMA DE PULMÓN.",
 ["Respondiste déficit de antitrombina III: es una trombofilia, pero NO la más frecuente","Otras: déficit de proteína C o S, anticuerpos antifosfolípidos"],mnemo="De Claude: «Leiden Lidera» las trombofilias.")
c2(D1,T+" repe","¿Qué situaciones favorecen un TEP y de dónde viene el trombo casi siempre? (MIR 2016 #126)","Más del 95 % viene de una TVP de las piernas, sobre todo SUPRAPOPLÍTEA.",
 ["Inmovilidad: fractura de pierna, cirugía, reposo en cama","Estasis: insuficiencia cardiaca, insuficiencia venosa, obesidad","Sangre que coagula de más: cáncer activo, embarazo y posparto, estrógenos (anticonceptivos), trombofilias"],
 det="Cirugía, viaje largo o cáncer + disnea BRUSCA + pulmón que suena normal → TEP.")
case(D1,T+" caso repe imagen","Caso (MIR 2020 #27, reescrita, con imagen) · Hombre de 56 años con cáncer de colon metastásico en quimioterapia. Disnea, 110 lpm (normal 60-100), PA 115/55 mmHg, 29 rpm (normal 12-20), SatO2 89 % (normal ≥ 95) y murmullo vesicular conservado. Mira el ECG. ¿Sospecha?",
 ["A) Fibrilación auricular","B) Tromboembolismo pulmonar","C) SCASEST","D) Infarto de cara diafragmática"],"B) TEP: patrón SI-QIII-TIII y bloqueo de rama DERECHA.",
 ["Cómo leerlo: S profunda en I, Q en III y T negativa en III = el lado DERECHO sufre","Es lo más ESPECÍFICO del ECG. Lo más FRECUENTE es la TAQUICARDIA SINUSAL","Otros signos de sobrecarga derecha: eje a la derecha, P pulmonale","A) se descarta: el ritmo es regular","C) y D) se descartan: no hay dolor ni cambios del ST propios de una coronaria"],
 fimg=["NM_T6_fig2_ECG_limpio.png"],pista="Cáncer + disnea + pulmón «limpio» → TEP antes de mirar nada más.")
case(D1,T+" caso repe imagen","Caso (MIR 2022 #14, reescrita, con imagen) · Hombre de 74 años con dolor pleurítico derecho de 1 semana, disnea, tos y febrícula. PCR 92,9 mg/l (normal < 5) y dímero D 1.630 (normal < 500). Mira la radiografía. ¿Qué haces?",
 ["A) AngioTC de arterias pulmonares","B) Antibiótico por neumonía y control en 4-6 semanas","C) Derivarlo por sospecha de cáncer de pulmón","D) Radiografía en decúbito lateral por derrame encapsulado"],"A) ANGIOTC: es un TEP con INFARTO PULMONAR.",
 ["Cómo leerla: mancha en la PERIFERIA, triangular, con la BASE en la pleura = JOROBA DE HAMPTON","Clínica del infarto pulmonar: dolor pleurítico, hemoptisis, febrícula y derrame con sangre","B) se descarta: la febrícula y la PCR engañan; la forma triangular pegada a la pleura no es de neumonía","C) se descarta: cuadro de 1 semana, agudo","D) se descarta: no hay cámara de líquido","Así cayó también en el MIR 2017 #25 (tras un viaje transatlántico)"],
 fimg=["NM_T6_MIR2022_img14_Rx.png"],img=["NM_T6_MIR2022_img14_Rx_anotada.png"],pista="Triángulo con la base en la pleura → infarto pulmonar → angioTC.")
case(D1,T+" caso repe","Caso (MIR 2025 #165, reescrita) · Mujer de 45 años con LUPUS recién diagnosticado, anemia hemolítica y TTPA PROLONGADO. A las 3 semanas del alta, disnea de 48 horas sin otros síntomas. Hemoglobina 10,2 g/dl (normal 12-16), mejorando. ¿Qué pides primero?",
 ["A) Dímero D","B) Proteínas en orina","C) NT-proBNP","D) Test de Coombs"],"A) DÍMERO D: sospecha de TEP por ANTICUERPOS ANTIFOSFOLÍPIDOS.",
 ["Paradoja del ANTICOAGULANTE LÚPICO: alarga el TTPA en el tubo, pero en el cuerpo TROMBOSA","B) se descarta: mira el riñón, no explica una disnea aguda","C) se descarta: es de insuficiencia cardiaca, sin datos aquí","D) se descarta: la anemia hemolítica ya se conoce y mejora"],
 pista="Lupus + TTPA largo + disnea → TEP.")
c2(D1,T+" repe","DÍMERO D en la sospecha de TEP: ¿cuándo se pide, para qué sirve y cuándo NO se pide?","Se pide con sospecha BAJA o media. Su fuerza es DESCARTAR: si es NEGATIVO, no hay TEP.",
 ["Alto valor predictivo NEGATIVO (> 99 %)","POSITIVO no diagnostica: también sube en el infarto, la cirugía, el cáncer o las fracturas","Con sospecha ALTA NO se pide: aunque saliera negativo, no descarta → directo a la imagen"],
 trampa="«Dímero D positivo → TEP confirmado» es falso.")
c2(D1,T,"Dímero D: ¿cómo cambia el corte según la EDAD y según la regla YEARS?","EDAD × 10 en mayores de 50 años. YEARS: NINGUNA variable → 1.000. ALGUNA → 500.",
 ["Las 3 variables de YEARS: signos de TVP, hemoptisis y que el TEP sea lo MÁS probable","Por debajo del corte, TEP descartado","Ejemplo por edad: 80 años → corte 800"],mnemo="De Claude: «Ninguna → 1.000 · Alguna → 500». Menos sospecha, corte más generoso.",siglas=[("YEARS","regla que ajusta el corte del dímero D a la sospecha")])
# ===== B1 reserva
c2(D1,T+RS,"TEP: ¿cuál es el SÍNTOMA más frecuente, cuál el SIGNO más frecuente y cómo es la gasometría típica?","DISNEA brusca. TAQUIPNEA. HIPOXEMIA + HIPOCAPNIA + gradiente alveoloarterial AUMENTADO.",
 ["Hipocapnia (CO2 bajo) porque respira muy rápido","Gradiente alto porque el aire llega, pero la sangre no: más espacio muerto","También baja la distensibilidad del pulmón","SÍNCOPE: raro; indica afectación hemodinámica (MIR 2015 #228)","TEP grande (> 50 % de la arteria): dolor retroesternal, galope derecho, desdoblamiento del segundo tono"])
c2(D1,T+RS+" imagen","Radiografía en el TEP: ¿qué signo ESPECÍFICO es este y en qué se diferencia de la joroba de Hampton?","SIGNO DE WESTERMARK: zona más NEGRA porque no llega sangre.",
 ["Dónde mirar: hemitórax superior derecho, sin vasos","Hampton: al revés, mancha BLANCA triangular con base en la pleura = infarto","Tercer signo específico: arterias pulmonares asimétricas o hilio amputado","Lo más FRECUENTE (no específico): elevación de un hemidiafragma"],img=["NM_T6_fig1_Westermark.png"],mnemo="De Claude: «Westermark, Western: desierto sin vasos».")
c2(D1,T+RS,"Hipoxemia + hipertensión pulmonar, con radiografía de tórax NORMAL y pruebas funcionales respiratorias NORMALES: ¿qué hay que descartar?","TEP CRÓNICO.",
 ["Puede dar solo disnea","Pulmón y bronquios bien + presión alta → el problema está en los VASOS"])
c2(D1,T+RS,"Aparte del trombo, ¿qué otras EMBOLIAS pulmonares existen y en qué contexto?","SÉPTICA, GRASA, de LÍQUIDO AMNIÓTICO, GASEOSA, TUMORAL y por CUERPO EXTRAÑO.",
 ["Séptica: endocarditis o infección de un vaso","Grasa: fractura de huesos largos","Líquido amniótico: parto","La ETEV tiene 3 presentaciones: tromboflebitis superficial, TVP y TEP"])
n1=len(cards)
T="NM_T6 B2 deuda"
# ===== B2 activas 7
c2(D2,T+" fallo repe","Sospecha de TEP: ¿cuál es la prueba de ELECCIÓN y qué 3 ventajas tiene? (MIR 2025 #190)","ANGIOTC con contraste.",
 ["1) Más SENSIBLE que la gammagrafía para descartar","2) Más DISPONIBLE","3) Ve OTRAS causas: disección de aorta","Punto débil: los trombos PERIFÉRICOS","Se evita en: insuficiencia renal (bastante segura con creatinina < 2 mg/dl), embarazo y alergia al yodo → gammagrafía V/Q"],
 pista="«De ELECCIÓN» = angioTC. «GOLD STANDARD» = angiografía.")
c2(D2,T+" fallo repe imagen","Gammagrafía V/Q en el TEP: ¿qué es ALTA probabilidad, cuándo DESCARTA y en quién no sirve?","ALTA: DOS O MÁS defectos de PERFUSIÓN con VENTILACIÓN normal.",
 ["Cómo leer la imagen: arriba (ventilación) el aire llega bien; abajo (perfusión) faltan trozos","Descarta si es NEGATIVA, o si es de baja probabilidad con sospecha clínica BAJA","Con sospecha ALTA, una de baja probabilidad NO descarta","No sirve en EPOC o fibrosis: ventilación y perfusión fallan JUNTAS → angioTC","De elección si la angioTC está contraindicada"],img=["NM_T6_fig5_gammagrafia_limpia_anotada.png"],
 trampa="Son 2 O MÁS, no «más de 2» (tu fallo).")
c2(D2,T+" fallo","ECOGRAFÍA VENOSA de las piernas en la sospecha de TEP: ¿diagnostica el TEP? ¿En quién es de ELECCIÓN?","NO diagnostica el TEP, solo la TVP. De elección en la EMBARAZADA con sospecha de TEP.",
 ["En la embarazada va primero porque NO RADIA","TVP + sospecha de TEP → se asume TEP y se trata","También muy útil si hay síntomas de TVP (MIR 2014 #142)"])
c2(D2,T+" fallo","ECOGRAFÍA MULTIÓRGANO en el TEP: ¿qué mira, cuándo es positiva y qué vale si es NEGATIVA?","POSITIVA: TVP + disfunción del VD o infartos subpleurales. Basta para TRATAR.",
 ["Mira: corazón (VD), venas de las piernas y, opcional, pulmón","NEGATIVA en paciente ESTABLE: NO descarta","NEGATIVA en paciente INESTABLE: SÍ descarta, si el VD funciona bien","Útil en críticos que no se pueden mover, embarazadas y alérgicos al yodo"],
 pista="Inestable con VD normal → la causa del shock NO es un TEP.")
case(D2,T+" caso fallo","Caso (propia) · Hombre de 60 años con dolor pleurítico. La sospecha clínica de TEP es BAJA y el dímero D sale NEGATIVO. ¿Qué haces?",
 ["A) AngioTC","B) Gammagrafía de ventilación/perfusión","C) Descartar el TEP y buscar otra causa","D) Heparina de bajo peso molecular empírica"],"C) TEP DESCARTADO: busca otra causa.",
 ["Sospecha baja + dímero D negativo = FIN (valor predictivo negativo > 99 %)","A) fue tu duda: radia, usa contraste y puede llevar a anticoagular sin necesidad","B) se descarta por lo mismo: ya no hace falta imagen","D) se descarta: no se trata lo que ya está descartado"],pista="Solo sigues con la angioTC si el dímero D es POSITIVO o la sospecha es ALTA.")
c2(D2,T+" fallo repe","Sospecha de TEP: ¿qué haces según esté INESTABLE, ESTABLE con sospecha baja-media o ESTABLE con sospecha alta? (MIR 2010 #58)","INESTABLE: ecografía a pie de cama o angioTC + HNF. BAJA-MEDIA: dímero D. ALTA: HBPM ya + angioTC.",
 ["HNF en el inestable: dura POCO, por si luego hay que dar fibrinólisis","Baja-media con dímero D positivo → angioTC; HBPM solo si la prueba tarda MÁS DE 4 HORAS (te faltó)","Alta: sin dímero D; la HBPM se pone antes de la imagen","AngioTC negativa → descartado, salvo sospecha muy alta"],img=["NM_T6_fig6_algoritmo_dx.png"])
c2(D2,T+" repe imagen","Ecocardiograma en el TEP: ¿para qué sirve y qué es el signo de McCONNELL?","Ve la disfunción del VD: ESTRATIFICA el riesgo. McCONNELL: la pared lateral del VD no se mueve, pero el ÁPEX sí → TEP AGUDO.",
 ["Cómo leer la imagen: VD enorme que aplasta al VI (en eje corto, el VI queda en forma de «D»)","Si falla TODO el VD, ápex incluido → HTP CRÓNICA","Ve pocos trombos (baja sensibilidad)"],img=["NM_T6_fig4_eco_VD_dilatado.png"],
 mnemo="De Claude: «McConnell: la punta saluda, el resto se queda quieto».")
# ===== B2 reserva
c2(D2,T+RS,"EMBARAZADA con sospecha de TEP: ¿qué cortes de dímero D se usan y en qué orden van las pruebas?","DÍMERO D (500 si sospecha alta, 1.000 si baja) → DOPPLER de piernas → radiografía de tórax.",
 ["Sospecha alta: signos de TVP, hemoptisis o sin otro diagnóstico más probable","Doppler positivo → se asume TEP y se trata","Doppler negativo + radiografía NORMAL → gammagrafía de PERFUSIÓN","Doppler negativo + radiografía ALTERADA → angioTC","La dosis total que recibe el feto es muy parecida con las dos; consentimiento por escrito"],img=["NM_T6_fig7_embarazada.png"],trampa="Es la excepción: en la embarazada el dímero D se pide aunque la sospecha sea alta.")
case(D2,T+RS+" caso","Caso (propia) · Paciente en SHOCK (PA 80/50 mmHg) con sospecha de TEP, demasiado inestable para moverlo. Ecografía a pie de cama: VD dilatado con signo de McConnell y TROMBO en la vena femoral. ¿Qué haces?",
 ["A) Llevarlo a angioTC para confirmar antes de tratar","B) Dar por confirmado el TEP e iniciar la reperfusión","C) Pedir dímero D","D) Gammagrafía de ventilación/perfusión"],"B) TEP confirmado: REPERFUSIÓN ya.",
 ["TVP + disfunción del VD = ecografía multiórgano POSITIVA, suficiente para tratar","A) se descarta: moverlo es peligroso y no aporta nada","C) se descarta: la sospecha es altísima","D) se descarta: lenta y hay que trasladarlo"])
case(D2,T+RS+" caso","Caso (propia) · Paciente ESTABLE con sospecha de TEP, dímero D positivo, ALERGIA GRAVE al contraste yodado y radiografía de tórax normal. ¿Qué prueba haces?",
 ["A) AngioTC con premedicación obligatoria","B) Gammagrafía de ventilación/perfusión","C) Angiografía pulmonar","D) Repetir el dímero D en 24 horas"],"B) GAMMAGRAFÍA V/Q.",
 ["Radiografía normal → la gammagrafía se puede interpretar","A) se descarta: hay alternativa sin yodo","C) se descarta: también usa contraste yodado","D) se descarta: repetirlo no cambia nada"])
c2(D2,T+RS,"TEP: ¿cuál es el GOLD STANDARD y cuándo se usa?","ANGIOGRAFÍA PULMONAR: la más sensible y específica, pero apenas se usa.",
 ["Solo con sospecha ALTA y angioTC o gammagrafía negativas, o gammagrafía de probabilidad intermedia","Lleva contraste: contraindicada en insuficiencia renal y alergia al yodo"])
save(RAIZ+'/deudas/cards_NM_T6_B1B2.json')
A=[c for c in cards if 'reserva' not in c[2]]
print(len(cards),n1,'activas',len(A))
for f,b,t,d in cards:
    for i in re.findall('src="([^"]+)"',f+b): assert os.path.exists(RAIZ+'/media/'+i),i
