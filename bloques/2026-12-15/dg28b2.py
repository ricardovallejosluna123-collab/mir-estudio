# -*- coding: utf-8 -*-
# DG T28 B2 (15 dic): complicaciones de la EII
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas', '/home/claude/mir-estudio/habilidad/bloque-mir/scripts']
from lib2 import *
import lib2
lib2.AUTO.update({"EII": "enfermedad inflamatoria intestinal", "CU": "colitis ulcerosa", "EC": "enfermedad de Crohn", "CCR": "cáncer colorrectal",
 "CEP": "colangitis esclerosante primaria", "DAG": "displasia de alto grado", "HLA-B27": "antígeno ligado a las espondiloartritis", "RM": "resonancia magnética",
 "TVP": "trombosis venosa profunda", "i.v.": "intravenoso", "CMV": "citomegalovirus"})
D = "MIR::Digestivo::(Top 04) T28 Enfermedad inflamatoria intestinal::B2 Complicaciones"
T = "DG_T28 B2"
c2(D, T, "MEGACOLON TÓXICO (colitis ulcerosa): definición con su valor, 4 desencadenantes y prueba CONTRAINDICADA.",
   "DEFINICIÓN: colon dilatado NO obstructivo ≥ 5,5 CM + TOXICIDAD SISTÉMICA. DESENCADENANTES: opiáceos, anticolinérgicos, HIPOPOTASEMIA y enema opaco o preparación para colonoscopia en pleno brote. CONTRAINDICADA: COLONOSCOPIA COMPLETA, por riesgo de PERFORACIÓN.",
   ["Por qué se dilata: la inflamación atraviesa la mucosa y daña el tono neuromuscular; el colon se llena de gas y la pared se adelgaza", "En la radiografía simple: gas oscuro que ocupa un colon muy ancho"],
   img=["DG_T28_fig3_megacolon.png"], det="Brote grave de CU + distensión + fiebre + colon ≥ 5,5 cm. Ojo: pueden BAJAR las deposiciones y el paciente estar peor.")
c2(D, T, "MEGACOLON TÓXICO: tratamiento en orden, con sus tiempos.",
   "1) Quitar el desencadenante + CORTICOIDES i.v. a dosis altas + ANTIBIÓTICO de amplio espectro + nutrición parenteral 2) sin respuesta en 24-48 H → rescate con un BIOLÓGICO 3) sin mejoría en horas-días o complicación → COLECTOMÍA TOTAL + ILEOSTOMÍA TERMINAL URGENTE",
   ["Sin cirugía, la mortalidad puede superar el 30 %"], img=["DG_T28_flujo_megacolon.png"])
c2(D, T, "Cirugía URGENTE del megacolon tóxico: ¿por qué se DEJA EL RECTO y no se hace anastomosis ni reservorio?",
   "El paciente está grave y el TEJIDO ES FRIABLE: las suturas fallan y operar el recto alarga la cirugía. Además deja abierta la RECONSTRUCCIÓN en un SEGUNDO TIEMPO.",
   ["URGENTE: colectomía total + ileostomía terminal", "PROGRAMADA: panproctocolectomía + reservorio ileoanal"],
   trampa="El MIR ofrece la «proctocolectomía total»: es la cirugía PROGRAMADA, no la urgente (MIR 26, 94).")
c2(D, T, "Brote grave de colitis ulcerosa o megacolon: ¿qué corticoide i.v. se usa, a qué dosis y por qué suele preferirse a la hidrocortisona?",
   "METILPREDNISOLONA i.v. 1 MG/KG/DÍA (unos 60 mg/día). Retiene menos sodio y hace perder MENOS POTASIO que la hidrocortisona.",
   ["Alternativa (guías europeas): hidrocortisona 100 mg cada 6 h; eficacia parecida"], recuerda="la HIPOPOTASEMIA favorece el megacolon tóxico.")
c2(D, T, "ENFERMEDAD PERIANAL del Crohn: frecuencia, qué incluye, 3 datos que la hacen sospechar y prueba de referencia.",
   "FRECUENCIA: 30 % de los Crohn. INCLUYE: fístulas, fisuras y abscesos. SOSPECHA: lesiones MÚLTIPLES, de localización ATÍPICA y POCO SINTOMÁTICAS. PRUEBA DE REFERENCIA: EXPLORACIÓN BAJO ANESTESIA por cirujano experto.",
   ["Permite colocar SEDALES (hilos): evitan que la fístula se cierre antes de tiempo y forme un ABSCESO", "Ecografía endoanal y RM pélvica: abscesos, trayectos y esfínter"],
   trampa="Es INDEPENDIENTE del brote: puede haber mucha enfermedad perianal SIN clínica intestinal (MIR).")
c2(D, T, "Manifestaciones extraintestinales de la EII: ¿qué significa que «SIGAN AL BROTE» (paralelas) o que sean INDEPENDIENTES? ¿Cómo cambia el tratamiento?",
   "PARALELA: empeora y mejora A LA VEZ que el intestino → se trata TRATANDO EL BROTE (MIR 12, 34). INDEPENDIENTE: puede aparecer con el intestino TRANQUILO → necesita SU PROPIO tratamiento (MIR 20, 100).",
   ["Ejemplo paralelo: eritema nodoso, sale con el brote y se va con él", "Ejemplo independiente: fístula perianal sin diarrea"], img=["DG_T28_cuadro_extraintestinales.png"])
c2(D, T, "EII: ¿cuáles son las manifestaciones de curso INDEPENDIENTE del brote? (mnemotecnia)",
   "ESPONDILITIS, SACROILEÍTIS, UVEÍTIS, PIODERMA GANGRENOSO, COLANGITIS ESCLEROSANTE y enfermedad PERIANAL.",
   ["Siguen al brote: ERITEMA NODOSO, EPIESCLERITIS, AFTAS ORALES y la artritis periférica de pocas articulaciones grandes"],
   img=["DG_T28_mnemo_ElSA_PICOr_ANO.png", "DG_T28_recuerda_curso_independiente.png"], mnemo="«ElSA tiene Un PICOr en el ANO».")
c2(D, T, "¿Qué 3 manifestaciones extraintestinales son más frecuentes en la COLITIS ULCEROSA que en el Crohn?",
   "PIODERMA GANGRENOSO, COLANGITIS ESCLEROSANTE y COLANGIOCARCINOMA.",
   ["TODAS las demás son más frecuentes en el CROHN, también la espondilitis", "Aparecen en el 35 % de los pacientes e indican un curso más grave"], img=["DG_T28_recuerda_CU_mas_frecuente.png"])
c2(D, T, "ERITEMA NODOSO vs PIODERMA GANGRENOSO en la EII: aspecto, curso y tratamiento.",
   "ERITEMA NODOSO: nódulos rojo-violáceos DOLOROSOS, bilaterales, PRETIBIALES, SIN cicatriz; PARALELO → tratar el brote. PIODERMA GANGRENOSO: pústula que se abre en ÚLCERA de BORDE VIOLÁCEO con pus; INDEPENDIENTE → CORTICOIDES SISTÉMICOS o INFLIXIMAB.",
   ["El eritema nodoso es la cutánea MÁS TÍPICA; el pioderma es más propio de la CU", "El pus del pioderma NO es infección: cultivo NEGATIVO"],
   img=["DG_T28_eritema_nodoso.png", "DG_T28_fig2_pioderma.png"], det="Úlcera violácea con pus + cultivo negativo + no mejora con antibiótico = pioderma.")
c2(D, T, "Ojo rojo en la EII: EPIESCLERITIS vs UVEÍTIS. Visión, curso, asociación y tratamiento.",
   "EPIESCLERITIS: ojo rojo y dolor, VE BIEN; la ocular más frecuente; PARALELA al brote. UVEÍTIS: ojo rojo, dolor, VISIÓN BORROSA y FOTOFOBIA; HLA-B27; INDEPENDIENTE; URGENCIA (puede dejar ciego) → corticoides tópicos o sistémicos, infliximab.",
   [], pista="Ve bien → epiescleritis. Ve borroso → uveítis.")
c2(D, T, "COLANGITIS ESCLEROSANTE PRIMARIA en la EII: ¿cuándo sospecharla, se cura con la colectomía y qué 2 cánceres aumenta?",
   "SOSPECHA: COLITIS ULCEROSA + COLESTASIS (fosfatasa alcalina alta). COLECTOMÍA: NO la cura, es INDEPENDIENTE (MIR). CÁNCERES: COLON y COLANGIOCARCINOMA.",
   ["En la colangiorresonancia: estenosis y dilataciones alternas de la vía biliar", "Colonoscopia de cribado DESDE que se diagnostica la colangitis"],
   trampa="La colangitis BILIAR primaria NO aumenta el riesgo de CCR; la ESCLEROSANTE sí (MIR 18, 79).")
c2(D, T, "CRIBADO DE CCR en la EII: cuándo empieza (general, con colangitis esclerosante y con solo proctitis), técnica y cada cuánto se repite.",
   "GENERAL: a los 8 AÑOS del diagnóstico (MIR 16, 69). CON CEP: DESDE el diagnóstico de la CEP (MIR 13, 2). SOLO PROCTITIS: sin cribado especial. TÉCNICA: colonoscopia + CROMOENDOSCOPIA con biopsias dirigidas, en REMISIÓN. INTERVALO: 1-5 AÑOS según el riesgo (MIR 26, 155).",
   ["Acortan el intervalo: inflamación activa, colitis extensa, displasia o estenosis previas, familiares con CCR y CEP", "Así lo preguntó el MIR 2026 #155: colitis extensa de 10 años, en remisión y sin displasia → cromoendoscopia cada 3-5 años"],
   img=["DG_T28_flujo_cribado_CCR.png"], trampa="No es «siempre cada 5 años», y las biopsias al azar NO han sustituido a la cromoendoscopia.")
c2(D, T, "Colonoscopia de cribado en la EII: ¿qué haces si hay displasia en un PÓLIPO, displasia de ALTO GRADO en mucosa PLANA o un CÁNCER?",
   "PÓLIPO bien delimitado: POLIPECTOMÍA. DAG EN MUCOSA PLANA: CIRUGÍA (MIR 15, 38): en la CU, PANPROCTOCOLECTOMÍA con anastomosis ileoanal; en el Crohn, hemicolectomía. CÁNCER: tratarlo como CCR; en la CU se quita TODO el colon y el recto (MIR 17, 74).",
   ["Por qué todo: en la CU toda la mucosa está en riesgo", "CCR en la EII: riesgo 1-5 veces mayor tras 30 años, igual en CU y Crohn de colon; más MULTICÉNTRICO"])
c2(D, T, "EII: complicación hematológica MÁS FRECUENTE, PRINCIPAL CAUSA DE MUERTE y manifestaciones del riñón.",
   "MÁS FRECUENTE: ANEMIA (30 %), de causa múltiple. PRINCIPAL CAUSA DE MUERTE: TROMBOSIS VENOSA o EMBOLIA PULMONAR (4 %), incluso en remisión. RIÑÓN: cálculos de ÁCIDO ÚRICO u OXALATO CÁLCICO y AMILOIDOSIS secundaria (proteinuria).",
   ["También: linfoma no Hodgkin, esteatosis y colelitiasis", "ARTICULARES: las extraintestinales más frecuentes (20 %)", "Corticoides prolongados → osteoporosis: añadir calcio y vitamina D"])
case(D, T + " caso", "Caso (MIR 2020 #100, reescrita) · Varón de 28 años con enfermedad de Crohn y dolor lumbar inflamatorio. Se le diagnostica espondilitis anquilosante. Señale la afirmación FALSA:",
   ["A) Es más frecuente en el Crohn que en la colitis ulcerosa", "B) Su evolución es lenta y progresiva", "C) Su actividad mejora y empeora a la par que los brotes intestinales", "D) No remite con glucocorticoides"],
   "C) Que vaya a la par de los brotes: es FALSA, porque la espondilitis es INDEPENDIENTE.",
   ["Paso a paso: piden la FALSA → espondilitis = la E de «ElSA tiene Un PICOr en el ANO» → independiente → no sigue al brote", "A) se descarta: es verdadera; solo pioderma, colangitis esclerosante y colangiocarcinoma son más de la CU", "B) se descarta: es verdadera, es crónica", "D) se descarta: es verdadera; los corticoides calman el intestino, no la columna"],
   pista="«A la par que los brotes» = paralela. Comprueba si está en ElSA-PICOr-ANO.")
case(D, T + " caso", "Caso · Mujer de 44 años con colitis ulcerosa EN REMISIÓN. Las lesiones de la imagen empezaron como pústulas. Dos cultivos han sido negativos y no mejora con antibióticos. ¿Actitud?",
   ["A) Ampliar el antibiótico", "B) Corticoides sistémicos, aunque la colitis esté inactiva", "C) Tratar solo la colitis", "D) Reposo y antiinflamatorios"],
   "B) CORTICOIDES SISTÉMICOS: es un PIODERMA GANGRENOSO.",
   ["En la imagen: borde VIOLÁCEO e irregular y fondo con pus", "A) se descarta: cultivos negativos, no es infección", "C) se descarta: es independiente y la colitis está en remisión", "D) se descarta: eso es el eritema nodoso (nódulos, no úlceras)"], fimg=["DG_T28_fig2_pioderma.png"])
save('/home/claude/mir-estudio/bloques/2026-12-15/cards_DG_T28_B2.json'); print(len(cards))
