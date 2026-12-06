# -*- coding: utf-8 -*-
# CD T3 B4 (5 dic): digitálicos y otros fármacos (+ actualización 2026). Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.CD)
lib2.AUTO.update({"BB": "betabloqueante(s)", "FC": "frecuencia cardiaca", "PA": "presión arterial", "AV": "auriculoventricular",
                  "NAV": "nodo auriculoventricular", "FA": "fibrilación auricular", "WPW": "síndrome de Wolff-Parkinson-White",
                  "SNC": "sistema nervioso central", "TMF": "tratamiento médico fundacional de la IC", "Fab": "fragmentos de anticuerpo antidigoxina",
                  "If": "corriente «funny» de sodio del nodo sinusal", "INRA": "sacubitrilo-valsartán", "ARM": "antagonista del receptor mineralcorticoide",
                  "iSGLT2": "inhibidores del cotransportador sodio-glucosa tipo 2", "i.v.": "intravenosa", "HBP": "hiperplasia benigna de próstata"})
D = "MIR::Cardiologia::(Top 10) T3 Farmacos en Cardiologia::B4 Digitalicos y otros farmacos"
T = "CD_T3 B4"
VN = "Valores normales: digoxinemia terapéutica 0,5-2 ng/ml (tóxica > 2) · K 3,5-5 mEq/l · Mg 1,7-2,4 mg/dl · Ca 8,5-10,5 mg/dl · FC 60-100 lpm · creatinina 0,6-1,2 mg/dl."

c2(D, T, "DIGOXINA: mecanismo de acción, por qué aumenta la contractilidad y qué hace sobre el NAV.",
   "Bloquea la bomba Na⁺/K⁺ ATPasa → ↑ Na intracelular → se intercambia por Ca → ↑ CALCIO → INOTROPO POSITIVO. Además es CRONOTROPO NEGATIVO y FRENA EL NAV por efecto PARASIMPÁTICO (vagal).",
   ["En el corazón INSUFICIENTE sube el gasto; en el SANO no, pero sí las resistencias y el CONSUMO DE O2 (MIR).",
    "Oral, eliminación RENAL, vida media 36 h, rango terapéutico ESTRECHO (0,5-2 ng/ml).",
    "Tu respuesta: te faltó la parte del NAV (efecto vagal → frena el nodo): es justo por lo que se usa en la FA."])
c2(D, T, "DIGOXINA: indicaciones (incluida la actualización 2026) y contraindicaciones.",
   "IDEAL en IC SISTÓLICA + FA con respuesta RÁPIDA. NO en IC diastólica. En IC sistólica en ritmo sinusal no alarga la vida (mejora síntomas). ACTUALIZACIÓN 2026: digoxina o DIGITOXINA si FEVI ≤ 40 % y SÍNTOMAS a pesar del TMF (también en sinusal). CONTRAINDICADA: WPW, MCH, disfunción sinusal y bloqueos AV.",
   ["Digoxina → eliminación RENAL; digitoxina → HEPÁTICA.",
    "Clase: se puede asociar a BB o verapamilo/diltiazem para frenar la FA."],
   trampa="MCH con FA: BB, verapamilo y amiodarona sí; DIGOXINA no (inotropo + empeora la obstrucción).")
c2(D, T, "Intoxicación digitálica: factores PRECIPITANTES (regla) y cuál es el más importante.",
   "«Más CAminar y menos MOToRes y Kars»: más CAlcio, CArdioversión eléctrica; menos Magnesio, menos Oxígeno (hipoxemia), menos Tiroides (hipotiroidismo), menos Riñón (insuficiencia renal, MIR 12, 129), menos K. El MÁS IMPORTANTE: HIPOPOTASEMIA. También isquemia miocárdica.",
   ["💡 K y digoxina compiten por la misma bomba: con K bajo, la digoxina se une más.",
    "Tu respuesta: faltó la parte de «más»: HIPERCALCEMIA y CARDIOVERSIÓN eléctrica."],
   img=["CD_T3_regla_intox_digitalica_MasCAminar.png"], mnemo="Más CAminar y menos MOToRes y Kars.")
c2(D, T, "Intoxicación digitálica: FÁRMACOS que la favorecen (regla).",
   "«Si tuvieras DIGITAL PLUS, ¿QUé PROgrAMIta VERíamos?»: QUinidina, Espironolactona, PROpafenona, AMIodarona, VERapamilo (MIR), ERItromicina.",
   [], img=["CD_T3_regla_farmacos_intox_DIGITALPLUS.png"], mnemo="¿QUé PROgrAMIta VERíamos? (+ Espironolactona y ERItromicina).")
c2(D, T, "Intoxicación digitálica: clínica (lo más precoz) y signos del ECG. ¿La «cazoleta digitálica» indica intoxicación?",
   "Lo MÁS PRECOZ: ANOREXIA, NÁUSEAS y VÓMITOS. Crónica: caquexia, ginecomastia, VISIÓN AMARILLA, confusión. ECG de intoxicación: PR largo, QT CORTO, T aplanada/invertida, U más amplia. CAZOLETA (ST descendido en cuenco): aparece en cualquiera que tome digoxina → NO indica intoxicación por sí sola.",
   [], img=["CD_T3_esquema_cazoleta_digitalica.png"])
c2(D, T, "Intoxicación digitálica: arritmia MÁS FRECUENTE, MÁS CARACTERÍSTICA y otras.",
   "MÁS FRECUENTE: EXTRASÍSTOLES VENTRICULARES (y bigeminismo). MÁS CARACTERÍSTICA: TAQUICARDIA AURICULAR con BLOQUEO AV VARIABLE. Otras: ritmo acelerado de la unión (MIR), TV, FV, parada sinusal, bloqueos AV. MENOS frecuente: bloqueo de rama.",
   ["💡 FA + QRS REGULARES y LENTOS = bloqueo AV completo con ritmo de escape → en un paciente con digoxina, piensa en intoxicación."],
   img=["CD_T3_recuerda_intox_digitalica.png", "CD_T3_fig1_ECG_FA_BAV_digital_sinpie.png"])
c2(D, T, "Intoxicación digitálica: TRATAMIENTO. ¿Sirve la diálisis?",
   "1) SUSPENDER la digoxina. 2) Corregir la HIPOPOTASEMIA. 3) Bradiarritmias/bloqueos → ATROPINA. 4) Arritmias ventriculares → LIDOCAÍNA o fenitoína. 5) Intoxicación MASIVA → FRAGMENTOS Fab ANTIDIGOXINA. La DIÁLISIS NO elimina la digoxina.",
   ["Tu respuesta: muy bien, solo faltaron los FRAGMENTOS Fab (el «antídoto» para la intoxicación masiva)."],
   pista="Intoxicación digitálica grave → anticuerpos Fab; diálisis NO.")
c2(D, T, "Receptores adrenérgicos: ¿qué hace cada uno (alfa-1, alfa-2, beta-1, beta-2)?",
   "ALFA-1 (vasos): VASOCONSTRICCIÓN. ALFA-2: en el SNC FRENA la liberación de noradrenalina (simpaticolítico). BETA-1 (corazón): inotropo y cronotropo POSITIVO. BETA-2: VASODILATACIÓN y BRONCODILATACIÓN.", [])
c2(D, T, "DOPAMINA según la dosis y vasopresor de ELECCIÓN en el SHOCK CARDIOGÉNICO.",
   "DOPAMINA: dosis BAJA → receptores dopaminérgicos → VASODILATACIÓN RENAL; MEDIA → BETA-1 → inotropo + (↑ gasto); ALTA → ALFA-1 → VASOCONSTRICCIÓN. SHOCK CARDIOGÉNICO (subir la PA): NORADRENALINA (menos arritmias).",
   ["Tu respuesta: la dopamina perfecta, pero te faltó el vasopresor de elección (NORADRENALINA)."],
   mnemo="Dopamina: al subir la dosis sube de «piso»: riñón → corazón → vasos.")
c2(D, T, "ADRENALINA, NORADRENALINA y DOBUTAMINA: receptores e indicación de cada una.",
   "ADRENALINA: beta en corazón + alfa/beta en la periferia → SHOCK ANAFILÁCTICO y PARADA CARDIACA. NORADRENALINA: alfa en vasos + beta en corazón → ELECCIÓN para subir la PA en el SHOCK CARDIOGÉNICO. DOBUTAMINA: agonista beta → sobre todo INOTROPO +; por beta-2 baja algo las resistencias y la poscarga.",
   [], trampa="Shock cardiogénico con PA muy baja: la dobutamina SOLA puede bajarla más; la dopamina a dosis baja no la sube → noradrenalina.")
c2(D, T, "ALFABLOQUEANTES y VASODILATADORES DIRECTOS (minoxidil, hidralazina, diazóxido): indicación y efecto típico.",
   "ALFA-1 y 2 (fentolamina, fenoxibenzamina): crisis del FEOCROMOCITOMA. ALFA-1 (prazosín, doxazosín): HTA con HBP o hiperlipemia; efecto: HIPOTENSIÓN POSTURAL. MINOXIDIL: HTA grave; HIRSUTISMO y retención de líquidos. HIDRALAZINA: HTA del EMBARAZO y emergencias; LUPUS INDUCIDO; contraindicada en DISECCIÓN de aorta. DIAZÓXIDO: crisis hipertensivas; HIPERGLUCEMIA; contraindicado en disección.",
   ["Actualización 2026: HIDRALAZINA + NITRATOS en IC con FEVI ≤ 40 % (clase: sobre todo pacientes de raza negra)."])
c2(D, T, "CLONIDINA y ALFAMETILDOPA: mecanismo, indicación y efecto adverso típico.",
   "CLONIDINA: agonista ALFA-2 CENTRAL (MIR 16, 35); problema: HTA de REBOTE si se suspende BRUSCAMENTE. ALFAMETILDOPA: HTA en la EMBARAZADA (MIR 11, 52); efectos: HEPATITIS TÓXICA y trastornos autoinmunes (ANEMIA HEMOLÍTICA autoinmune).", [],
   pista="Hipertenso que deja la clonidina de golpe + PA muy alta, taquicardia y sudoración → rebote.")
c2(D, T, "IVABRADINA: mecanismo, dónde actúa, indicaciones y efecto adverso típico.",
   "Bloquea la corriente If (canales de SODIO de la FASE IV) del NODO SINUSAL (MIR 23, 55) → solo baja la FC (no toca NAV ni contractilidad). Indicaciones: ANGINA estable (2.ª línea) e IC con FEVI ≤ 35 % en RITMO SINUSAL y FC ≥ 70 lpm a pesar del tratamiento. Efecto: ALTERACIONES VISUALES (fosfenos).",
   ["Su efecto depende de la FC → casi no da bradicardias extremas.",
    "💡 Necesita RITMO SINUSAL: en la FA no hay nodo sinusal que frenar.",
    "Manual: ↓ mortalidad CV e ingresos; el profesor matiza que sobre todo ↓ ingresos (para el examen, el manual)."],
   img=["CD_T3_regla_IVaBradiNa.png"], mnemo="IVaBradiNa: Bloquea los canales de Na de la fase IV.")
c2(D, T, "Actualización 2026 · IC con FEVI reducida: TMF y fármacos para los que siguen con síntomas.",
   "TMF: INRA (o IECA/ARA II) + BB + ARM + iSGLT2, a dosis máxima tolerada. Si persisten síntomas: IVABRADINA (sinusal, FC ≥ 70, FEVI ≤ 35 %), VERICIGUAT (FEVI ≤ 45 %), DIGOXINA/DIGITOXINA (FEVI ≤ 40 %), HIDRALAZINA + NITRATOS (FEVI ≤ 40 %), resincronizador y desfibrilador.",
   ["FEVI REDUCIDA = < 50 % desde 2026 (desaparece la levemente reducida)."])

# ---------- Casos ----------
case(D, T + " caso", "Caso (MIR 2017 #205, reescrita) · TU FALLO · Mujer de 90 años con doble lesión aórtica, FA, IC e HTA, en tratamiento con furosemida 80 mg/día, suplementos de potasio, digoxina, bisoprolol, acenocumarol y losartán. Desde hace días: malestar, náuseas, anorexia, molestias abdominales y algo más de disnea; «pulso lento». PA 143/58 mmHg, FC 48 lpm con bigeminismo, SatO2 95 %, edemas maleolares leves, pulmones limpios. ¿Qué es lo más probable?",
     ["A) Empeoramiento de su IC; remitir a urgencias para tratamiento intensivo", "B) Podría tratarse de una intoxicación digitálica",
      "C) Dispepsia funcional por polimedicación; pautar un inhibidor de la bomba de protones", "D) Cuadro de ansiedad en paciente pluripatológica; iniciar un ansiolítico"],
     "B) INTOXICACIÓN DIGITÁLICA.",
     ["Paso a paso: 1) Toma DIGOXINA + FUROSEMIDA a dosis alta (baja el K) y es muy anciana (riñón peor). 2) Síntomas DIGESTIVOS (náuseas, anorexia) = lo más precoz de la intoxicación. 3) FC 48 con BIGEMINISMO = arritmias típicas (extrasístoles ventriculares). → Intoxicación.",
      "Tu respuesta fue A: la disnea es mínima, SatO2 95 % y pulmones LIMPIOS → no es una IC descompensada; lo que manda son los síntomas digestivos + bradicardia + bigeminismo en alguien con digoxina.",
      "C y D: no explican la bradicardia ni el bigeminismo.", VN],
     pista="Anciano + digoxina + diurético + náuseas/anorexia + bradicardia o bigeminismo → intoxicación digitálica.")
case(D, T + " caso", "Caso (propia) · Mujer de 79 años con FA permanente con digoxina y furosemida, insuficiencia renal (creatinina 2,1 mg/dl). Hace 3 semanas se añadió amiodarona. Mareo y vómitos. FC 40 lpm, pulso REGULAR. K 3,0 mEq/l. ECG en la imagen. ¿Interpretación y actitud?",
     ["A) FA con buen control de frecuencia; mantener el tratamiento", "B) Bloqueo AV completo por intoxicación digitálica; suspender la digoxina y corregir el potasio",
      "C) Bradicardia por la amiodarona; suspenderla e implantar un marcapasos definitivo de inmediato", "D) Hipopotasemia aislada; reponer potasio y subir la digoxina"],
     "B) BLOQUEO AV COMPLETO por INTOXICACIÓN DIGITÁLICA.",
     ["Cómo leer el ECG: no hay ondas P (FA: línea de base irregular) pero los QRS son REGULARES y LENTOS → el nodo no conduce y manda un ritmo de escape = bloqueo AV completo.",
      "Por qué intoxicación: digoxina + insuficiencia renal + HIPOPOTASEMIA + AMIODARONA (la favorece) + vómitos.",
      "C: el marcapasos definitivo no es lo primero si la causa es reversible. D: subir la digoxina empeoraría.", VN],
     fimg=["CD_T3_fig1_ECG_FA_BAV_digital_sinpie.png"], pista="FA con QRS regulares y lentos + digoxina → intoxicación con bloqueo AV completo.")
case(D, T + " caso", "Caso (MIR 2023 #55, reescrita) · TU FALLO · ¿Por qué mecanismo la ivabradina, actuando sobre las células del nodo sinusal, reduce la frecuencia cardiaca?",
     ["A) Potencia la repolarización activando corrientes de salida de potasio", "B) Modula los receptores beta-1 adrenérgicos",
      "C) Bloquea la corriente de marcapasos If", "D) Activa los receptores muscarínicos M2"],
     "C) Bloquea la corriente If.",
     ["Las células marcapasos se despolarizan solas en la FASE IV gracias a la corriente If (de SODIO). La ivabradina la BLOQUEA → la fase IV es más lenta → baja la FC.",
      "Tu duda (A o D): A describe un efecto sobre el POTASIO (eso son los de clase III); D es el mecanismo del VAGO/acetilcolina (como la digoxina por efecto vagal). B son los BB."],
     img=["CD_T3_regla_IVaBradiNa.png"], pista="IVaBradiNa = Bloquea el Na (If) de la fase IV.")
case(D, T + " caso", "Caso (propia) · TU DUDA (C o B) · Varón de 66 años con IAM anterior extenso en las últimas horas: frío, sudoroso, confuso y oligúrico, PA 75/40 mmHg y crepitantes bibasales (SHOCK CARDIOGÉNICO). Para subir la PA, ¿qué fármaco vasoactivo es el de elección?",
     ["A) Dopamina a dosis bajas", "B) Dobutamina en monoterapia", "C) Noradrenalina", "D) Adrenalina"],
     "C) NORADRENALINA.",
     ["Paso a paso: 1) Frío + oliguria + confusión + PA 75/40 tras un IAM = SHOCK CARDIOGÉNICO. 2) Lo urgente es SUBIR LA PA. 3) Elección: NORADRENALINA (alfa → vasoconstricción + beta → algo de inotropismo, con menos arritmias).",
      "Tu duda B (dobutamina): mejora la contracción, pero por beta-2 VASODILATA → SOLA puede bajar aún más la PA. Se añade cuando ya hay PA aceptable.",
      "A: a dosis baja solo vasodilata el riñón (no sube la PA). D: adrenalina = anafilaxia y parada."],
     pista="Shock cardiogénico → noradrenalina; la dobutamina se suma después, nunca sola con PA muy baja.")
case(D, T + " caso", "Caso (propia) · Varón de 46 años con MCH obstructiva y FA a 130 lpm, PA 120/75 mmHg. ¿Qué fármaco está CONTRAINDICADO?",
     ["A) Bisoprolol", "B) Verapamilo", "C) Amiodarona", "D) Digoxina"],
     "D) DIGOXINA.",
     ["Su efecto inotropo positivo aumenta la obstrucción del tracto de salida en la MCH. BB y verapamilo son el tratamiento de la MCH; la amiodarona es el antiarrítmico de elección en la MCH."])
case(D, T + " caso", "Caso (propia) · Varón de 58 años hipertenso con clonidina que la deja bruscamente al irse de viaje. A las 36 h: cefalea intensa, palpitaciones, sudoración y ansiedad; PA 220/125 mmHg, FC 112 lpm. Sin crisis previas ni tóxicos. ¿Causa más probable?",
     ["A) Feocromocitoma", "B) Hipertiroidismo", "C) Crisis de ansiedad con HTA reactiva", "D) HTA de rebote por suspensión brusca de la clonidina"],
     "D) HTA de REBOTE por suspender la CLONIDINA.",
     ["El dato clave es la suspensión brusca 36 h antes en alguien sin crisis previas. El feocromocitoma (A) daría crisis repetidas sin ese desencadenante."])
save('cards_cd3b4.json')
print(len(cards))
