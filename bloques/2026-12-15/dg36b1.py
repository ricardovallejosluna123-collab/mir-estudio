# -*- coding: utf-8 -*-
# DG T36 B1 (15 dic): reflujo y Barrett
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas', '/home/claude/mir-estudio/habilidad/bloque-mir/scripts']
from lib2 import *
import lib2
lib2.AUTO.update({"ERGE": "enfermedad por reflujo gastroesofágico", "EEI": "esfínter esofágico inferior", "IBP": "inhibidor de la bomba de protones (omeprazol y similares)",
 "H. pylori": "Helicobacter pylori", "T1a": "tumor limitado a la mucosa", "T1b": "tumor que llega a la submucosa"})
D = "MIR::Digestivo::(Top 05) T36 Enfermedades inflamatorias del esofago::B1 Reflujo y Barrett"
T = "DG_T36 B1"
c2(D, T, "ERGE: mecanismo principal, ¿los síntomas indican la gravedad de las lesiones? y papel de H. pylori.",
   "MECANISMO: RELAJACIONES TRANSITORIAS del EEI, cortas y muy frecuentes. SÍNTOMAS: NO se correlacionan con las lesiones (MIR 15, 39). HELICOBACTER PYLORI: PROTEGE (su amonio neutraliza ácido); NO se erradica para tratar el reflujo (MIR).",
   ["También: hernia de hiato (muchos con hernia no tienen reflujo), ondas débiles, vaciamiento gástrico lento"])
c2(D, T, "ERGE, síntomas: el más frecuente, qué sugieren la ODINOFAGIA y la DISFAGIA según su intensidad.",
   "MÁS FRECUENTE: PIROSIS, la que mejor predice el diagnóstico; que falte NO descarta reflujo (MIR). SEGUNDO: regurgitación. ODINOFAGIA: ÚLCERA. DISFAGIA LEVE: motor. DISFAGIA MODERADA: estenosis péptica. DISFAGIA GRAVE, PROGRESIVA y para sólidos: CÁNCER.",
   ["El dolor torácico es atípico, pero SÍ es esofágico", "Odinofagia = dolor al tragar; disfagia = dificultad al tragar"])
c2(D, T, "ERGE: 4 síndromes EXTRAESOFÁGICOS con asociación ESTABLECIDA y 4 con asociación PROPUESTA (Montreal). (MIR 12, 31)",
   "ESTABLECIDA: TOS, LARINGITIS, ASMA y EROSIONES DENTALES. PROPUESTA: faringitis, sinusitis, fibrosis pulmonar idiopática y otitis media recurrente.",
   [], img=["DG_T36_tabla1_Montreal.png"])
c2(D, T, "REFLUJO: ¿cuándo basta con IBP, cuándo GASTROSCOPIA directa y cuándo pH-METRÍA de 24 h?",
   "IBP 8 SEMANAS sin pruebas: JOVEN, clínica típica y SIN alarma. GASTROSCOPIA DIRECTA: inicio desde los 50-55 AÑOS o SIGNOS DE ALARMA. PH-METRÍA DE 24 H: NO responde y gastroscopia NORMAL, ANTES DE LA CIRUGÍA antirreflujo, si recae tras ella o si solo hay síntomas atípicos.",
   ["Gastroscopia: poco sensible para reflujo, la mejor para ver ESOFAGITIS", "IMPEDANCIOMETRÍA: la MÁS SENSIBLE; ve reflujo ácido (pH < 4), débilmente ácido, alcalino y gaseoso"], img=["DG_T36_flujo_ERGE.png"])
c2(D, T, "Reflujo: SIGNOS DE ALARMA de neoplasia que obligan a endoscopia alta.",
   "PÉRDIDA DE PESO, SANGRADO, DISFAGIA, ODINOFAGIA, VÓMITOS tras la ingesta y NOCTURNIDAD.",
   [], img=["DG_T36_recuerda_signos_alarma.png"], pista="Antes de elegir un fármaco, busca un signo de alarma en el enunciado.")
c2(D, T, "ERGE, tratamiento: fármaco de elección y duración, cuándo DOBLE DOSIS, y cirugía antirreflujo (técnica, indicación y qué NO consigue).",
   "ELECCIÓN: IBP 8 SEMANAS y luego a demanda (MIR). DOBLE DOSIS: no responde, solo síntomas atípicos, esofagitis GRAVE o BARRETT. CIRUGÍA: FUNDUPLICATURA DE NISSEN (360°, laparoscópica) si es refractario, persistente o no tolera IBP.",
   ["Medidas: comidas pequeñas, evitar grasa, café, alcohol, chocolate y tabaco, no acostarse tras comer, elevar el cabecero", "Alginatos o antihistamínicos H2 si es leve; procinéticos si predomina la regurgitación", "Endoscópicas (Stretta, TIF): casos seleccionados, menos eficaces que la cirugía"],
   trampa="El Nissen controla los síntomas igual que los IBP, pero NO elimina el Barrett NI reduce el cáncer (MIR).")
c2(D, T, "ESOFAGITIS EROSIVA: clasificación de Los Ángeles y tratamiento según el grado. (MIR 26, 149)",
   "LEVE (A y B): IBP 8 semanas. GRAVE (C y D): IBP a DOBLE DOSIS + GASTROSCOPIA DE CONTROL + MANTENIMIENTO a largo plazo.",
   ["Es la complicación MÁS FRECUENTE del reflujo; tercio inferior", "Así lo preguntó el MIR 2026 #149: grado C → mantenimiento con IBP a largo plazo; falso que basten 2 semanas o antihistamínicos H2"])
c2(D, T, "ERGE: ESTENOSIS péptica y HEMORRAGIA. Dónde, cómo se presentan y qué hacer.",
   "ESTENOSIS (10 %): tercio DISTAL; disfagia en quien tenía pirosis; BIOPSIAR SIEMPRE y DILATAR por endoscopia (MIR). HEMORRAGIA: lo habitual es la pérdida crónica → ANEMIA FERROPÉNICA; la hematemesis es rara.",
   [])
c2(D, T, "ESÓFAGO DE BARRETT: definición histológica, aspecto endoscópico, cómo se confirma y riesgo de cáncer. (MIR 18, 40; 17, 12)",
   "HISTOLOGÍA: el epitelio ESCAMOSO cambia a CILÍNDRICO INTESTINAL con CÉLULAS CALICIFORMES. ENDOSCOPIA: mucosa ROSADA o ASALMONADA en LENGÜETAS o LLAMAS. CONFIRMACIÓN: siempre BIOPSIA. CÁNCER: ADENOCARCINOMA, 0,5 % al año.",
   ["En la imagen: caliciformes = huecos blancos y redondos", "Largo (> 3 cm) o corto (< 3 cm), los DOS pueden malignizar", "1 de cada 4 no tiene síntomas"],
   img=["DG_T36_fig2_endoscopia_Barrett.png", "DG_T36_fig3_caliciformes.png", "DG_T36_fig1_histologia_Barrett.png"])
c2(D, T, "BARRETT: seguimiento y tratamiento SIN displasia, con BAJO grado y con ALTO grado. ¿Y el IBP?",
   "SIN DISPLASIA: < 1 cm no; 1-3 cm cada 5 AÑOS; > 3 cm cada 3 AÑOS; > 10 cm a centro de referencia. BAJO GRADO: revisar a los 6 MESES; si se confirma, ABLACIÓN (MIR 26, 148). ALTO GRADO (2 patólogos): revisar a los 3 MESES; si se confirma, ABLACIÓN. IBP: SIEMPRE, con cualquier grado (MIR).",
   ["Reflujo no complicado o hernia de hiato: SIN seguimiento (MIR 13, 46)"], img=["DG_T36_flujo_Barrett.png"], pista="Primero mira la DISPLASIA; los centímetros solo importan si NO la hay.")
c2(D, T, "BARRETT con displasia confirmada: ¿RESECCIÓN MUCOSA, RADIOFRECUENCIA o esofaguectomía? ¿Y si hay adenocarcinoma precoz?",
   "LESIÓN VISIBLE: RESECCIÓN MUCOSA endoscópica, da muestra al patólogo. MUCOSA PLANA: RADIOFRECUENCIA, destruye y no da muestra. ESOFAGUECTOMÍA: reservada a jóvenes sin otras enfermedades. T1a: endoscopia SIEMPRE.",
   ["T1b: endoscopia solo si invade < 500 µm, está bien o moderadamente diferenciado, sin invasión vascular o linfática y con márgenes libres"])
case(D, T + " caso", "Caso (MIR 2026 #148, reescrita) · Varón de 61 años, obeso, con pirosis desde hace 18 años. Gastroscopia: 5 cm de mucosa asalmonada sin nódulos. Biopsia: metaplasia intestinal con displasia de bajo grado, confirmada por un segundo patólogo experto. ¿Actitud?",
   ["A) IBP a demanda y gastroscopia en 3 años", "B) Ablación con radiofrecuencia, manteniendo el IBP", "C) Esofaguectomía", "D) Funduplicatura de Nissen"],
   "B) RADIOFRECUENCIA + IBP: displasia de bajo grado CONFIRMADA en mucosa PLANA.",
   ["Paso a paso: ¿displasia? sí → ¿confirmada? sí → ablación → ¿nódulo? no → radiofrecuencia", "A) se descarta: 3 años es para > 3 cm SIN displasia, y el IBP va siempre, no a demanda", "C) se descarta: demasiado agresiva", "D) se descarta: no elimina la metaplasia"])
case(D, T + " caso", "Caso (MIR 2022 #209, reescrita) · Varón de 55 años con pirosis de larga evolución. Gastroscopia: mucosa rosada que asciende en llamas, sin erosiones. Biopsia: epitelio metaplásico intestinal, 28 eosinófilos por campo, sin displasia. ¿Diagnóstico?",
   ["A) Esófago de Barrett", "B) Esofagitis eosinofílica", "C) Enfermedad por reflujo no erosiva", "D) Esofagitis grado B de Los Ángeles"],
   "A) BARRETT: lo decide la METAPLASIA, no los eosinófilos.",
   ["B) se descarta: el reflujo también puede dar > 15 eosinófilos, y aquí hay metaplasia", "C) se descarta: la endoscopia sería normal", "D) se descarta: no hay erosiones"], pista="Metaplasia manda sobre eosinófilos.")
case(D, T + " caso", "Caso · Varón de 63 años con pirosis antigua bien controlada. Desde hace 2 meses le cuesta tragar, primero carne y ahora también puré, y ha perdido 7 kg. ¿Qué haces?",
   ["A) Doblar el IBP y revisar en 8 semanas", "B) pH-metría de 24 horas", "C) Añadir un procinético", "D) Gastroscopia con biopsias sin demora"],
   "D) GASTROSCOPIA CON BIOPSIAS YA: disfagia progresiva + pérdida de peso = ALARMA.",
   ["Disfagia de sólidos a blandos = CÁNCER hasta demostrar lo contrario", "A) se descarta: se pierden 2 meses con un posible tumor", "B y C) se descartan: no descartan cáncer"])
save('/home/claude/mir-estudio/bloques/2026-12-15/cards_DG_T36_B1.json'); print(len(cards))
