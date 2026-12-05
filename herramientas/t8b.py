# -*- coding: utf-8 -*-
# CD T8 parte (b) (deuda, 4 dic): estenosis aórtica, insuficiencia aórtica, valvulopatías derechas y prótesis. Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.CD)
lib2.AUTO.update({"EAo": "estenosis aórtica", "IAo": "insuficiencia aórtica", "AVA": "área valvular aórtica", "TAVI": "implante percutáneo de válvula aórtica",
                  "SAVR": "recambio quirúrgico de válvula aórtica", "FA": "fibrilación auricular", "BNP": "péptido natriurético cerebral",
                  "IT": "insuficiencia tricuspídea", "AVK": "antagonistas de la vitamina K (acenocumarol, warfarina)", "INR": "índice de coagulación (normal ≈ 1)",
                  "AAS": "ácido acetilsalicílico (aspirina)", "ACOD": "anticoagulantes orales directos", "HVI": "hipertrofia del ventrículo izquierdo",
                  "TEER": "reparación percutánea borde a borde", "AV": "auriculoventricular", "HTP": "hipertensión pulmonar", "PA": "presión arterial"})
D1 = "MIR::Cardiologia::(Top 05) T8 Valvulopatias::B4 Estenosis aortica"
D2 = "MIR::Cardiologia::(Top 05) T8 Valvulopatias::B5 Insuficiencia aortica, derechas y protesis"
T1, T2 = "CD_T8 B4", "CD_T8 B5"

# ---------- Estenosis aórtica
c2(D1, T1, "ESTENOSIS AÓRTICA: causa más frecuente en el ANCIANO y en el JOVEN (< 50 años). ¿Con qué se asocia la reumática?",
   "ANCIANO: DEGENERATIVA CALCIFICADA (comparte factores de riesgo con la aterosclerosis). JOVEN: degenerativa sobre válvula BICÚSPIDE (MIR 26, 118; MIR 21, 129).",
   ["La reumática casi siempre va con afectación MITRAL.", "La bicúspide además suele DILATAR la raíz aórtica."],
   trampa="En el joven es BICÚSPIDE, no unicúspide (la unicúspide es rarísima; así cayó en el MIR 26).")
c2(D1, T1, "ESTENOSIS AÓRTICA: tríada clínica, cuál es la más frecuente y qué pronóstico tiene la disnea.",
   "ANGINA (la más frecuente, de esfuerzo) + SÍNCOPE DE ESFUERZO + DISNEA (IC). Con disnea la supervivencia es de unos 2 AÑOS sin tratamiento.",
   ["Síncope en REPOSO → piensa en arritmia (FA, FV, bloqueo).", "Es la valvulopatía que MÁS se asocia a MUERTE SÚBITA."],
   mnemo="«A-S-Í»: Angina, Síncope, Insuficiencia cardiaca (y en ese orden de pronóstico: peor la IC).",
   img=["CD_T8_fig10_auscultacion_EAo.png"])
c2(D1, T1, "ESTENOSIS AÓRTICA: cómo es el SOPLO y dónde se irradia. ¿Qué es el fenómeno de Gallavardin?",
   "SISTÓLICO, ÁSPERO, ROMBOIDAL (eyectivo), en FOCO AÓRTICO (2.º espacio intercostal derecho), irradiado a CUELLO y CARÓTIDAS (MIR 22, 122). Gallavardin = se irradia a la PUNTA y parece una insuficiencia mitral.",
   ["La intensidad NO se correlaciona con la severidad: si se hace más suave puede ser que el VI está fallando (mal pronóstico).", "Disminuye con Valsalva (al revés que la MCH)."])
c2(D1, T1, "ESTENOSIS AÓRTICA: 4 signos de SEVERIDAD en la exploración.",
   "1) PULSO PARVUS ET TARDUS (pequeño y lento) 2) 2.º RUIDO DISMINUIDO o ABOLIDO 3) DESDOBLAMIENTO PARADÓJICO del 2R 4) Frémito y soplo que pierde intensidad por claudicación del VI.",
   ["Si el 2R se desdobla NORMAL, una EAo severa es poco probable (MIR 26, 118)."],
   det="Anciano + soplo sistólico aórtico + 2R apagado + pulso parvus et tardus = EAo SEVERA.")
c2(D1, T1, "¿Qué es el SÍNDROME DE HEYDE?",
   "ESTENOSIS AÓRTICA + HEMORRAGIA DIGESTIVA BAJA por ANGIODISPLASIA de colon.", [])
c2(D1, T1, "ESTENOSIS AÓRTICA: prueba de elección y los 2 criterios ecográficos de SEVERIDAD. Si no concuerdan, ¿cuál se prioriza?",
   "ECOCARDIOGRAMA. SEVERA: GRADIENTE MEDIO ≥ 40 mmHg y/o ÁREA (AVA) ≤ 1 cm² (MIR 24, 12). Si no concuerdan se prioriza el GRADIENTE.",
   ["Gradiente ≥ 40 con AVA > 1 → severa, salvo HIPERFLUJO pasajero (anemia, hipertiroidismo).", "AVA ≤ 1 con gradiente < 40 y flujo NORMAL (> 35 ml/m²) → MODERADA."],
   img=["CD_T8_fig11_severidad_EAo.png"],
   mnemo="«40 y 1»: gradiente 40 mmHg, área 1 cm².")
c2(D1, T1, "EAo de BAJO FLUJO y BAJO GRADIENTE: definición y las 2 pruebas para confirmar si es severa.",
   "AVA ≤ 1 cm² + gradiente < 40 mmHg + volumen sistólico indexado ≤ 35 ml/m². 1) FEVI < 50 %: ECO DE ESTRÉS CON DOBUTAMINA. 2) FEVI ≥ 50 % o sin reserva de flujo: TAC con SCORE DE CALCIO.",
   ["Dobutamina (si el flujo sube ≥ 20 %): AVA sigue ≤ 1 = SEVERA; AVA sube > 1 = PSEUDOSEVERA.", "Calcio severo: > 2000 unidades Agatston en hombres, > 1200 en mujeres."],
   trampa="La ergometría NO se hace en sintomáticos (ya tienen indicación): solo en ASINTOMÁTICOS (MIR 26, 120).")
c2(D1, T1, "ESTENOSIS AÓRTICA SEVERA: indicaciones de recambio valvular (3) y qué se hace en el asintomático.",
   "1) SÍNTOMAS 2) FEVI < 50 % 3) Asintomático con riesgo quirúrgico BAJO, sobre todo si es muy severa (gradiente ≥ 60), progresa rápido, mucho calcio o BNP > 3 veces lo normal.",
   ["ASINTOMÁTICO → ERGOMETRÍA: si da síntomas o baja la PA → intervenir (MIR 26, 120).", "Tratamiento de elección: SUSTITUCIÓN por PRÓTESIS (MIR 26, 83). La valvuloplastia solo es un PUENTE."],
   recuerda="Niños y adolescentes con EAo severa: intervenir SIEMPRE, mejor VALVULOPLASTIA con balón (válvulas flexibles).")
c2(D1, T1, "TAVI vs CIRUGÍA (SAVR): cuándo se elige cada una.",
   "≥ 70 AÑOS: TAVI (MIR 23, 124). < 70 años con riesgo quirúrgico BAJO: SAVR. < 70 años con riesgo moderado-alto: individualizar (Heart Team).",
   ["TAVI: por vía FEMORAL; antes se hace un TAC (anatomía y coronarias; si hay estenosis > 90 %, se revasculariza en el mismo acto)."],
   mnemo="«A los 70, por la ingle»: ≥ 70 años = TAVI transfemoral.")
c2(D1, T1, "Complicaciones MÁS frecuentes con TAVI que con cirugía (3), y las que son más frecuentes con cirugía.",
   "TAVI: 1) BLOQUEO AV y bloqueo de rama izquierda (MIR 25, 101) 2) Complicaciones VASCULARES del acceso 3) LEAKS perivalvulares (insuficiencia aórtica). CIRUGÍA: más SANGRADO grave, insuficiencia RENAL aguda y FA. Ictus: igual.",
   ["El bloqueo es porque el haz de His pasa justo debajo de la válvula aórtica: al «hinchar» la prótesis se comprime. Más con válvulas AUTOEXPANDIBLES."])
c2(D1, T1, "ESTENOSIS AÓRTICA: tratamiento médico y qué fármacos se evitaban. ¿Por qué empeora tanto la FA?",
   "Solo SINTOMÁTICO (el de la IC) hasta operar. Los vasodilatadores se consideraban contraindicados, pero los IECA son seguros. La FA quita la contracción auricular (clave con un VI rígido) y la taquicardia acorta la diástole.",
   [], recuerda="El tratamiento médico de las valvulopatías NO mejora el pronóstico; solo la cirugía lo hace.")

# ---------- Insuficiencia aórtica
c2(D2, T2, "INSUFICIENCIA AÓRTICA: causa más frecuente CRÓNICA y AGUDA.",
   "CRÓNICA: DEGENERATIVA sobre válvula tricúspide (luego bicúspide y dilatación de la raíz: aneurisma, Marfan). AGUDA: ENDOCARDITIS, seguida de DISECCIÓN DE AORTA.",
   [], det="IAo NUEVA + dolor torácico + derrame pericárdico = DISECCIÓN de aorta proximal (MIR 25, 103).")
c2(D2, T2, "INSUFICIENCIA AÓRTICA: cómo son el PULSO y la PA, y qué es el signo de Hill.",
   "Pulso SALTÓN (magnus et celer, hiperdinámico): PAS ALTA y PAD MUY BAJA (presión de pulso amplia). HILL: PA sistólica POPLÍTEA > humeral en más de 20 mmHg (MIR 16, 62).",
   [], recuerda="Pulsos saltones en un caso MIR = INSUFICIENCIA AÓRTICA o DUCTUS arterioso persistente.")
c2(D2, T2, "INSUFICIENCIA AÓRTICA: SOPLO típico, dónde se oye mejor y qué es el soplo de AUSTIN FLINT.",
   "DIASTÓLICO PRECOZ, decreciente, de alta frecuencia, en foco aórtico y FOCO DE ERB (3.er espacio paraesternal izquierdo); mejor INCLINADO HACIA DELANTE y en espiración. AUSTIN FLINT: soplo diastólico que parece una estenosis MITRAL (el chorro aórtico frena la apertura de la mitral).",
   ["Cuanto más precoz el soplo, más AGUDA.", "Puede haber además un soplo SISTÓLICO por hiperflujo."],
   img=["CD_T8_fig13_auscultacion_IAo.png"])
c2(D2, T2, "INSUFICIENCIA AÓRTICA: síntoma más frecuente, cuándo da angina y cómo se tolera la aguda vs la crónica.",
   "Síntoma más frecuente: DISNEA. Angina NOCTURNA, en reposo (por la noche baja la FC, la diástole se alarga y regurgita más). AGUDA: MAL tolerada (edema de pulmón). CRÓNICA: bien tolerada años (el VI se dilata).",
   ["El síncope NO es habitual (a diferencia de la EAo)."], img=["CD_T8_fig12_fisiopato_IAo.png"])
c2(D2, T2, "INSUFICIENCIA AÓRTICA CRÓNICA severa: indicaciones de cirugía y técnica.",
   "1) SÍNTOMAS 2) FEVI < 50 % 3) Diámetro TELESISTÓLICO del VI > 50 mm (> 25 mm/m²) 4) Cualquier grado si hay que operar un ANEURISMA de la raíz aórtica.",
   ["Técnica: REPARACIÓN si se puede (pocas veces); si no, PRÓTESIS. TAVI si el riesgo es alto.", "Médico: vasodilatadores (IECA, dihidropiridinas) solo para síntomas."])
c2(D2, T2, "INSUFICIENCIA AÓRTICA AGUDA: cuándo cirugía inmediata y cuándo se puede esperar.",
   "Con INSUFICIENCIA CARDIACA → CIRUGÍA INMEDIATA. Si es por ENDOCARDITIS y está estable → antibiótico 7-10 días y operar con la infección controlada.", [])
c2(D2, T2, "Valvulopatías izquierdas: técnica de ELECCIÓN de cada una (4).",
   "ESTENOSIS MITRAL: VALVULOPLASTIA percutánea. INSUFICIENCIA MITRAL: REPARACIÓN quirúrgica. ESTENOSIS AÓRTICA: PRÓTESIS. INSUFICIENCIA AÓRTICA: reparación (pocas veces) → casi siempre PRÓTESIS.",
   [], img=["CD_T8_tabla2_resumen_valvulopatias.png"],
   mnemo="«Las mitrales se arreglan, las aórticas se cambian».")
c2(D2, T2, "Antes de una cirugía valvular, ¿cómo se descarta enfermedad coronaria?",
   "Probabilidad pretest ≤ 50 %: TAC de coronarias. > 50 %: CORONARIOGRAFÍA. Si hay lesiones, se hace BYPASS en la misma operación.", [])

# ---------- Valvulopatías derechas
c2(D2, T2, "INSUFICIENCIA TRICUSPÍDEA: causa más frecuente, causa orgánica más frecuente y en qué síndrome es la valvulopatía típica.",
   "Más frecuente: FUNCIONAL (dilatación del VD y del anillo). Orgánica: ENDOCARDITIS. Es la valvulopatía más frecuente del SÍNDROME CARCINOIDE.",
   ["El carcinoide intestinal necesita METÁSTASIS HEPÁTICAS para dañar la tricúspide; el pulmón protege las izquierdas (salvo carcinoide bronquial)."])
c2(D2, T2, "INSUFICIENCIA TRICUSPÍDEA: exploración (pulso yugular, soplo, signo de Rivero-Carvallo y pulso hepático).",
   "Onda V GIGANTE (desaparece la x), soplo HOLOSISTÓLICO en foco tricuspídeo / xifoides que AUMENTA CON LA INSPIRACIÓN = RIVERO-CARVALLO (MIR 20, 156). Si es severa: PULSO HEPÁTICO.",
   [], img=["CD_T8_recuerda_valv_derechas.png"],
   recuerda="Las ondas del pulso yugular son de las válvulas DERECHAS; en las izquierdas se ven en la presión capilar pulmonar (Swan-Ganz).")
c2(D2, T2, "Estenosis tricuspídea, estenosis pulmonar e insuficiencia pulmonar: causa principal y dato típico de cada una.",
   "ESTENOSIS TRICUSPÍDEA: REUMÁTICA, con estenosis mitral (sospéchala si una EM mejora de la disnea); onda A grande. ESTENOSIS PULMONAR: CONGÉNITA; tratamiento VALVULOPLASTIA con balón. INSUFICIENCIA PULMONAR: dilatación del anillo por HTP; soplo de GRAHAM-STEELL.",
   [])

# ---------- Prótesis
c2(D2, T2, "Prótesis MECÁNICA vs BIOLÓGICA: ventajas, inconvenientes y en quién se pone cada una.",
   "MECÁNICA: dura MUCHO pero exige ANTICOAGULACIÓN de por vida → < 60-65 años, o si ya necesita anticoagular (FA), o alto riesgo de reoperar. BIOLÓGICA: dura 10-20 años, sin anticoagulación permanente → > 65-70 años (MIR 19, 72), contraindicación para anticoagular, MUJER QUE QUIERE TENER HIJOS, retrombosis sobre una mecánica.",
   [], img=["CD_T8_fig15_protesis.png"],
   trampa="La mecánica NO se pone «en > 70 años en ritmo sinusal»: al anciano se le pone biológica (respuesta falsa del MIR 19, 72).")
c2(D2, T2, "Prótesis MECÁNICA: INR objetivo en posición MITRAL/tricúspide y AÓRTICA. ¿Se pueden usar los ACOD?",
   "Solo AVK (NO ACOD). MITRAL o TRICÚSPIDE: INR 3 (2,5-3,5). AÓRTICA BIDISCO: INR 2,5 (2-3). Con factores protrombóticos se sube 0,5.",
   ["Factores protrombóticos: hipercoagulabilidad, FEVI < 35 %, trombosis < 12 meses, FA con estenosis mitral.", "Trombosis a pesar de INR correcto → añadir antiagregante."],
   mnemo="«La mitral es más trombogénica → necesita más INR (3); la aórtica se conforma con 2,5».")
c2(D2, T2, "Prótesis BIOLÓGICA, TAVI y reparación: qué tratamiento antitrombótico llevan.",
   "BIOLÓGICA MITRAL/tricúspide: AVK 3 meses → AAS de por vida. BIOLÓGICA AÓRTICA: AVK o AAS 3 meses → AAS de por vida. TAVI: AAS solo, de por vida. REPARACIÓN: 3 meses (AVK mitral / AAS aórtica) y luego NADA.",
   ["Si ya toma ACOD por FA, puede seguir con ellos."])
c2(D2, T2, "Complicaciones de las prótesis: trombosis (tratamiento y dónde es más frecuente) y endocarditis precoz vs tardía.",
   "TROMBOSIS: URGENCIA QUIRÚRGICA (fibrinolisis si no se puede operar); más en MECÁNICAS, posición DERECHA y, de las izquierdas, MITRAL. ENDOCARDITIS PRECOZ (< 1 año): estafilococos, hongos, gramnegativos; suele necesitar RECAMBIO. TARDÍA: los gérmenes de la válvula nativa; el antibiótico puede bastar.",
   ["Otras: anemia hemolítica, leaks perivalvulares, hemorragias por anticoagulación. Los clics de la mecánica son NORMALES."],
   recuerda="Profilaxis de endocarditis: SOLO si hay PRÓTESIS o material protésico y procedimiento DENTAL de riesgo.")
c2(D2, T2, "ENDOCARDITIS MARÁNTICA: qué es, en quién y qué válvulas afecta.",
   "Endocarditis trombótica NO bacteriana: vegetaciones estériles de fibrina en pacientes TERMINALES, sobre todo con CÁNCER (adenocarcinoma de páncreas o pulmón, linfomas). Afecta MITRAL y AÓRTICA y da EMBOLIAS múltiples.", [])

# ---------- Casos
case(D1, T1 + " caso", "Caso (MIR 2026 #83, reescrita) · En un paciente con estenosis de la válvula aórtica, ¿cuál es el tratamiento más adecuado?",
     ["A) Recambio valvular en asintomáticos sin disfunción ventricular", "B) RECAMBIO VALVULAR en SINTOMÁTICOS", "C) Reparación valvular en sintomáticos", "D) Valvuloplastia en EAo grave con bajo riesgo quirúrgico"],
     "B) RECAMBIO VALVULAR en pacientes SINTOMÁTICOS.",
     ["La EAo severa con síntomas se trata con prótesis (biológica o mecánica). C: la aorta estenótica no se repara. D: la valvuloplastia solo es un puente. A: en el asintomático primero ergometría."])
case(D1, T1 + " caso", "Caso (MIR 2024 #12, reescrita) · Varón de 75 años con disnea progresiva hasta pequeños esfuerzos. Soplo sistólico rudo en 2.º espacio intercostal derecho, irradiado a carótidas, con 2.º tono borrado. Eco: función biventricular normal, válvula engrosada con área de 0,95 cm². ¿Diagnóstico y actitud?",
     ["A) ESTENOSIS AÓRTICA GRAVE con indicación de recambio", "B) Estenosis aórtica moderada, seguimiento", "C) Estenosis mitral grave, recambio", "D) Estenosis mitral moderada, seguimiento"],
     "A) EAo GRAVE con indicación de RECAMBIO (TAVI por ≥ 70 años).",
     ["Paso a paso: soplo sistólico AÓRTICO + 2R borrado → EAo. Área 0,95 ≤ 1 cm² → SEVERA. Tiene SÍNTOMAS (disnea) → recambio. 75 años → TAVI."])
case(D1, T1 + " caso", "Caso (MIR 2023 #124, reescrita) · Varón de 75 años con disnea progresiva, 2 síncopes de esfuerzo y dolor torácico de esfuerzo. Pulso parvus et tardus y soplo mesosistólico. Creatinina 2,2. Riesgo quirúrgico intermedio. ¿Tratamiento?",
     ["A) Reemplazo quirúrgico de la válvula mitral", "B) IMPLANTE PERCUTÁNEO de válvula aórtica (TAVI)", "C) Reemplazo quirúrgico de la válvula aórtica", "D) Valvulotomía mitral percutánea"],
     "B) TAVI.",
     ["Tríada angina + síncope + disnea con pulso parvus et tardus = EAo SEVERA sintomática. Con ≥ 70 años, TAVI sea cual sea el riesgo quirúrgico."])
case(D1, T1 + " caso", "Caso (MIR 2021 #129, reescrita) · Varón de 40 años con disnea de esfuerzo de 1 año. Soplo sistólico rudo en foco aórtico irradiado a ápex y carótidas. ECG con HVI; Rx con RAÍZ AÓRTICA DILATADA. ¿Diagnóstico más probable?",
     ["A) VÁLVULA AÓRTICA BICÚSPIDE estenótica", "B) CIV perimembranosa", "C) Insuficiencia aórtica degenerativa", "D) Miocardiopatía restrictiva"],
     "A) Válvula aórtica BICÚSPIDE estenótica.",
     ["Menor de 50 años con EAo → bicúspide. La DILATACIÓN de la raíz aórtica es otra manifestación típica de la bicúspide."], siglas=[("CIV", "comunicación interventricular")])
case(D1, T1 + " caso", "Caso (MIR 2020 #93, reescrita) · Varón de 58 años, hipertenso, con SÍNCOPE mientras corre. Soplo sistólico rudo que DISMINUYE con Valsalva y 2.º tono atenuado. ECG: HVI y T negativas en cara anterior. ¿Qué es correcto?",
     ["A) Sugiere tromboembolismo pulmonar", "B) Miocardiopatía hipertrófica obstructiva grave", "C) Corresponde a ESTENOSIS AÓRTICA GRAVE", "D) Hay que descartar disección de aorta con TC"],
     "C) ESTENOSIS AÓRTICA grave.",
     ["Síncope de esfuerzo + soplo sistólico + 2R atenuado = EAo. La clave: el soplo BAJA con Valsalva (baja la precarga). En la MCH obstructiva el soplo SUBE con Valsalva."])
case(D1, T1 + " caso", "Caso (MIR 2025 #101, reescrita) · ¿Qué complicación es más frecuente con el TAVI que con el recambio quirúrgico de la válvula aórtica?",
     ["A) Atelectasia pulmonar", "B) BLOQUEO AV COMPLETO", "C) Derrame pericárdico", "D) Hemorragia grave"],
     "B) BLOQUEO AV completo.",
     ["El haz de His y la rama izquierda pasan justo bajo la válvula aórtica y se comprimen al expandir la prótesis. D: la hemorragia grave es más frecuente con la CIRUGÍA."])
case(D2, T2 + " caso", "Caso (MIR 2020 #156, reescrita) · Paciente con IC crónica con ondas «v» prominentes en el pulso yugular y soplo HOLOSISTÓLICO junto al apéndice xifoides que AUMENTA con la inspiración profunda. ¿Valvulopatía?",
     ["A) Insuficiencia mitral", "B) Insuficiencia pulmonar", "C) INSUFICIENCIA TRICUSPÍDEA", "D) Estenosis aórtica"],
     "C) INSUFICIENCIA TRICUSPÍDEA.",
     ["Soplo que sube con la inspiración = Rivero-Carvallo (válvulas derechas). Holosistólico + onda v grande = insuficiencia tricuspídea."])
case(D2, T2 + " caso", "Caso (MIR 2019 #72, reescrita) · Varón con EAo grave sintomática que va a operarse. ¿Cuál de estas informaciones es INCORRECTA?",
     ["A) Las prótesis mecánicas precisan anticoagulación permanente", "B) Las prótesis aórticas MECÁNICAS se ponen sobre todo en MAYORES DE 70 AÑOS en ritmo sinusal", "C) Las biológicas duran menos que las mecánicas", "D) Las biológicas son menos trombogénicas que las mecánicas"],
     "B) es la INCORRECTA.",
     ["Al mayor de 65-70 años se le pone BIOLÓGICA (dura menos, pero no necesita anticoagulación de por vida). La mecánica es para jóvenes."])
case(D2, T2 + " caso", "Caso (MIR 2025 #103, reescrita) · Varón de 68 años, hipertenso y fumador, con dolor torácico y disnea de 3 h. PA 118/45, SatO2 96 %, D-dímero 16.000. Eco: VI hipertrófico, INSUFICIENCIA AÓRTICA moderada NO conocida y DERRAME PERICÁRDICO moderado-grave. ¿Qué hay que descartar?",
     ["A) DISECCIÓN DE AORTA PROXIMAL", "B) IAM con rotura de músculo papilar", "C) TEP masivo", "D) Pericarditis efusivo-constrictiva"],
     "A) DISECCIÓN de aorta proximal.",
     ["Dolor + D-dímero alto con saturación normal (va contra TEP) + IAo nueva (raíz dilatada) + derrame pericárdico (sangre de la aorta) = disección tipo A."],
     siglas=[("TEP", "tromboembolismo pulmonar"), ("IAM", "infarto agudo de miocardio")])

save('cards_t8b.json')
print(len(cards))
