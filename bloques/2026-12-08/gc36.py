# -*- coding: utf-8 -*-
# GC T3+T6 express (8 dic): CIR + hemorragias del 3.er trimestre. Formato nuevo + descarte.
from lib2 import *
import lib2
lib2.AUTO.update({
    "FPEG": "feto pequeño para la edad gestacional", "CIR": "crecimiento intrauterino restringido", "PFE": "peso fetal estimado",
    "IP": "índice de pulsatilidad (cuánto «rebota» la onda: alto = mucha resistencia)", "AU": "arteria umbilical", "AUt": "arterias uterinas",
    "ACM": "arteria cerebral media", "ICP": "índice cerebroplacentario (ACM ÷ AU)", "DV": "ductus venoso",
    "RCTG": "registro cardiotocográfico", "AC/AA": "cociente circunferencia cefálica / abdominal",
    "PlGF": "factor de crecimiento placentario", "sFlt-1": "tirosina cinasa 1 soluble similar a fms (antiangiogénico)",
    "TORCH": "toxoplasma, otros, rubéola, citomegalovirus, herpes", "CMV": "citomegalovirus",
    "PP": "placenta previa", "OCI": "orificio cervical interno", "DPPNI": "desprendimiento prematuro de placenta normalmente inserta (abruptio)",
    "CID": "coagulación intravascular diseminada", "TA": "tensión arterial", "FC": "frecuencia cardiaca", "lpm": "latidos por minuto"})
D3 = "MIR::Ginecologia::(Top 17) T3 Crecimiento intrauterino restringido::B1 express"
D6 = "MIR::Ginecologia::(Top 18) T6 Hemorragias del tercer trimestre::B1 express"
T3, T6 = "GC_T3 B1", "GC_T6 B1"

# ---------- T3 CIR ----------
c2(D3, T3, "FPEG vs CIR: percentiles, Doppler, líquido, cociente AC/AA y causa de cada uno. (Incompleta el 8 dic: faltaron los percentiles)",
   "FPEG: PFE p3-p9, Doppler NORMAL, líquido normal, AC/AA = 1, constitucional. CIR: PFE < p3, o < p10 + Doppler ALTERADO; líquido ↓, AC/AA > 1, insuficiencia placentaria.",
   ["- Normal (adecuado a la edad gestacional): p10-p90.",
    "- FPEG (85 %): pequeño desde el inicio, proporcionado, por genética o etnia.",
    "- CIR (15 %): no alcanza su potencial; 2.º-3.er trimestre; sobre todo el abdomen (cabeza «grande» para un abdomen delgado).",
    "- Causa típica del CIR: fallo del remodelado de las arterias espirales → ↓ PlGF y ↑ sFlt-1 (como la preeclampsia).",
    "- Tu respuesta: el concepto estaba bien (incluido PlGF/sFlt-1); faltaron los cortes p3/p10 y el Doppler."],
   img=["GC_T3_tabla1_FPEG_vs_CIR.png"],
   det="PFE p6 + Doppler normal + líquido normal = FPEG · PFE p6 + IP de AU > p95 = CIR.",
   recuerda="Preeclampsia (GC T10): el mismo fallo placentario; ↑ sFlt-1/PlGF predice la preeclampsia.")

c2(D3, T3, "Criterios diagnósticos de CIR: ¿qué percentil basta por sí solo y qué alteraciones del Doppler cuentan?",
   "PFE < p3 (sin más) · o PFE p3-p9 + 1 alteración: IP de AU o AUt > p95, o IP de ACM o ICP < p5.",
   ["- AU y AUt > p95 = resistencias ALTAS (la placenta frena el paso).",
    "- ACM o ICP < p5 = resistencias BAJAS (el feto dilata el cerebro para protegerlo).",
    "- Clase: es «menor de p3», no «igual o menor»."],
   img=["GC_T3_tabla2_criterios_CIR.png"])

c2(D3, T3, "CIR: ¿por qué el abdomen es pequeño y el líquido amniótico está disminuido?",
   "«BRAIN SPARING»: el feto manda la sangre a cerebro, corazón y suprarrenales y se la quita al hígado (abdomen pequeño) y al RIÑÓN (menos orina → oligoamnios).",
   ["- Clase: «el líquido amniótico es la orina del feto».",
    "- Por eso el CIR placentario es asimétrico (AC/AA > 1)."])

c2(D3, T3, "¿Cuándo sospechar que un CIR NO es placentario y qué estudio se pide?",
   "CIR PRECOZ (< 24 sem) o muy severo (< p3), SIMÉTRICO, con Doppler umbilical NORMAL, o con polihidramnios/malformaciones → causa fetal o infecciosa.",
   ["- Estudio: eco morfológica, serología TORCH (la infección más frecuente: CMV) ± amniocentesis, cariotipo/array.",
    "- Factor de riesgo materno más importante del CIR en general: trastornos hipertensivos."],
   img=["GC_T3_recuerda_CIR_no_placentario.png"])

c2(D3, T3, "Doppler fetal en el CIR: ¿en qué orden se alteran los vasos, cuál es el «signo ominoso» clásico y cuál es el signo más grave?",
   "Orden U → C → D: arteria Umbilical → arteria Cerebral media → Ductus venoso. Signo ominoso clásico: flujo diastólico AUSENTE o REVERSO en la AU. Más grave: flujo REVERSO en el DV.",
   ["- AU: la placenta hace de «muro» → IP alto → diástole ausente → diástole reversa.",
    "- ACM: el feto dilata el cerebro → IP bajo.",
    "- DV: el corazón fracasa → onda alterada hasta flujo reverso.",
    "- Siempre falla en DIÁSTOLE: en sístole el corazón empuja; en diástole se ve si la placenta deja pasar la sangre.",
    "- Tu respuesta del 8 dic: correcta."],
   img=["GC_T3_tabla5_doppler_estadios.png"], mnemo="«U → C → D»: Umbilical, Cerebral, Ductus.")

c2(D3, T3, "Estadios del CIR (FPEG, I, II, III y IV): ¿qué Doppler define cada uno y cuándo y cómo se termina el embarazo?",
   "FPEG → inducción 40-41 · I → inducción 37 · II (diástole AUSENTE en AU) → cesárea ≥ 32-34 · III (diástole REVERSA en AU o IP del DV > p95) → cesárea ≥ 30 · IV (REVERSO en DV o RCTG patológico) → cesárea ≥ 26.",
   ["- Estadio I: PFE < p3 con Doppler normal, o AU/AUt > p95, o ACM/ICP < p5.",
    "- Seguimiento: FPEG cada 2-3 sem · I cada 1-2 sem · II cada 2-4 días · III cada 24-48 h · IV cada 12-24 h.",
    "- Del II en adelante, cesárea.",
    "- Si se termina antes de tiempo: corticoides (maduración pulmonar) + sulfato de magnesio (neuroprotección).",
    "- Tu respuesta del 8 dic: correcta; en el caso 5 dudaste porque aún no te sabes la tabla → esta es la tarjeta clave."],
   img=["GC_T3_tabla4_manejo_CIR.png"], mnemo="Semanas «37 - 34 - 30 - 26» (I, II, III, IV).",
   pista="Ausente en AU = II · Reverso en AU = III · Reverso en DV = IV.")

c2(D3, T3, "CIR precoz vs tardío: semana de corte, frecuencia, gravedad, asociación y qué vaso se altera.",
   "PRECOZ (< 32 sem, 30 %): grave, con PREECLAMPSIA, altera AU y DV. TARDÍO (≥ 32 sem, 70 %): leve, altera la ACM/ICP y es DIFÍCIL de diagnosticar.",
   ["- Control: Doppler (herramienta principal), PFE cada ≥ 15 días, RCTG desde la semana 26, TA 2-3 veces por semana.",
    "- Reposo absoluto: NO recomendado."],
   img=["GC_T3_tabla3_CIR_precoz_tardio.png"])

case(D3, T3 + " caso", "Caso (MIR 2024 #72, reescrita; acertaste dudando el 8 dic) · Gestante de 29 semanas remitida por sospecha de CIR. En la ecografía, el PFE está en el percentil 1 y el Doppler de la arteria umbilical muestra flujo diastólico REVERSO. ¿Cuándo se aconseja terminar la gestación?",
     ["A) Es un FPEG: inducción a las 40 semanas.", "B) Es un CIR estadio I: inducción a las 37 semanas.",
      "C) Es un CIR estadio III: cesárea a partir de las 30 semanas.", "D) Es un CIR estadio II: cesárea a partir de las 34 semanas."],
     "C) CIR estadio III → cesárea a partir de las 30 semanas.",
     ["- Paso 1: PFE p1 (< p3) → es CIR, no FPEG.",
      "- Paso 2: diástole REVERSA en la AU → estadio III.",
      "- Paso 3: III → cesárea desde la 30 (está de 29: control cada 24-48 h y corticoides).",
      "- ❌ A: un FPEG tiene PFE p3-p9 y Doppler normal; aquí p1 y Doppler alterado.",
      "- ❌ B: el estadio I solo tiene IP alto (sin diástole ausente ni reversa).",
      "- ❌ D: el II es diástole AUSENTE; reversa ya es III."],
     img=["GC_T3_tabla4_manejo_CIR.png"], pista="Reverso en AU = III = 30 semanas.")

case(D3, T3 + " caso", "Caso (MIR 2023 #75, reescrita) · Primigesta de 29 años, sin antecedentes, remitida a las 36+5 semanas por sospecha de restricción del crecimiento. TA 125/75 mmHg. Eco: PFE en el percentil 6 e IP de la arteria umbilical > p95. ¿Qué recomiendas?",
     ["A) Cesárea inmediata.", "B) Inducción del parto a partir de las 37 semanas.",
      "C) Controles semanales hasta el inicio espontáneo del parto.", "D) Controles semanales hasta las 40 semanas."],
     "B) Inducción a partir de las 37 semanas (CIR estadio I).",
     ["- p6 + IP de AU > p95 (sin diástole ausente ni reversa) → CIR I → inducción a la 37.",
      "- ❌ A: la cesárea es del estadio II en adelante.",
      "- ❌ C y D: eso sería un FPEG (Doppler normal)."])

case(D3, T3 + " caso", "Caso (MIR 2021 #24, reescrita; FALLADA el 8 dic) · Secundigesta de 34 semanas, asintomática, con diagnóstico ecográfico de feto pequeño para la edad gestacional (FPEG) con Doppler normal. Se le hace el RCTG de la imagen. ¿Cuál es el manejo?",
     ["A) Controles ecográficos periódicos de forma ambulatoria.", "B) Cesárea programada.",
      "C) Inducción del parto.", "D) Ingreso y control estricto materno-fetal."],
     "A) Controles ecográficos ambulatorios (FPEG con RCTG reactivo).",
     ["- Paso 1: FPEG con Doppler normal = feto sano y pequeño → control cada 2-3 semanas y parto en la 40-41.",
      "- Paso 2, leer el RCTG: línea de base ≈ 135-140 lpm (normal 110-160), 6 aceleraciones (subidas ≥ 15 lpm durante ≥ 15 s), variabilidad normal (5-25 lpm), sin deceleraciones y tocografía plana (sin contracciones) → RCTG REACTIVO = feto bien oxigenado.",
      "- Conclusión: nada urgente → ambulatorio.",
      "- ❌ B (la que marcaste): no hay ninguna indicación; ni siquiera un CIR I va a cesárea.",
      "- ❌ C: el FPEG se induce en la 40-41, no a las 34.",
      "- ❌ D: el ingreso es para CIR avanzados (II-IV) o RCTG patológico.",
      "- RCTG de alarma: variabilidad < 5 lpm (silente), deceleraciones tardías, bradicardia < 110 lpm o patrón sinusoidal."],
     fimg=["GC_T3_RCTG_MIR2021_24.png"], img=["GC_T3_RCTG_MIR2021_24_anotado.png"],
     pista="FPEG + Doppler normal + RCTG reactivo → ambulatorio y parto en la 40-41.")

c2(D3, T3, "¿Cómo se lee un RCTG y qué 4 datos definen que es REACTIVO (normal)?",
   "① Línea de base 110-160 lpm ② aceleraciones (≥ 15 lpm durante ≥ 15 s) ③ variabilidad 5-25 lpm ④ sin deceleraciones.",
   ["- Arriba: frecuencia cardiaca fetal. Abajo: tocografía (contracciones).",
    "- Alarma: variabilidad < 5 lpm (silente), deceleraciones tardías, bradicardia mantenida < 110 lpm, patrón sinusoidal (anemia fetal)."],
   img=["GC_T3_RCTG_MIR2021_24_anotado.png"])

# ---------- T6 hemorragias ----------
c2(D6, T6, "Hemorragias del 3.er trimestre: orden de frecuencia y la regla de oro de la exploración. (8 dic: dijiste que se prohíbe la eco transvaginal → ERROR)",
   "Placenta previa > abruptio > vasa previa > rotura uterina. Regla de oro: NUNCA TACTO VAGINAL; la ECOGRAFÍA TRANSVAGINAL SÍ se hace (es la prueba diagnóstica).",
   ["- El dedo entra en el cuello y puede romper una placenta previa → hemorragia masiva.",
    "- La sonda transvaginal se queda en la vagina, no entra en el cuello: es segura y más precisa que la abdominal para ver el OCI.",
    "- Esto es justo lo que pide el MIR 2017 #168 (siguiente paso = eco transvaginal)."],
   img=["GC_T6_tabla1_hemorragias_3T.png"], trampa="Prohibido = TACTO, no la eco transvaginal.")

c2(D6, T6, "Placenta previa: definición, tipos, factores de riesgo y clínica.",
   "Placenta en el SEGMENTO INFERIOR que puede tapar el OCI · FR: CESÁREA PREVIA, multiparidad, edad, abortos, gemelares, TABACO · sangrado ROJO, INDOLORO, abundante, recurrente, útero BLANDO y feto BIEN.",
   ["- Tipos: oclusiva total / parcial, marginal (llega al OCI), inserción baja (< 2 cm del OCI).",
    "- Frecuencia: 1 de cada 200 embarazos.",
    "- Diagnóstico: ecografía; se confirma en el 3.er trimestre (en el 2.º la mitad de las «bajas» suben al formarse el segmento).",
    "- Pronóstico bueno; el riesgo fetal es sobre todo la prematuridad."],
   img=["GC_T6_fig1_tipos_placenta_previa.png"],
   det="Sangrado rojo indoloro + útero blando + feto bien + cesárea previa = placenta previa.")

c2(D6, T6, "Placenta previa: tratamiento según el sangrado y la madurez fetal.",
   "Sangrado GRAVE → CESÁREA URGENTE a cualquier edad. Leve + feto inmaduro → ingreso, expectante y corticoides. Leve + feto maduro → no oclusiva: vaginal; OCLUSIVA: cesárea.",
   ["- Vaginal en una oclusiva solo si tapa < 10 % del OCI y está de parto.",
    "- Feto muerto → vaginal, salvo oclusiva total."],
   img=["GC_T6_fig2_actitud_placenta_previa.png"])

c2(D6, T6, "Abruptio placentae (DPPNI): mecanismo, factor de riesgo principal y clínica. (Incompleta el 8 dic: faltó el dolor y la hipertonía)",
   "Placenta bien colocada que se DESPEGA → coágulo retroplacentario que irrita el útero · FR principal: HTA/PREECLAMPSIA · sangre OSCURA y escasa, DOLOR brusco, útero HIPERTÓNICO («de piedra»), bradicardia fetal, madre en mal estado.",
   ["- Otros FR: tabaco, COCAÍNA, multiparidad, edad > 35, descompresión brusca (rotura de bolsa en polihidramnios), traumatismo, déficit de fólico, trombofilias.",
    "- Clase: «como si la madre, con la tensión tan alta, rechazara la placenta».",
    "- La sangre es oscura porque se queda un rato detrás de la placenta.",
    "- Frecuencia: 1 de cada 300."],
   img=["GC_T6_fig3_abruptio.png", "GC_T6_fig4_fisiopatologia_abruptio.png"],
   det="Preeclampsia + dolor brusco + útero de piedra + sangre oscura + bradicardia = abruptio.")

c2(D6, T6, "Abruptio: tratamiento, complicaciones y pronóstico.",
   "Feto VIVO → extracción fetal URGENTE (cesárea); feto muerto y madre estable → vaginal. Tratar shock y coagulopatía.",
   ["- 1.ª causa de CID en el embarazo (MIR).",
    "- Útero de Couvelaire: miometrio infiltrado de sangre («como una cebra») → atonía → hemorragia posparto.",
    "- Otras: insuficiencia renal, síndrome de Sheehan.",
    "- Pronóstico: malo para el feto (muerte 50-70 %); madre < 1 %."],
   pista="Embarazada con CID → pensar en abruptio.")

c2(D6, T6, "Rotura de vasa previa: mecanismo, clínica típica y tratamiento.",
   "Inserción VELAMENTOSA del cordón: vasos fetales por delante del cuello que se rompen al ROMPER LA BOLSA → sangre FETAL · hemorragia justo con la amniorrexis + BRADICARDIA fetal inmediata + MADRE BIEN (útero blando, sin dolor) → CESÁREA URGENTE.",
   ["- Mortalidad fetal muy alta (el feto pierde su propia sangre).",
    "- Se asocia a placenta baja, inserción velamentosa y FIV."],
   img=["GC_T6_fig5_vasa_previa.png"],
   det="Amniotomía + sangrado + bradicardia inmediata + madre estable = vasa previa.")

c2(D6, T6, "Rotura uterina: factor de riesgo, clínica y tratamiento.",
   "CICATRIZ UTERINA (cesárea) · BRADICARDIA fetal mantenida (lo más frecuente), DOLOR brusco intenso, hemorragia INTERNA, partes fetales PALPABLES bajo la piel → LAPAROTOMÍA urgente.",
   trampa="La cesárea previa es FR de placenta previa Y de rotura uterina: sin dolor y feto bien → previa; dolor brusco y feto mal → rotura.")

c2(D6, T6, "Detección rápida de las 4 hemorragias del 3.er trimestre: sangre, dolor, útero y feto.",
   "PREVIA: roja, sin dolor, útero blando, feto bien · ABRUPTIO: oscura, dolor, hipertonía, bradicardia · VASA PREVIA: al romper la bolsa, sin dolor, bradicardia, madre bien · ROTURA: interna, dolor brusco, partes fetales palpables, bradicardia.",
   ["- Placenta previa: cesárea previa, fumadora.",
    "- Abruptio: HTA/preeclampsia, cocaína.",
    "- Vasa previa: momento de la amniorrexis.",
    "- Rotura uterina: cicatriz uterina."],
   img=["GC_T6_tabla1_hemorragias_3T.png"])

case(D6, T6 + " caso", "Caso (MIR 2024 #71, reescrita) · Gestante de 37 semanas, fumadora, con una cesárea anterior y embarazo no controlado. Sangrado vaginal «como una regla», sin otros síntomas; sangrado activo, constante, rojo brillante. RCTG reactivo, línea de base 140 lpm, variabilidad normal, sin dinámica uterina. ¿Qué afirmación es correcta?",
     ["A) Ante la sospecha de placenta previa oclusiva total, finalizar mediante cesárea.", "B) Ante la sospecha de abruptio, cesárea urgente.",
      "C) Ante la sospecha de abruptio, parto vaginal porque el monitor es tranquilizador.", "D) Ante la sospecha de rotura uterina, cesárea urgente."],
     "A) Placenta previa oclusiva total → cesárea.",
     ["- Rojo + indoloro + feto bien + cesárea previa + fumadora → placenta previa; a término y oclusiva → cesárea.",
      "- ❌ B y C: el abruptio duele, el útero está duro y el feto suele estar mal.",
      "- ❌ D: la rotura da dolor brusco y bradicardia; aquí el RCTG es normal."])

case(D6, T6 + " caso", "Caso (MIR 2019 #231, reescrita; acertaste dudando el 8 dic) · Gestante de 36 semanas que sangra «como una regla». Tuvo una cesárea hace 4 años. No tiene contracciones ni dolor abdominal. RCTG: feto reactivo a 140 lpm. ¿Diagnóstico más probable?",
     ["A) Abruptio placentae.", "B) Rotura uterina.", "C) Rotura de vasa previa.", "D) Placenta previa."],
     "D) Placenta previa.",
     ["- Aunque no digan el color, decide así: SIN DOLOR + feto BIEN + cesárea previa → placenta previa.",
      "- ❌ A: el abruptio da dolor, hipertonía y bradicardia.",
      "- ❌ B (la trampa): la cesárea previa también es FR de rotura, pero la rotura da dolor brusco y bradicardia.",
      "- ❌ C: la vasa previa sangra al romper la bolsa y da bradicardia."],
     pista="Sin dolor + feto bien = placenta previa.")

case(D6, T6 + " caso", "Caso (MIR 2017 #168, reescrita; FALLADA el 8 dic) · Secundigesta de 32 semanas, sin controles, con una cesárea anterior. Acude por hemorragia vaginal. Con el espéculo se ve salir sangre roja por el orificio cervical externo. No tiene dolor. RCTG sin contracciones y con frecuencia fetal normal. Hemograma normal. ¿Cuál es el siguiente paso?",
     ["A) Cesárea urgente.", "B) Inducción del parto.", "C) Ecografía transvaginal.", "D) Rotura artificial de la bolsa."],
     "C) Ecografía transvaginal (para confirmar la placenta previa).",
     ["- Paso 1: sangre roja + sin dolor + cesárea previa + feto bien → sospecha de placenta previa.",
      "- Paso 2: no tiene controles → no sabemos dónde está la placenta → hay que verla: ECOGRAFÍA (transvaginal, segura y la más precisa).",
      "- Paso 3: madre estable (hemograma normal) y feto bien → hay tiempo para diagnosticar antes de decidir.",
      "- ❌ A (dudaste): la cesárea urgente es para sangrado GRAVE o inestabilidad; además, 32 semanas: si es leve, ingreso y corticoides.",
      "- ❌ B (la que marcaste): inducir con una posible placenta previa oclusiva es peligroso, y a las 32 semanas no está indicado.",
      "- ❌ D: romper la bolsa no trata nada y podría romper una vasa previa."],
     pista="Sangrado del 3.er trimestre sin diagnóstico → primero la ECO, nunca el tacto.")

case(D6, T6 + " caso", "Caso (propia) · Gestante de 34 semanas con preeclampsia en tratamiento, que acude por dolor abdominal brusco e intenso y sangrado vaginal escaso de sangre oscura. Pálida, TA 90/50 mmHg (normal ≈ 120/80), FC 120 lpm (normal 60-100). Útero duro, doloroso, no se relaja. RCTG: bradicardia fetal mantenida a 80 lpm (normal 110-160). ¿Qué es lo más adecuado?",
     ["A) Tacto vaginal para valorar la dilatación y romper la bolsa.", "B) Cesárea urgente (extracción fetal urgente), tratando a la vez el shock.",
      "C) Corticoides para maduración pulmonar y esperar 48 horas.", "D) Ecografía transvaginal para descartar una placenta previa antes de decidir."],
     "B) Cesárea urgente + tratar el shock (abruptio con feto vivo).",
     ["- Preeclampsia + dolor + útero de piedra + sangre oscura + bradicardia + shock = abruptio.",
      "- ❌ A: tacto prohibido; no hay tiempo.", "- ❌ C: feto en bradicardia y madre en shock: no se puede esperar.",
      "- ❌ D: la clínica ya es de abruptio y el feto no puede esperar."])

case(D6, T6 + " caso", "Caso (propia; FALLADA el 8 dic) · Primigesta de 40 semanas, en trabajo de parto con 4 cm de dilatación y bolsa íntegra. La eco del 3.er trimestre informó de placenta de inserción baja. Al hacer una amniotomía sale líquido teñido de sangre roja y el RCTG muestra de inmediato una bradicardia mantenida a 70 lpm (normal 110-160). Madre estable, sin dolor, útero blando. ¿Diagnóstico?",
     ["A) Abruptio placentae.", "B) Placenta previa oclusiva.", "C) Rotura uterina.", "D) Rotura de vasa previa."],
     "D) Rotura de vasa previa.",
     ["- Paso 1: el sangrado aparece JUSTO al romper la bolsa → se han roto vasos que pasaban por las membranas.",
      "- Paso 2: el feto cae en bradicardia de inmediato (pierde su propia sangre) pero la madre está estable, sin dolor y con útero blando.",
      "- Paso 3: eso es vasa previa → cesárea urgente.",
      "- ❌ A (la que marcaste): el abruptio da dolor, útero de piedra, sangre oscura y madre en mal estado; aquí nada de eso.",
      "- ❌ B: la placenta previa sangra por sangre MATERNA y el feto suele estar bien; además, con una oclusiva no llegaría a 4 cm de parto vaginal.",
      "- ❌ C: la rotura uterina necesita cicatriz (es primigesta) y da dolor brusco.",
      "- La «placenta baja» del enunciado es un distractor, pero también un factor de riesgo de vasa previa."],
     pista="Sangra al romper la bolsa + bradicardia + madre bien = vasa previa.")

save('cards_GC_T3T6.json')
print(len(cards))
