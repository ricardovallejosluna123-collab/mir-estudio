# -*- coding: utf-8 -*-
# CD T7 B2 (7 dic): BAV completo, FA lenta/bloqueada, indicaciones y marcapasos. Fallos: 10, 12 (dudosa); incompletas 1, 2, 4, 5, 6.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.CD)
lib2.AUTO.update({"AV": "auriculoventricular", "NAV": "nodo auriculoventricular", "BAV": "bloqueo auriculoventricular",
                  "ECG": "electrocardiograma", "FC": "frecuencia cardiaca", "IAM": "infarto agudo de miocardio",
                  "FA": "fibrilación auricular", "PA": "presión arterial", "AD": "aurícula derecha", "VD": "ventrículo derecho",
                  "VI": "ventrículo izquierdo", "TRC": "terapia de resincronización cardiaca", "BRI": "bloqueo de rama izquierda",
                  "NYHA": "escala de síntomas de la IC (I a IV)", "lpm": "latidos por minuto",
                  "DDD": "marcapasos bicameral: estimula y sensa en aurícula y ventrículo, inhibe y desencadena",
                  "VVI": "marcapasos monocameral ventricular: estimula y sensa en ventrículo, se inhibe",
                  "AAI": "marcapasos monocameral auricular: estimula y sensa en aurícula, se inhibe"})
D = "MIR::Cardiologia::(Top 12) T7 Bradicardias::B2 BAV completo y marcapasos"
T = "CD_T7 B2"

c2(D, T, "BAV COMPLETO (3.er grado): qué se ve en el ECG y en el pulso venoso yugular.",
   "NINGUNA P conduce → DISOCIACIÓN AV (MIR 25, 12; MIR 12, 5): P REGULARES por un lado y QRS REGULARES y LENTOS por otro, sin relación (PR variables). Pulso yugular: ONDAS «a» CAÑÓN.",
   ["💡 Ondas a cañón: a veces la aurícula se contrae con la tricúspide cerrada (el ventrículo se contrae a la vez) → la sangre rebota al cuello.",
    "💡 Las P van más rápido que los QRS → parece que la P «se acerca» al QRS latido a latido, y algunas caen pegadas o dentro del QRS: no es Wenckebach, es disociación.",
    "Tu respuesta: te faltaron las ondas a cañón."],
   img=["CD_T7_fig5_ECG_BAV3_sinpie.png"])
c2(D, T, "BAV completo SUPRAHISIANO vs INFRAHISIANO: asociación con el IAM, ritmo de escape, QRS, respuesta a atropina y a isoproterenol.",
   "SUPRAHISIANO: IAM INFERIOR · escape 40-60 lpm · QRS ESTRECHO · atropina SÍ · isoproterenol SÍ. INFRAHISIANO: IAM ANTERIOR · escape 20-40 lpm · QRS ANCHO · atropina NO · isoproterenol SÍ.",
   ["Tratamiento agudo: atropina o isoproterenol; si no basta → marcapasos TEMPORAL. Luego marcapasos DEFINITIVO (MIR 12, 6).",
    "Tu respuesta: faltó la asociación con el IAM (inferior / anterior)."],
   img=["CD_T7_tabla3_BAV_completo_supra_vs_infra.png"])
c2(D, T, "Clase: los 3 datos de una bradicardia INFRAHISIANA y PELIGROSA, y por qué NO atropina.",
   "1) SÍNCOPE. 2) Escape con QRS ANCHO. 3) FC < 30 lpm. NO ATROPINA: solo acelera el nodo sinusal y el NAV → llegan MÁS P al tejido enfermo bajo el His, que conduce peor → puede EMPEORAR el bloqueo.",
   ["Atropina = antimuscarínico: quita el freno vagal, que actúa sobre todo en nodo sinusal y NAV (no en el His-Purkinje)."],
   trampa="Escape de QRS ancho + atropina = error típico.")
c2(D, T, "Bradicardia inestable (infrahisiana): tratamiento PUENTE hasta el marcapasos definitivo (fármacos y eléctrico).",
   "FÁRMACOS que estimulan el SIMPÁTICO (beta): ADRENALINA en bolos + ISOPROTERENOL (isoprenalina) en PERFUSIÓN. ELÉCTRICO: marcapasos TRANSCUTÁNEO (parches, temporal) → marcapasos TRANSVENOSO TRANSITORIO (cable al ápex del VD por vía central).",
   ["El DEFINITIVO se pone después (no de madrugada), tras descartar causas reversibles: fármacos frenadores, ISQUEMIA (IAM inferior → revascularizar) e iones (HIPERPOTASEMIA).",
    "Tu respuesta: explicaste muy bien lo de la atropina; faltó qué se usa (adrenalina, isoproterenol, transcutáneo, transvenoso)."],
   pista="Síncope + QRS ancho + FC < 30 → isoproterenol + marcapasos transitorio.")
c2(D, T, "BAV en un paciente con FA: diferencia entre FA LENTA y FA BLOQUEADA y qué bloqueo hay detrás.",
   "FA LENTA: ritmo IRREGULAR con FC MUY BAJA → BAV de ALTO GRADO. FA BLOQUEADA: BAV COMPLETO → ESCAPE (nodal o idioventricular) LENTO y REGULAR (MIR 24, 13).",
   ["En la FA no hay P → no se habla de BAV de 1.er ni 2.º grado.",
    "Detección rápida: FA + QRS REGULARES y lentos = BAV completo. Si toma DIGOXINA → piensa en intoxicación digitálica."],
   img=["CD_T7_fig6_FA_bloqueada.png"])
c2(D, T, "Indicaciones de marcapasos DEFINITIVO: en el SINTOMÁTICO y en el ASINTOMÁTICO (todas).",
   "SINTOMÁTICO: CUALQUIER bradicardia. ASINTOMÁTICO: disfunción sinusal con pausas diurnas > 6 s · MOBITZ II · BAV 2:1 · BAV AVANZADO · BAV COMPLETO · BLOQUEO DE RAMA ALTERNANTE (MIR).",
   ["NO en el BAV de 1.er grado asintomático; en general NO en el Mobitz I asintomático.",
    "Bloqueo de rama alternante: ECG con bloqueo de rama derecha unas veces y de rama izquierda otras → todo el sistema de conducción enfermo.",
    "Clase: «Sintomáticos, cualquiera. Asintomáticos, el que se va a morir: el infrahisiano».",
    "Tu respuesta: faltó el bloqueo de rama alternante."],
   img=["CD_T7_tabla4_indicaciones_marcapasos.png"])
c2(D, T, "Marcapasos: qué significa cada una de las 3 LETRAS.",
   "1.ª: dónde ESTIMULA (A aurícula, V ventrículo, D ambos). 2.ª: dónde SENSA los latidos del paciente (A ondas P, V QRS, D ambos). 3.ª: qué hace al sensar: I = se INHIBE; D = inhibe + DESENCADENA (estimula el ventrículo tras sentir una P y esperar un PR fisiológico → sincronía AV).",
   ["Tu respuesta: diste el significado de A, V y D, pero no qué indica cada posición (estimula / sensa / respuesta)."],
   img=["CD_T7_tabla5_modos_marcapasos.png"])
c2(D, T, "¿Cuándo DDD, cuándo VVI y por qué? ¿Y el AAI?",
   "DDD (AD + VD): DISFUNCIÓN SINUSAL y BAV en RITMO SINUSAL. VVI (solo VD): BAV con FA PERMANENTE (MIR 22, 124). AAI: en teoría disfunción sinusal, pero NO se usa.",
   ["💡 Por qué VVI en la FA: el cable auricular sirve para que el ventrículo SIGA a la aurícula; en la FA la aurícula FIBRILA (no hay P útiles que seguir ni aurícula que estimular).",
    "💡 Por qué no AAI: ≈ 1 %/año de las disfunciones sinusales desarrollan BAV → se pone DDD «por si acaso».",
    "VDD: antiguo, un cable en VD con sensor en AD (BAV en sinusal sin disfunción sinusal).",
    "Rx: VVI = 1 cable (punta en VD); DDD = 2 cables (AD y VD); resincronizador = 3 (AD, VD y VI por el seno coronario).",
    "Tu respuesta: faltó el porqué del VVI."],
   img=["CD_T7_fig7_marcapasos_VVI_DDD.png"])
c2(D, T, "Las 2 situaciones en que un paciente con marcapasos debe llevar RESINCRONIZADOR (o estimulación fisiológica) y por qué.",
   "1) DE ENTRADA: indicación de marcapasos con FEVI < 40 % → resincronizador o estimulación fisiológica en vez del convencional. 2) «UPGRADE»: portador de marcapasos convencional que ESTIMULA ≥ 40 % de los latidos y cuya FEVI cae a ≤ 35 % con síntomas a pesar del tratamiento óptimo de la IC (MIR 25, 104).",
   ["💡 Por qué: estimular SOLO desde el VD activa primero el VD y luego el VI → QRS ancho tipo BRI → ASINCRONÍA → baja la FEVI. El resincronizador estimula los 2 ventrículos a la vez (biventricular).",
    "Es la misma lógica que el resincronizador en la IC con BRI: el marcapasos «fabrica» un BRI.",
    "Tu duda: no es «siempre que esté estimulando»: en la situación 2 hace falta que estimule mucho (≥ 40 %) Y que la FEVI haya caído a ≤ 35 % con síntomas."],
   img=["CD_T7_fig8_resincronizador_DDD.png"])
c2(D, T, "Estimulación FISIOLÓGICA y marcapasos SIN CABLES: qué son y para quién.",
   "FISIOLÓGICA: cable ventricular atornillado en el HAZ DE HIS o en la RAMA IZQUIERDA (atraviesa el septo) → QRS casi ESTRECHO, como el del paciente; atractiva con FEVI baja como alternativa a la resincronización. SIN CABLES: cilindro con batería y electrodo implantado por CATETERISMO en el VD → MAL ACCESO VENOSO o ALTO RIESGO DE INFECCIÓN (marcapasos previo infectado).",
   ["Clase: hoy se prefiere la RAMA IZQUIERDA (en el His el cable acaba perdiendo la captura).",
    "Marcapasos convencional → QRS ANCHO; fisiológico → QRS parecido al propio."],
   img=["CD_T7_fig9_estimulacion_fisiologica.png"])

case(D, T + " caso", "MIR 2022 #124. Mujer de 82 años con FA permanente desde hace 10 años y función sistólica de ambos ventrículos conservada, con episodios SINTOMÁTICOS de BAV completo. Se decide implantar un sistema de estimulación definitivo. ¿Cuál está indicado?",
     ["A) Marcapasos DDD (bicameral)", "B) Marcapasos VVI (monocameral ventricular)", "C) Marcapasos AAI (monocameral auricular)", "D) Terapia de resincronización cardiaca"],
     "B) Marcapasos VVI.",
     ["FA permanente → no interesa sensar ni estimular la aurícula (fibrila) → solo cable en el ventrículo.",
      "A) DDD: para BAV en ritmo SINUSAL. C) AAI: no estimula el ventrículo → no evita la bradicardia. D) TRC: solo con FEVI deprimida; aquí es normal.",
      "Tu respuesta: B (acierto)."])
case(D, T + " caso", "MIR 2025 #104. Varón de 71 años con marcapasos bicameral por BAV completo, en ritmo sinusal a 85 lpm con 99 % de estimulación ventricular. Eco: dilatación y disfunción de ambos ventrículos, FEVI 30 % (normal ≥ 50 %) e insuficiencia mitral FUNCIONAL grave; coronarias sin lesiones. NYHA III a pesar del tratamiento óptimo de la IC. ¿Primera opción de tratamiento?",
     ["A) Cirugía de reparación mitral", "B) Cirugía de sustitución mitral", "C) Terapia de resincronización cardiaca", "D) Reparación percutánea mitral (MitraClip)"],
     "C) RESINCRONIZACIÓN (upgrade del marcapasos).",
     ["Estimula el 99 % (≥ 40 %) desde el VD → BRI artificial → asincronía → FEVI 30 % (≤ 35 %) con síntomas → upgrade a resincronizador (o estimulación fisiológica en rama izquierda).",
      "La insuficiencia mitral es FUNCIONAL (la válvula está sana; el VI dilatado la abre): al resincronizar, el VI se recupera y la insuficiencia mejora → A, B y D no son lo primero.",
      "Tu respuesta: C (acierto)."])
case(D, T + " caso", "Clase. Mujer de 79 años en urgencias tras un síncope en la calle; consciente, PA 95/55 mmHg. ECG: P regulares a 80 lpm sin relación con los QRS, que son ANCHOS (0,16 s; normal < 0,12) y regulares a 28 lpm. K 4,6 mEq/l (normal 3,5-5). Sin fármacos frenadores. ¿Actitud inicial más adecuada?",
     ["A) Atropina intravenosa en bolos", "B) Isoproterenol en perfusión y preparar un marcapasos transitorio (transcutáneo o transvenoso)",
      "C) Marcapasos definitivo bicameral esa misma madrugada", "D) Holter de 24 h antes de decidir"],
     "B) ISOPROTERENOL + MARCAPASOS TRANSITORIO.",
     ["BAV completo INFRAHISIANO con los 3 datos de peligro: síncope, QRS ancho y FC < 30.",
      "A) La atropina no sirve (y puede empeorar) en el infrahisiano. C) El definitivo no es de urgencia: primero estabilizar con fármacos/transitorio. D) El diagnóstico ya está en el ECG.",
      "Tu respuesta: B (acierto, con dudas)."],
     pista="Infrahisiano inestable → isoproterenol/adrenalina + transitorio; nunca atropina.")
case(D, T + " caso", "MIR 2025 #12. Varón de 80 años, fumador, con episodios de mareo de 3-4 minutos en los últimos días, sin relación con esfuerzo ni estrés. Hoy síncope con pérdida completa de conciencia de 15-20 s. PA 110/40 mmHg. Ver el ECG. ¿Cuál es el diagnóstico?",
     ["A) IAM con elevación del ST anterior", "B) BAV de 1.er grado", "C) BAV de 2.º grado Mobitz II", "D) BAV de 3.er grado"],
     "D) BAV de 3.er grado (en realidad, BAV AVANZADO «casi completo»; la opción más próxima).",
     ["CÓMO LEER EL ECG (derivación II larga): P REGULARES (~80 lpm) y QRS LENTOS (~50 lpm) que NO siguen a las P → DISOCIACIÓN AV.",
      "Las P parecen «acercarse» al QRS latido a latido porque van más rápido que los QRS: cada uno a su ritmo. Algunas P caen PEGADAS al QRS con un PR demasiado corto → no conducen: ese QRS es un ESCAPE.",
      "Libro Gordo: es un BAV avanzado (alguna P aún conduce); ninguna opción lo dice y la más próxima es el BAV completo (la pregunta debió anularse).",
      "B) En el 1.er grado todas las P conducen con PR largo y FIJO. C) En el Mobitz II el PR es CONSTANTE y de vez en cuando una P no conduce; aquí los PR cambian sin orden. A) No hay elevación del ST.",
      "Tu respuesta: A (fallo, con duda)."],
     img=["CD_T7_MIR2025_12_ECG_anotado.png"], fimg=["CD_T7_MIR2025_12_ECG.png"],
     pista="Síncope en anciano + P y QRS cada uno a su ritmo → BAV completo/avanzado → marcapasos.")
case(D, T + " caso", "MIR 2024 #13. ECG de 12 derivaciones (ver imagen). ¿Cuál de estas descripciones es INCORRECTA?",
     ["A) Ritmo auricular desorganizado con frecuencia ventricular irregular, muy sugestivo de FA",
      "B) Bloqueo bifascicular: bloqueo completo de rama derecha + hemibloqueo anterior izquierdo",
      "C) Episodios de BAV de alto grado o completo", "D) Elevación del ST en derivaciones inferiores, muy sugestiva de isquemia aguda"],
     "C) Es INCORRECTO hablar de BAV de alto grado o completo.",
     ["CÓMO LEER EL ECG: sin P y con línea de base irregular + RR IRREGULARES → FA (~70 lpm). QRS de 120 ms con rSR' en V1 → bloqueo de rama derecha; eje izquierdo → hemibloqueo anterior. ST elevado en II, III y aVF → isquemia inferior aguda.",
      "Los BAV son BRADIARRITMIAS: con FC normal e irregular no hay BAV. En la FA solo se habla de FA LENTA (alto grado: irregular y lenta) o FA BLOQUEADA (completo: regular y lenta).",
      "Tu respuesta: C (acierto, con dudas)."],
     img=["CD_T7_MIR2024_13_ECG_anotado.png"], fimg=["CD_T7_MIR2024_13_ECG.png"],
     pista="FC normal + irregular → no hay BAV; en la FA solo FA lenta o FA bloqueada.")
case(D, T + " caso", "Clase. Varón de 64 años con dolor torácico opresivo de 2 h. ECG: elevación del ST en II, III y aVF y BAV completo con escape de QRS ESTRECHO a 48 lpm. PA 115/70 mmHg, consciente y bien perfundido. ¿Actitud prioritaria?",
     ["A) Revascularización urgente (angioplastia primaria), con marcapasos transitorio solo si se hace inestable",
      "B) Marcapasos definitivo ya, porque el BAV completo siempre lo requiere",
      "C) Atropina y alta cuando la FC suba de 60 lpm", "D) Esperar 48 h y hacer un Holter antes de revascularizar"],
     "A) REVASCULARIZAR (angioplastia primaria); transitorio solo si se inestabiliza.",
     ["Paso 1: SCACEST INFERIOR → la coronaria derecha riega el NAV → bloqueo por ISQUEMIA = causa REVERSIBLE.",
      "Paso 2: escape de QRS estrecho a 48 lpm y estable → suprahisiano, sin datos de peligro.",
      "Paso 3: lo urgente es abrir la arteria; el BAV suele recuperarse. Clase: «al IAM inferior con bloqueo no hay que ponerle marcapasos (o solo transitorio): hay que revascularizarle».",
      "B) El definitivo solo si el BAV persiste tras corregir la causa. C) Dar el alta en un IAM es absurdo. D) Retrasar la reperfusión aumenta la necrosis.",
      "Tu respuesta: dudaste entre A y B."],
     pista="IAM inferior + BAV → revascularizar primero; el definitivo, nunca de entrada.")
case(D, T + " caso", "Mujer de 81 años con FA permanente tratada con digoxina y furosemida; astenia y náuseas desde hace 4 días. ECG: sin ondas P, línea de base que oscila y QRS estrechos REGULARES a 42 lpm. K 3,1 mEq/l (normal 3,5-5). ¿Qué indica el ECG y cuál es la causa más probable?",
     ["A) FA bloqueada (BAV completo con escape nodal), probablemente por intoxicación digitálica", "B) FA lenta por BAV de alto grado degenerativo",
      "C) Flúter auricular con conducción 4:1", "D) Paso a ritmo sinusal con bradicardia sinusal"],
     "A) FA BLOQUEADA por INTOXICACIÓN DIGITÁLICA.",
     ["FA + QRS REGULARES y lentos = BAV completo con escape nodal (QRS estrecho).",
      "Digoxina + náuseas (lo más precoz de la intoxicación) + HIPOPOTASEMIA (furosemida; el precipitante más importante) → intoxicación.",
      "B) La FA lenta es IRREGULAR. C) El flúter tiene ondas F en dientes de sierra. D) No hay P.",
      "Tu respuesta: dudaste entre A y B, te inclinabas por A (acierto)."])
save('cards_cd7b2.json')
print(len(cards))
