# -*- coding: utf-8 -*-
# DG T28 B4 (15 dic): cirugía, perianal y embarazo en la EII
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas', '/home/claude/mir-estudio/habilidad/bloque-mir/scripts']
from lib2 import *
import lib2
lib2.AUTO.update({"EII": "enfermedad inflamatoria intestinal", "CU": "colitis ulcerosa", "EC": "enfermedad de Crohn", "6-MP": "6-mercaptopurina", "PCR": "proteína C reactiva"})
D = "MIR::Digestivo::(Top 04) T28 Enfermedad inflamatoria intestinal::B4 Cirugia perianal y embarazo"
T = "DG_T28 B4"
c2(D, T, "Cirugía de la EII: ¿en cuál CURA y en cuál no, cuánto intestino se quita y qué % de pacientes se opera a los 5 años?",
   "COLITIS ULCEROSA: CURA; se quita TODO, nunca solo el tramo enfermo (MIR 11, 35); se opera el 16 %. CROHN: NO cura (recidiva el 75 %); se quita LO MÍNIMO; se opera el 46 %.",
   ["Por qué: la CU solo afecta a colon y recto; el Crohn puede salir en cualquier tramo", "Cortar mucho en el Crohn → SÍNDROME DE INTESTINO CORTO"], img=["DG_T28_cuadro_cirugia_CU_vs_EC.png"])
c2(D, T, "Colitis ulcerosa: cirugía URGENTE vs PROGRAMADA. Técnica e indicaciones de cada una.",
   "URGENTE: COLECTOMÍA TOTAL + ILEOSTOMÍA TERMINAL, se deja el recto (MIR 12, 226); brote refractario, megacolon sin respuesta en 24-48 h, PERFORACIÓN, HEMORRAGIA MASIVA. PROGRAMADA: PANPROCTOCOLECTOMÍA + RESERVORIO ILEOANAL en «J»; DISPLASIA GRAVE o CÁNCER (MIR), extraintestinales de difícil manejo, fármacos no tolerados, retraso del crecimiento en niños.",
   [], img=["DG_T28_fig9_cirugia_CU.png"])
c2(D, T, "RESERVORITIS: en quién aparece, frecuencia, clínica y tratamiento. (MIR 10, 29)",
   "EN QUIÉN: operado de colitis ulcerosa con RESERVORIO ILEOANAL; complicación TARDÍA más frecuente, 1 DE CADA 3. CLÍNICA: FIEBRE + DIARREA + ARTROMIALGIAS. TRATAMIENTO: ANTIBIÓTICO (ciprofloxacino o metronidazol); si no responde, desmontar el reservorio.",
   [], trampa="No es un nuevo brote de colitis: ya no hay colon ni recto.")
c2(D, T, "CROHN, cirugía resectiva: indicación MÁS FRECUENTE, otras indicaciones y las 2 técnicas.",
   "MÁS FRECUENTE: OBSTRUCCIÓN POR ESTENOSIS (MIR 24, 131). OTRAS: hemorragia, perforación, fallo de los fármacos. TÉCNICAS: RESECCIÓN CORTA con anastomosis término-terminal y ESTRICTUROPLASTIA.",
   ["Íleon distal + ciego → ILEOCEQUECTOMÍA"])
c2(D, T, "ESTRICTUROPLASTIA en el Crohn: cómo se hace y cuándo es ideal.",
   "CÓMO: se corta la estenosis A LO LARGO y se cierra A LO ANCHO; ensancha SIN quitar intestino. CUÁNDO: estenosis CORTAS y FIBROSAS, sobre todo si son varias o ya hay RESECCIONES PREVIAS.",
   ["Objetivo: evitar el síndrome de intestino corto"], img=["DG_T28_estricturoplastia.png"])
c2(D, T, "CROHN operado: ¿cómo se previene la RECIDIVA? ¿A quién se añade azatioprina?",
   "A TODOS: DEJAR DE FUMAR + METRONIDAZOL 3 MESES. ALTO RIESGO: añadir AZATIOPRINA si es FUMADOR, FISTULIZANTE o con VARIAS RESECCIONES. BAJO RIESGO: colonoscopia de control y tratar si hay actividad.",
   ["Bajo riesgo = no fumador, patrón estenosante, primera resección", "La recaída clínica suele llegar a los 3-5 años"])
c2(D, T, "ENFERMEDAD PERIANAL del Crohn: tratamiento en orden. ¿Por qué se drena primero el absceso?",
   "1) ABSCESO: DRENAJE 2) FÍSTULA: SEDAL + tratamiento médico 3) ANTIBIÓTICOS: ciprofloxacino y metronidazol, hasta 6 meses 4) AZATIOPRINA / 6-MP: si fallan, recidiva o fístula compleja 5) INFLIXIMAB + inmunosupresor 6) ADALIMUMAB si falla infliximab",
   ["Por qué drenar: inmunosuprimir con pus dentro extiende la infección"], trampa="Cirugía PRECOZ en la perianal; la resección intestinal, lo ÚLTIMO.")
c2(D, T, "EII y EMBARAZO: fármacos CONTRAINDICADOS, seguros, mejor momento y cuándo cesárea.",
   "CONTRAINDICADOS (MIR): METOTREXATO, METRONIDAZOL (todo el embarazo) y CIPROFLOXACINO (1.er trimestre). SEGUROS: AZATIOPRINA, 6-MP y BIOLÓGICOS. MEJOR MOMENTO: tras varios MESES EN REMISIÓN. CESÁREA: enfermedad perianal GRAVE o reservorio ileoanal.",
   ["Lo peor para madre y feto es la enfermedad ACTIVA: no suspender lo seguro", "Con metotrexato: cambiarlo ANTES de concebir", "Riesgo del hijo: mayor, sobre todo en el Crohn (2 %)"],
   trampa="La fertilidad NO baja «siempre»: solo con enfermedad ACTIVA o RESERVORIO ileoanal.")
c2(D, T, "Cuadro resumen T28 (1/2) · CU vs CROHN: localización, profundidad, biopsia, clínica, tabaco, anticuerpo y enema opaco.",
   "COLITIS ULCEROSA: recto siempre y CONTINUA; MUCOSA; abscesos crípticos y pseudopólipos; diarrea con SANGRE y tenesmo; el tabaco PROTEGE; p-ANCA; botón de camisa. CROHN: boca a ano, PARCHEADA; TRANSMURAL; GRANULOMAS no caseificantes; dolor en fosa ilíaca derecha y adelgazamiento; el tabaco EMPEORA; ASCA; empedrado.",
   [], img=["DG_T28_cuadro_resumen_CU_vs_EC.png"])
c2(D, T, "Cuadro resumen T28 (2/2) · CU vs CROHN: complicación estrella, extraintestinal «suya», mantenimiento, corticorrefractario y cirugía.",
   "COLITIS ULCEROSA: MEGACOLON; pioderma, colangitis esclerosante y colangiocarcinoma; 5-ASA; CICLOSPORINA o biológico; la cirugía CURA. CROHN: ESTENOSIS, fístulas y perianal; casi todas las demás; AZATIOPRINA; BIOLÓGICO (ciclosporina no); la cirugía NO cura.",
   [], img=["DG_T28_cuadro_resumen_CU_vs_EC.png"])
case(D, T + " caso", "Caso (MIR 2024 #131, reescrita) · Mujer de 26 años con dolor en fosa ilíaca derecha, diarrea crónica y pérdida de 9 kg. Hemoglobina 10,1 g/dl (normal 12-16) y PCR elevada. Colonoscopia: aftas y estenosis infranqueable en el ciego, resto del colon normal. Resonancia: afectación del íleon distal. No responde al tratamiento médico. ¿Cirugía?",
   ["A) Panproctocolectomía con reservorio ileoanal", "B) Hemicolectomía derecha ampliada", "C) Ileocequectomía", "D) Colostomía terminal"],
   "C) ILEOCEQUECTOMÍA: es CROHN, se quita LO MÍNIMO.",
   ["Paso a paso: aftas + colon normal + fosa ilíaca derecha = Crohn → enfermo: íleon distal y ciego → se quita solo eso", "A) se descarta: es la de la colitis ulcerosa", "B) se descarta: quita colon sano de más", "D) se descarta: no quita la zona enferma"])
case(D, T + " caso", "Caso · Mujer de 30 años con Crohn en remisión desde hace 10 meses con metotrexato. Nunca ha probado la azatioprina y desea quedarse embarazada este año. ¿Qué le aconsejas?",
   ["A) Seguir con metotrexato", "B) Cambiar a azatioprina y comprobar que sigue en remisión antes de concebir", "C) Suspender todo el tratamiento", "D) Desaconsejar el embarazo, porque la EII reduce siempre la fertilidad"],
   "B) CAMBIAR A AZATIOPRINA antes de concebir.",
   ["A) se descarta: metotrexato CONTRAINDICADO en el embarazo", "C) se descarta: sin tratamiento puede haber un brote, que es lo peor para el feto", "D) se descarta por el «siempre»: la fertilidad solo baja con enfermedad activa o reservorio"])
save('/home/claude/mir-estudio/bloques/2026-12-15/cards_DG_T28_B4.json'); print(len(cards))
