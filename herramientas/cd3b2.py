# -*- coding: utf-8 -*-
# CD T3 B2 (5 dic): betabloqueantes, calcioantagonistas y nitratos (v2, habilidad actualizada). Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.CD)
lib2.AUTO.update({"BB": "betabloqueante(s)", "ASI": "actividad simpaticomimética intrínseca", "FC": "frecuencia cardiaca",
                  "PA": "presión arterial", "AV": "auriculoventricular", "TSV": "taquicardia supraventricular",
                  "FA": "fibrilación auricular", "NTG": "nitroglicerina", "NO": "óxido nítrico", "GMPc": "guanosín monofosfato cíclico",
                  "iPDE5": "inhibidores de la fosfodiesterasa 5 (sildenafilo, tadalafilo)", "EPOC": "enfermedad pulmonar obstructiva crónica",
                  "ARNI": "inhibidor del receptor de angiotensina y de la neprilisina (sacubitrilo-valsartán)",
                  "ARM": "antagonista del receptor mineralcorticoide (espironolactona, eplerenona)",
                  "iSGLT2": "inhibidores del cotransportador sodio-glucosa tipo 2 (-gliflozina)", "i.v.": "intravenosa"})
D = "MIR::Cardiologia::(Top 10) T3 Farmacos en Cardiologia::B2 Betabloqueantes calcioantagonistas y nitratos"
T = "CD_T3 B2"
VN = "Valores normales: FC 60-100 lpm · PA < 140/90 mmHg (hipotensión < 90 de sistólica) · FEVI ≥ 50 % (actualización 2026: reducida < 50 %)."

# ---------- Betabloqueantes ----------
c2(D, T, "Betabloqueantes: ¿qué efecto produce el bloqueo de los receptores BETA-1 y el de los BETA-2, y DÓNDE está cada uno?",
   "BETA-1 (CORAZÓN) → inotropo y cronotropo NEGATIVO (late más lento y con menos fuerza). BETA-2 (VASOS y BRONQUIOS) → VASOCONSTRICCIÓN (en los vasos) y BRONCOCONSTRICCIÓN (en los bronquios).",
   ["💡 Beta-2 es «el que DILATA»: si lo bloqueas, el bronquio se cierra (ASMA) y la arteria queda en manos del alfa sin freno (VASOESPASMO, Raynaud).",
    "Tu fallo: la vasoconstricción NO es en el corazón, es en los VASOS; el corazón es cosa de beta-1."],
   pista="Beta-1 = 1 corazón · Beta-2 = 2 pulmones (y los vasos).")
c2(D, T, "Betabloqueantes: clasificación (cardioselectivos, no selectivos, vasodilatadores, ASI) y los dos «especiales» (sotalol, esmolol).",
   "CARDIOSELECTIVOS (solo beta-1): metoprolol, atenolol. NO SELECTIVOS (beta-1 + beta-2): propranolol, nadolol. VASODILATADORES: carvedilol y labetalol (+ bloqueo alfa-1); bisoprolol (cardioselectivo + agonista beta-2). CON ASI: pindolol, alprenolol, acebutolol, oxprenolol. SOTALOL: BB + antiarrítmico clase III (alarga el QT). ESMOLOL: vida media más corta → perfusión i.v.",
   ["Dato extra del profesor: el CARVEDILOL (efecto alfa) baja más la PA → en IC con FEVI muy baja y PA justa se suele preferir otro. Un bisoprolol de 2,5-5 mg «no hipotensa a la gente»."])
c2(D, T, "Betabloqueantes con ASI (actividad simpaticomimética intrínseca): ¿cuáles son y qué tienen de especial?",
   "PACO: PINDOLOL, ALPRENOLOL, ACEBUTOLOL, OXPRENOLOL. Son agonistas PARCIALES: bajan POCO la FC en reposo, pero impiden que suba con el ejercicio.",
   [], img=["CD_T3_regla_PACO.png"], mnemo="PACO = Pindolol, Alprenolol, aCebutolol, Oxprenolol.")
c2(D, T, "IC con FEVI reducida (< 50 % desde las guías 2026): ¿qué 4 betabloqueantes aumentan la supervivencia y cómo se inician?",
   "CARVEDILOL, METOPROLOL, BISOPROLOL y NEBIVOLOL (MIR). Se empiezan con el paciente ESTABLE y EUVOLÉMICO, a DOSIS BAJA, subiendo hasta la DOSIS MÁXIMA TOLERADA.",
   ["Actualización 2026 (guías ESC, AMIR): IC con FEVI REDUCIDA = FEVI < 50 % (desaparece la «levemente reducida» 41-49 %); el tratamiento que antes era para FEVI ≤ 40 % vale ahora para toda FEVI < 50 %. El manual de la 20.ª ed. aún dice ≤ 40 %.", "Por qué: frenan el exceso de catecolaminas que REMODELA el corazón.",
    "Bajan la MUERTE SÚBITA y la muerte por PROGRESIÓN de la IC.",
    "Clase: el objetivo NO es una cifra de FC, es la dosis máxima que aguante (lo limitan hipotensión y bradicardia).",
    "Diabéticos con FEVI reducida: indicados igual, aunque empeoran la glucemia y enmascaran las hipoglucemias."],
   img=["CD_T3_recuerda_BB_supervivencia_IC.png"],
   mnemo="Clase: «los que CaMBiaN el pronóstico» = CArvedilol, Metoprolol, BIsoprolol, Nebivolol.",
   trampa="Atenolol o propranolol NO están entre los 4; «empezar a dosis plena» o «en plena descompensación» es incorrecto.")
c2(D, T, "Betabloqueantes: indicaciones aparte de la IC con FEVI reducida (y su beneficio tras un SCA según la FEVI).",
   "MCH: tratamiento sintomático de ELECCIÓN. CARDIOPATÍA ISQUÉMICA: primer antianginoso habitual (bajan FC y contractilidad → menos consumo de O2). HTA: SEGUNDA línea. Otras: hipertiroidismo, temblor esencial, disección aórtica, profilaxis de migraña.",
   ["Tras un SCA: FEVI ≤ 40 % → claramente indicados (aumentan la supervivencia); 41-49 % → algún beneficio; ≥ 50 % → no parecen aportar."])
c2(D, T, "Betabloqueantes: CONTRAINDICACIONES y efectos secundarios (Tabla 1).",
   "CONTRAINDICACIONES: BRONCOESPASMO/ASMA (MIR) · VASOESPASMO (Raynaud, ANGINA VASOESPÁSTICA) · IC AGUDA GRAVE · BLOQUEO AV y BRADICARDIA · relativa: claudicación intermitente. EFECTOS: vasoconstricción periférica (no los cardioselectivos), impotencia, menos tolerancia al ejercicio, hipertrigliceridemia, Raynaud.",
   ["Clase: contraindicados en el ASMÁTICO, NO en el EPOC.",
    "Tu respuesta: se te olvidó el VASOESPASMO (y repetiste IC aguda grave). Es la que más cae en casos."],
   img=["CD_T3_tabla1_betabloqueantes.png"],
   mnemo="«ABBV»: Asma · Bloqueo/Bradicardia · IC aguda grave (Bomba que falla) · Vasoespasmo.")
c2(D, T, "Detección rápida: ANGINA VASOESPÁSTICA → ¿qué fármaco NO y cuál SÍ?",
   "Dolor en REPOSO de MADRUGADA + ST ELEVADO que se NORMALIZA al ceder + coronarias SANAS (a menudo fumador/a, Raynaud) = VASOESPÁSTICA → NO betabloqueantes; SÍ CALCIOANTAGONISTAS ± NITRATOS.",
   ["💡 El BB bloquea beta-2 (que dilata) → el alfa contrae sin oposición → más espasmo.",
    "Clase: es «como un Raynaud de las coronarias»."],
   det="Reposo + madrugada + ST que va y viene + coronarias limpias = vasoespasmo.",
   trampa="Cambiar a un cardioselectivo (atenolol) NO lo hace seguro; ni stent (no hay lesión).")

# ---------- Calcioantagonistas ----------
c2(D, T, "Calcioantagonistas: diferencias entre DIHIDROPIRIDINAS y NO DIHIDROPIRIDINAS (dónde actúan, efecto en la FC, efectos adversos).",
   "DIHIDROPIRIDINAS (-DIPINO: nifedipino, amlodipino, felodipino, nicardipino): actúan en los VASOS → vasodilatan → TAQUICARDIA REFLEJA (MIR) · efectos: EDEMAS en tobillos, rubor, hipotensión, náuseas, estreñimiento. NO DIHIDROPIRIDINAS (VERAPAMILO, DILTIAZEM): actúan en el CORAZÓN → bajan FC, contractilidad y conducción AV → BRADICARDIZANTES · efectos: IC, bradicardia, bloqueo AV.",
   ["Mecanismo común: bloquean los canales de calcio → menos calcio dentro de la célula."],
   img=["CD_T3_esquema_calcioantagonistas.png"],
   mnemo="«PINOS a los VASOS» · «VERA y DILTI al CORAZÓN».")
c2(D, T, "Angina: ¿por qué NO se da NIFEDIPINO de liberación rápida en monoterapia y qué se hace?",
   "Vasodilata de golpe → TAQUICARDIA REFLEJA → más consumo de O2 → EMPEORA la angina (MIR). Si se usa, ASOCIADO a un BB; en HTA/angina mejor dihidropiridinas de ACCIÓN PROLONGADA.",
   [], pista="Angina que empeora tras nifedipino + FC alta = taquicardia refleja.")
c2(D, T, "VERAPAMILO y DILTIAZEM: ¿qué clase de antiarrítmico son, para qué sirven y cuándo están contraindicados?",
   "CLASE IV: frenan el NODO AV (MIR 13, 235) → TSV y FA con respuesta ventricular RÁPIDA. CONTRAINDICADOS: FEVI DEPRIMIDA, IC aguda grave, BRADICARDIA y BLOQUEO AV.",
   ["Clase: antes de darlos, confirmar con ECOCARDIOGRAMA que NO hay disfunción ventricular.",
    "Las dihidropiridinas NO frenan el nodo (no sirven para la FA).",
    "Útiles cuando el BB está contraindicado (p. ej. ASMÁTICO con FA rápida y FEVI normal → DILTIAZEM)."],
   pista="FA rápida + asma + FEVI normal → diltiazem/verapamilo. FA rápida + FEVI deprimida → NUNCA verapamilo/diltiazem.")
c2(D, T, "¿Qué asociación de BETABLOQUEANTE + CALCIOANTAGONISTA hay que evitar y cuál es correcta? ¿Cómo se ve el problema en el ECG?",
   "EVITAR (precaución): BB + VERAPAMILO/DILTIAZEM (MIR 14, 63) → se suman → BRADICARDIA y BLOQUEO AV (incluso completo). CORRECTA: BB + DIHIDROPIRIDINA (amlodipino), muy usada en la angina.",
   ["Clase: «los PINOS SÍ se asocian a los BB»; el BB ahorra O2 y el «pino» vasodilata.",
    "Bloqueo AV COMPLETO en el ECG: ondas P REGULARES que no conducen + QRS LENTOS y REGULARES (escape) sin relación con las P → mareo, presíncope, síncope."],
   img=["CD_T7_fig5_ECG_BAV3_sinpie.png"],
   recuerda="Bloqueo AV completo (T7): aurículas y ventrículos laten cada uno a su ritmo (disociación AV).")

# ---------- Nitratos ----------
c2(D, T, "Nitratos: mecanismo de acción, vías y preparados de acción breve y prolongada.",
   "Se transforman en NO → sube el GMPc → baja el calcio intracelular → VASODILATACIÓN sobre todo VENOSA (baja la precarga), también arterial y coronaria. BREVE: NTG sublingual, NTG i.v., NITROPRUSIATO i.v. PROLONGADA: parches de NTG, mono- y dinitrato de isosorbide (oral).", [])
c2(D, T, "Nitratos: ¿cuál es el principal problema del uso crónico y cómo se evita?",
   "TOLERANCIA (TAQUIFILAXIA) (MIR) → necesitan un PERIODO DIARIO LIBRE de fármaco.",
   ["Clase: el PARCHE se pone a las 8:00 y se quita a las 20:00; de noche se descansa."],
   trampa="Angina que reaparece con el parche puesto 24 h → NO subir la dosis ni pasar a pautas sin descanso: dejar HORAS LIBRES.")
c2(D, T, "Nitratos: indicaciones (NTG y nitroprusiato) y efectos secundarios.",
   "NTG: EDEMA AGUDO DE PULMÓN y ANGINA (rescate sublingual). NITROPRUSIATO: de ELECCIÓN en las CRISIS HIPERTENSIVAS. EFECTOS: CEFALEA, hipotensión, taquicardia refleja, rebote de vasoespasmo coronario, isquemia cerebral, metahemoglobinemia. Nitroprusiato además: ACIDOSIS LÁCTICA, acumulación de TIOCIANATO e HIPOTIROIDISMO.", [])
c2(D, T, "Nitratos: CONTRAINDICACIONES y por qué es peligroso combinarlos con sildenafilo.",
   "ESTENOSIS AÓRTICA SEVERA, MCH OBSTRUCTIVA y pacientes con iPDE5 (sildenafilo, tadalafilo) o RIOCIGUAT.",
   ["💡 El nitrato FABRICA GMPc y el iPDE5 impide DESTRUIRLO → se suman → HIPOTENSIÓN GRAVE/shock."],
   pista="Angina con parche + «pastilla para la erección» + PA muy baja → nitrato + iPDE5: NO dar más nitratos.")
c2(D, T, "Angina estable (clase): escalón del tratamiento antianginoso y rescate.",
   "1) BB (con FEVI preservada también verapamilo/diltiazem) → 2) BB + AMLODIPINO (suele ir ANTES que los nitratos) → 3) NITRATOS (oral o parche) → 4) RANOLAZINA (sobre todo enfermedad microvascular). RESCATE: NTG sublingual; si en 10-15 min no cede, otra y al hospital.", [],
   recuerda="IC con FEVI reducida (< 50 % desde 2026): «4 fantásticos» (ahora «tratamiento médico fundacional») = BB + ARNI (o IECA/ARA II) + ARM + iSGLT2, todos a dosis máxima tolerada (límites: hipotensión e hiperpotasemia).")

# ---------- Casos ----------
case(D, T + " caso", "Caso (propia, basada en el dato MIR 2014 #63) · Varón de 74 años con HTA y angina estable en tratamiento con BISOPROLOL 5 mg/día. Hace 10 días se le añadió VERAPAMILO. Consulta por mareos y 2 presíncopes. PA 105/60 mmHg, FC 36 lpm regular. ECG en la imagen. ¿Qué explica mejor el cuadro?",
     ["A) Bradicardia sinusal esperable por el bisoprolol, sin relevancia", "B) Bloqueo AV completo por la suma de bisoprolol y verapamilo",
      "C) Bloqueo AV de primer grado por el verapamilo", "D) Hipotensión ortostática por el efecto vasodilatador del verapamilo"],
     "B) Bloqueo AV COMPLETO por BB + verapamilo.",
     ["Cómo leer el ECG: las ondas P salen REGULARES pero no les sigue un QRS; los QRS van a su ritmo, LENTOS y REGULARES, sin relación con las P → disociación AV = bloqueo AV completo.",
      "Por qué: los dos frenan el nodo AV → se suman (MIR 14, 63).",
      "A: en la bradicardia sinusal cada P va seguida de QRS. C: el de primer grado solo alarga el PR (> 0,20 s) y no da FC de 36. D: no explica la FC de 36.",
      VN + " PR 0,12-0,20 s."],
     fimg=["CD_T7_fig5_ECG_BAV3_sinpie.png"], pista="BB + verapamilo/diltiazem + FC < 40 → bloqueo AV por la asociación.")
case(D, T + " caso", "Caso (propia) · TU FALLO · Varón de 69 años con IC y FEVI del 30 % y FA permanente, en tratamiento con bisoprolol, sacubitrilo-valsartán, espironolactona y dapagliflozina. Euvolémico, PA 112/70 mmHg, FC 104 lpm. Para bajar la frecuencia, ¿qué opción está CONTRAINDICADA?",
     ["A) Subir la dosis de bisoprolol si la tolera", "B) Mantener el resto del tratamiento a la dosis máxima tolerada",
      "C) Añadir diltiazem", "D) Revisar en unas semanas la FC tras ajustar el bisoprolol"],
     "C) Añadir DILTIAZEM.",
     ["Paso a paso: 1) FEVI 30 % = reducida (< 50 % desde 2026). 2) Verapamilo y diltiazem están CONTRAINDICADOS con FEVI deprimida (su efecto inotropo negativo empeora la IC). 3) Lo correcto para bajar la FC es subir el BB (que además alarga la vida).",
      "Tu respuesta fue B: mantener los 4 fantásticos a dosis máxima tolerada es lo CORRECTO, no está contraindicado.",
      "A y D: también son correctas (ajustar el BB y reevaluar).", VN],
     pista="FEVI deprimida → nunca verapamilo/diltiazem.")
case(D, T + " caso", "Caso (propia) · TU DUDA (B o D) · Mujer de 41 años, fumadora, con Raynaud. Dolor torácico opresivo en REPOSO, de MADRUGADA, de 10 min. ECG durante el dolor: elevación del ST en V2-V4 que se NORMALIZA al ceder; coronariografía SIN lesiones. Le habían pautado propranolol y los episodios son más frecuentes. ¿Qué es lo correcto?",
     ["A) Es una angina estable mal controlada; subir el propranolol", "B) Cambiar a atenolol, que al ser cardioselectivo es seguro en esta paciente",
      "C) Implantar un stent en la descendente anterior", "D) Retirar el propranolol e iniciar un calcioantagonista, con nitratos si hace falta"],
     "D) Retirar el propranolol → CALCIOANTAGONISTA ± NITRATOS.",
     ["Paso a paso: 1) Reposo + madrugada + ST que sube y se normaliza + coronarias sanas = ANGINA VASOESPÁSTICA. 2) El VASOESPASMO es contraindicación de TODOS los BB (Tabla 1), no solo de los no selectivos. 3) Tratamiento: vasodilatadores (calcioantagonistas y nitratos).",
      "B (tu duda): el atenolol sigue siendo un BB → sigue contraindicado. A: no es angina estable (es en reposo y con coronarias sanas). C: no hay lesión que tratar."],
     pista="Vasoespasmo → ningún BB, aunque sea cardioselectivo.")
case(D, T + " caso", "Caso (propia) · TU FALLO · Varón de 64 años ingresado por edema agudo de pulmón; FEVI 28 %. Tras diuréticos i.v. está SIN congestión, PA 115/70 mmHg, FC 92 lpm. No toma betabloqueante. ¿Qué es lo más adecuado respecto al BB?",
     ["A) Iniciar atenolol, porque al ser cardioselectivo es el más seguro en la IC", "B) No iniciar ningún BB hasta 6 meses de estabilidad",
      "C) Iniciar bisoprolol a dosis plena para bajar la FC por debajo de 60 cuanto antes", "D) Iniciar bisoprolol a dosis baja y subir hasta la dosis máxima tolerada"],
     "D) Bisoprolol a DOSIS BAJA y titular hasta la MÁXIMA TOLERADA.",
     ["Paso a paso: 1) FEVI 28 % (reducida) → BB indicado (aumenta la supervivencia). 2) Ya está estable y euvolémico → es el momento. 3) Se empieza BAJO y se sube poco a poco (manual: titulación hasta la máxima tolerada).",
      "Tu respuesta fue C: el fármaco es correcto, pero a dosis plena de golpe puede descompensar la IC (inotropo negativo) y dar hipotensión/bradicardia; además el objetivo no es «FC < 60», es la dosis máxima tolerada.",
      "A: el atenolol no está entre los 4 que alargan la vida. B: no hay que esperar meses; se inicia al estabilizarse.", VN],
     pista="BB en IC: bajo → subir → máxima tolerada (nunca dosis plena de entrada).")
case(D, T + " caso", "Caso (propia, basada en el dato MIR 2013 #235) · Mujer de 54 años ASMÁTICA (varias crisis al año) con FA a 140 lpm de 2 días, PA 132/80 mmHg, FEVI 60 %, ya anticoagulada. ¿Qué fármaco es el más adecuado para el control de la frecuencia?",
     ["A) Propranolol", "B) Diltiazem", "C) Amlodipino", "D) Nifedipino de acción prolongada"],
     "B) DILTIAZEM.",
     ["Asma → BB contraindicado (A). FEVI normal → verapamilo/diltiazem permitidos. Las dihidropiridinas (C, D) NO frenan el nodo AV.", VN])
save('cards_cd3b2.json')
print(len(cards))
