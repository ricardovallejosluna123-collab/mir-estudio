# -*- coding: utf-8 -*-
# CD T3 B1 (4 dic): bloqueantes del eje RAA y diuréticos. Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.CD)
lib2.AUTO.update({"ECA": "enzima conversora de angiotensina", "IECA": "inhibidores de la ECA (-pril)", "ARA-II": "antagonistas del receptor de angiotensina II (-sartán)",
                  "INRA": "inhibidor de la neprilisina y del receptor de angiotensina (sacubitril-valsartán)", "BNP": "péptido natriurético cerebral",
                  "iSGLT2": "inhibidores del cotransportador sodio-glucosa tipo 2 (-gliflozina)", "FG": "filtrado glomerular", "SRAA": "sistema renina-angiotensina-aldosterona",
                  "IC": "insuficiencia cardiaca", "HTA": "hipertensión arterial", "IAM": "infarto agudo de miocardio", "EPOC": "enfermedad pulmonar obstructiva crónica"})
D = "MIR::Cardiologia::(Top 10) T3 Farmacos en Cardiologia::B1 Eje RAA y diureticos"
T = "CD_T3 B1"
c2(D, T, "Reconocer el GRUPO de un fármaco cardiovascular por su TERMINACIÓN (truco para el examen).",
   "-PRIL = IECA (enalapril, ramipril). -SARTÁN = ARA-II (losartán, valsartán). -TIAZIDA (y clortalidona, indapamida) = TIAZIDAS. -GLIFLOZINA = iSGLT2 (empagliflozina). -LOL = BETABLOQUEANTES (bisoprolol). -RENONA / -LACTONA = ANTIALDOSTERONA (eplerenona, espironolactona).",
   ["De asa: FUROSEMIDA, torasemida, bumetanida (memorizarlos: no tienen terminación común)."],
   pista="Si en un caso no reconoces un nombre, mira la terminación: casi siempre te dice el grupo.")
c2(D, T, "Eje renina-angiotensina-aldosterona: pasos y qué hace la angiotensina II. ¿Dónde actúa cada fármaco?",
   "Renina: angiotensinógeno → ANGIOTENSINA I → (ECA) → ANGIOTENSINA II → receptor AT1: VASOCONSTRICCIÓN + ALDOSTERONA (retiene Na, pierde K) + REMODELADO del miocardio. ALISKIREN bloquea la renina; IECA la ECA; ARA-II el receptor; ESPIRONOLACTONA/EPLERENONA la aldosterona.",
   ["Hiperactivado en IC, HTA y post-IAM → bloquearlo ALARGA LA VIDA."],
   img=["CD_T3_esquema_eje_RAA.png"])
c2(D, T, "IECA: mecanismo y por qué producen TOS, ANGIOEDEMA e HIPERPOTASEMIA.",
   "Bloquean la ECA → sin angiotensina II → VASODILATAN y BAJAN la ALDOSTERONA. TOS (MIR 14, 42) y ANGIOEDEMA (MIR 21, 38): la ECA también DESTRUYE la BRADICININA → se acumula → irrita el bronquio e hincha los tejidos. HIPERPOTASEMIA: sin aldosterona el riñón no elimina K.",
   [], pista="IECA + tos o angioedema → CAMBIAR A ARA-II (no tocan la bradicinina).")
c2(D, T, "IECA: 4 indicaciones principales y 4 contraindicaciones.",
   "INDICACIONES: 1) FEVI DEPRIMIDA (con o sin IC): reducen MORTALIDAD 2) post-IAM (frenan el remodelado) 3) HTA del DIABÉTICO y vasculorrenal (MIR 20, 152) 4) NEFROPATÍA DIABÉTICA (bajan la hiperfiltración). CONTRAINDICACIONES: 1) EMBARAZO 2) HIPERPOTASEMIA 3) INSUFICIENCIA RENAL AGUDA 4) ESTENOSIS BILATERAL de arterias renales o unilateral en RIÑÓN ÚNICO.",
   ["💡 Estenosis bilateral: el riñón mantiene el filtrado contrayendo la arteriola EFERENTE con angiotensina II; el IECA la relaja → el filtrado se desploma."],
   trampa="Embarazo es contraindicación ABSOLUTA (dañan el riñón del feto).")
c2(D, T, "INRA (sacubitril-valsartán): componentes, mecanismo, indicación de elección y contraindicaciones.",
   "SACUBITRIL (bloquea la NEPRILISINA, que destruye el BNP) + VALSARTÁN (ARA-II). El BNP es DIURÉTICO y VASODILATADOR → dura más y alivia el corazón. De ELECCIÓN en IC con FEVI ≤ 40 % (sobre IECA y ARA-II). Contraindicaciones: las del ARA-II + aclaramiento < 30 ml/min.",
   ["Al empezar, el BNP en sangre SUBE; a los meses vuelve a su nivel basal porque el corazón sufre menos."])
c2(D, T, "ALISKIREN: mecanismo, uso y combinación prohibida.",
   "Bloquea la RENINA directamente. Mismos efectos que IECA/ARA-II; solo como ANTIHIPERTENSIVO. NO combinar con IECA ni ARA-II (mismo eje → HIPERPOTASEMIA).",
   ["No sube la actividad de renina plasmática (a diferencia de IECA/ARA-II)."])
c2(D, T, "Diuréticos: dónde actúa cada grupo en la nefrona y cuál funciona con filtrado bajo.",
   "PROXIMAL: iSGLT2 (y acetazolamida). ASA DE HENLE ascendente: DE ASA (furosemida), los MÁS POTENTES y funcionan con FG BAJO. DISTAL: TIAZIDAS (no sirven con FG < 40). COLECTOR: AHORRADORES DE K (espironolactona/eplerenona bloquean la aldosterona; amilorida/triamtereno el canal de Na).",
   [], img=["CD_T3_esquema_diureticos_nefrona.png"],
   mnemo="Tus mnemotecnias: Asa = rama Ascendente; TiaziDas = Túbulo Distal; Colector = ahorrar potasio (guardar en el «colector»).")
c2(D, T, "Diuréticos: indicaciones de cada grupo.",
   "IC con congestión: DE ASA. IC con FEVI reducida: ESPIRONOLACTONA/EPLERENONA AUMENTAN LA SUPERVIVENCIA; iSGLT2 mejoran el pronóstico (FEVI reducida Y preservada). HTA: TIAZIDAS. LITIASIS CÁLCICA recidivante / hipercalciuria: TIAZIDAS. Síndrome de LIDDLE: AMILORIDA/triamtereno. Edemas con hiperaldosteronismo secundario (cirrosis): AHORRADORES de K.", [])
c2(D, T, "Diuréticos: qué SUBEN y qué BAJAN (regla del manual) y excepciones.",
   "SUBEN «GLU»: GLUCEMIA (salvo iSGLT2), LÍPIDOS, URICEMIA (gota, MIR 13, 221). BAJAN: volumen, SODIO (sobre todo TIAZIDAS), POTASIO (sobre todo DE ASA; los ahorradores lo SUBEN), CALCIO (salvo TIAZIDAS, que lo SUBEN). ALCALOSIS metabólica (salvo ACETAZOLAMIDA: acidosis).",
   ["FUROSEMIDA → OTOTOXICIDAD (el «OSA» de la regla de ototóxicos de Otorrino).", "ESPIRONOLACTONA → GINECOMASTIA (cambiar a EPLERENONA)."],
   img=["CD_T3_regla_diureticos_GLU.png"])
c2(D, T, "Diuréticos: contraindicaciones y precauciones (ahorradores de K, EPOC).",
   "AHORRADORES DE K: contraindicados en INSUFICIENCIA RENAL; precaución con IECA/ARA-II, betabloqueantes y diabéticos → HIPERPOTASEMIA (MIR 20, 179). EPOC: cuidado con los DE ASA (alcalosis → el cuerpo retiene CO2). Contraindicados en depleción de volumen.", [])
case(D, T + " caso", "Caso (MIR 2021 #38, reescrita) · 72 años con ANGIOEDEMA lingual importante, sin urticaria ni alergias. Toma metformina, simvastatina, ENALAPRIL, tiroxina y levodopa. ¿Causante más probable?",
     ["A) ENALAPRIL", "B) Simvastatina", "C) Metformina o levodopa por igual", "D) Levodopa"],
     "A) ENALAPRIL (IECA).",
     ["Angioedema SIN urticaria + IECA = bradicinina acumulada. Se cambia a ARA-II."])
case(D, T + " caso", "Caso (MIR 2020 #152, reescrita) · ¿Qué grupo ha demostrado disminuir la morbimortalidad cardiovascular y total en hipertensos > 55 años con antecedentes cardiovasculares o DIABETES?",
     ["A) Calcioantagonistas", "B) Diuréticos", "C) IECA", "D) Betabloqueantes"],
     "C) IECA.",
     ["Paso a paso: HTA + DIABETES o enfermedad cardiovascular → IECA de elección (protegen corazón y riñón, frenan el remodelado).",
      "A y B: bajan la PA pero no tienen ese beneficio específico. D: en HTA son de 2.ª línea (solo si hay otra indicación: IC, cardiopatía isquémica…)."])
case(D, T + " caso", "Caso (MIR 2020 #179, reescrita) · Combinar un IECA con un ANTAGONISTA DE LA ALDOSTERONA en IC: ¿qué hay que vigilar especialmente?",
     ["A) Dislipemias", "B) Subida paradójica de la PA", "C) HIPERPOTASEMIA", "D) Niveles de bradicininas"],
     "C) HIPERPOTASEMIA.",
     ["Paso a paso: los dos SUBEN el potasio por el mismo camino. El IECA baja la aldosterona y el antialdosterónico bloquea lo que queda → el riñón no elimina K → se suman.",
      "D: la bradicinina explica la tos y el angioedema del IECA, pero no es lo que se vigila con esta combinación. B: los dos BAJAN la PA."],
     siglas=[("PA", "presión arterial")])
case(D, T + " caso", "Caso (propia) · Varón de 60 años con IC y FEVI del 30 % tratado con ESPIRONOLACTONA que consulta por GINECOMASTIA dolorosa. ¿Qué haces?",
     ["A) Suspender todos los diuréticos", "B) Cambiar a EPLERENONA", "C) Cambiar a hidroclorotiazida", "D) Mantenerla y pedir mamografía"],
     "B) Cambiar la espironolactona por EPLERENONA.",
     ["Paso a paso: la espironolactona da ginecomastia (también bloquea receptores de hormonas sexuales). La EPLERENONA es antialdosterónica SELECTIVA: misma eficacia, SIN ginecomastia, y la ginecomastia revierte.",
      "C: la tiazida NO aumenta la supervivencia en la IC con FEVI reducida; se perdería el beneficio. A: tampoco: perdería el antialdosterónico."])
case(D, T + " caso", "Caso (propia) · Hipertenso de 50 años con varios episodios de GOTA. ¿Qué antihipertensivo evitarías?",
     ["A) Enalapril", "B) Amlodipino", "C) HIDROCLOROTIAZIDA", "D) Losartán"],
     "C) HIDROCLOROTIAZIDA.",
     ["Los diuréticos (sobre todo las tiazidas) SUBEN el ácido úrico («GLU»). Losartán, de hecho, baja un poco el ácido úrico."])
case(D, T + " caso", "Caso (propia) · Paciente con cálculos renales de CALCIO recidivantes e hipercalciuria. ¿Qué diurético ayuda a prevenirlos?",
     ["A) Furosemida", "B) HIDROCLOROTIAZIDA", "C) Acetazolamida", "D) Manitol"],
     "B) HIDROCLOROTIAZIDA (tiazida).",
     ["Las TIAZIDAS aumentan la reabsorción de CALCIO en el túbulo distal → sale menos calcio por la orina → menos cálculos.",
      "A: la furosemida hace lo CONTRARIO (pierde calcio por la orina). Truco: «-TIAZIDA» en el nombre = tiazida."])
save('cards_cd3b1.json')
print(len(cards))
