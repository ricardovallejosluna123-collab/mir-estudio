# -*- coding: utf-8 -*-
# Tarjetas OR T1 B1-B2 (30 nov). Ojo: los símbolos < y > del audiograma van como &lt; &gt;
D1="MIR::Otorrinolaringologia::(Top 01) T1 Oído::B1 Embriología y anatomía"
D2="MIR::Otorrinolaringologia::(Top 01) T1 Oído::B2 Fisiología, acumetría y audiometría"
D3="MIR::Otorrinolaringologia::(Top 01) T1 Oído::B2b Valores normales (por grupos)"
cards=[]
def card(deck,tag,front,ans,body="",pista=None,det=None,mnemo=None,img=(),conc=(),siglas=()):
    b="<b>Respuesta:</b> <b>%s</b>"%ans
    if body: b+="<br>"+body
    for i in img: b+='<br><img src="%s">'%i
    if pista: b+="<br><br>🔑 <b>Pista del examen:</b> "+pista
    if det: b+="<br>⚡ <b>Detección rápida:</b> "+det
    if mnemo: b+="<br>🧠 <b>Mnemotecnia:</b> "+mnemo
    if conc or siglas:
        b+="<br><br><br><hr><b>📘 Conceptos de esta tarjeta</b><ul>"
        for k,v in conc: b+="<li><b>%s:</b> %s</li>"%(k,v)
        if siglas: b+="<li><b>Siglas:</b> "+"; ".join("<b>%s</b> = %s"%(k,v) for k,v in siglas)+"</li>"
        b+="</ul>"
    for s in (front,b):
        assert "\t" not in s and "\n" not in s
    cards.append((front,b,"OR_T1 "+tag,deck))

VAVO=[("VA","vía aérea: el sonido entra por el aire → CAE → tímpano → huesecillos → cóclea → nervio VIII (mide TODA la cadena)"),
      ("VO","vía ósea: el sonido hace vibrar el hueso del cráneo y llega directo a la cóclea, saltándose CAE, tímpano y huesecillos (mide solo cóclea + nervio)")]
S_VAVO=[("VA","vía aérea"),("VO","vía ósea"),("CAE","conducto auditivo externo")]
S_OD=[("OD","oído derecho"),("OI","oído izquierdo")]
HIPO=("Hipoacusia","pérdida de audición. De TRANSMISIÓN (conducción): falla el oído externo o medio, el sonido no llega bien a la cóclea. De PERCEPCIÓN (neurosensorial): falla la cóclea o el nervio.")

# =================== B1 · EMBRIOLOGÍA Y ANATOMÍA ===================
card(D1,"B1","Embriología del oído: ¿de qué hoja deriva el CAE y de cuáles las 3 capas del tímpano?",
"CAE = ectodermo. Tímpano: externa = ECTODERMO · media = MESODERMO · interna = ENDODERMO.",
"<ul><li><b>CAE</b>: invaginación del ectodermo (piel).</li><li><b>Capa externa</b> del tímpano: epitelio plano (continúa la piel del CAE) → ectodermo.</li><li><b>Capa media</b>: fibrosa → mesodermo.</li><li><b>Capa interna</b>: mucosa, epitelio cúbico (continúa la del oído medio) → endodermo.</li></ul>",
"De fuera hacia dentro, el tímpano va en el mismo orden que las hojas: <b>ecto → meso → endo</b>.",
"Capa externa = piel = ectodermo; capa interna = mucosa = endodermo.",
"«De fuera a dentro: ECTO-MESO-ENDO» (el mismo orden en que las nombras).",
["OR_T1_fig1_timpano.png"],[],[("CAE","conducto auditivo externo")])
card(D1,"B1","¿Por qué el tímpano tiene 3 capas y no 1? (explica de dónde viene cada una)",
"Porque es la PARED entre el CAE (ectodermo) y la caja timpánica (endodermo, 1.ª bolsa faríngea), con mesodermo en medio.",
"<ol><li>Por fuera lo tapiza la piel del CAE → <b>ectodermo</b>.</li><li>Por dentro lo tapiza la mucosa del oído medio, que viene de la <b>1.ª bolsa faríngea</b> → <b>endodermo</b>.</li><li>Entre ambas queda una lámina de <b>mesodermo</b> (capa fibrosa).</li></ol>",
"Si la pregunta pide «origen de la capa interna del tímpano» → <b>endodermo</b>.",None,None,[],[],[("CAE","conducto auditivo externo")])
card(D1,"B1","Embriología del oído MEDIO: ¿de dónde deriva la caja y de dónde la cadena de huesecillos y sus músculos?",
"Caja = ENDODERMO de la 1.ª bolsa faríngea. Huesecillos y músculos = MESODERMO del 1.er y 2.º arcos branquiales (MIR).",
"<ul><li>1.er arco → martillo, yunque, músculo tensor del tímpano.</li><li>2.º arco → estribo, músculo del estribo.</li></ul>",
"Pregunta MIR: «la cadena osicular deriva del mesodermo de los arcos», NO del endodermo como el resto del oído medio.",
"Oído medio = endodermo, EXCEPTO huesecillos y músculos = mesodermo.",None,[],[],[])
card(D1,"B1","Embriología del oído INTERNO: ¿de qué deriva el laberinto membranoso y de qué el óseo?",
"Membranoso (y estructuras neurosensoriales) = ECTODERMO. Óseo = MESODERMO.",
"El laberinto membranoso (con las células sensoriales) va dentro del óseo, que es su «caja» de hueso.",
None,"Oído interno: lo sensorial = ectodermo; el hueso = mesodermo.","«El hueso (óseo) siempre es Mesodermo».",[],[],[])
card(D1,"B1","1.er arco branquial: ¿qué estructuras origina y qué par craneal lo inerva?",
"Martillo, yunque, tensor del tímpano, periestafilino externo (tensor del velo del paladar) y músculos masticatorios → V par (trigémino).",
"Todo lo del 1.er arco «mastica»: lo inerva el <b>V</b>, el nervio de la masticación.",
"1.er arco = V; 2.º arco = VII.",None,"«1.º = Martillo y yunque + Masticar = V»",[],[],[])
card(D1,"B1","2.º arco branquial: ¿qué estructuras origina y qué par craneal lo inerva?",
"Estribo, apófisis estiloides, astas MENORES del hioides, músculo del estribo, músculo auricular y músculos de la expresión facial → VII par (facial).",
"El 2.º arco hace la «cara»: la mímica facial, por eso lo inerva el <b>facial</b>.",
"Estribo y músculo del estribo = 2.º arco = VII (por eso la parálisis facial puede dar hiperacusia: falla el músculo del estribo).",
None,"«2.º = eStribo, eStiloides, astas menores + cara = VII»",[],[],[])
card(D1,"B1","3.er, 4.º y 6.º arcos branquiales: ¿qué originan y qué nervios los inervan?",
"3.º: cuerpo y astas MAYORES del hioides, estilofaríngeo, constrictor faríngeo superior → IX. 4.º y 6.º: cartílagos y músculos laríngeos y faríngeos → X (laríngeo superior el 4.º; recurrente el 6.º).",
"",None,None,"Arcos 1-2-3-4/6 → pares V-VII-IX-X (van subiendo).",[],[],[])
card(D1,"B1","Inervación SENSITIVA del CAE: ¿qué pares craneales? ¿Qué nervio media el reflejo de la tos al tocar el oído?",
"V, VII y X (NO el VIII). El X a través del nervio de ARNOLD, que media el reflejo tusígeno.",
"<ul><li><b>V</b>: rama auriculotemporal.</li><li><b>VII</b>: ramo sensitivo (zona de Ramsay Hunt: por eso ahí salen las vesículas).</li><li><b>X</b>: nervio de Arnold → al meter el hisopo el paciente tose.</li></ul>❌ <b>El VIII es solo sensorial especial</b> (audición y equilibrio): no da sensibilidad a la piel.",
"Toser al limpiar el oído = <b>nervio de Arnold (X)</b>.",
"Tos al explorar el CAE = Arnold = X.",None,[],[("Nervio VIII","estatoacústico o vestibulococlear: lleva la audición y el equilibrio, no el tacto ni el dolor.")],[("CAE","conducto auditivo externo")])
card(D1,"B1","Inervación del PABELLÓN auricular: ¿sensitiva y motora?",
"Sensitiva: plexo cervical superficial + V (auriculotemporal) + VII (nervio de Wrisberg, área de Ramsay Hunt). Motora: VII (facial).",
"",
"El área de <b>Ramsay Hunt</b> (concha y CAE) la inerva el VII → en el herpes zóster del facial salen ahí las vesículas.",None,None,[],[],[])
card(D1,"B1","Anatomía del CAE: ¿qué parte es ósea, cuál cartilaginosa, dónde están las glándulas ceruminosas y qué función tiene?",
"2/3 internos ÓSEOS; 1/3 externo CARTILAGINOSO, donde están las glándulas ceruminosas. Funciona como RESONADOR (amplifica 10-15 dB).",
"",None,"Glándulas ceruminosas = solo en el tercio externo cartilaginoso.",None,[],[],[("CAE","conducto auditivo externo")])
card(D1,"B1","Membrana timpánica: diferencias entre pars TENSA y pars FLÁCCIDA (Shrapnell). ¿Cuál origina los colesteatomas y por qué?",
"Pars tensa: 3 capas y triángulo luminoso. Pars fláccida (Shrapnell): SIN capa fibrosa → se retrae fácilmente → principal origen de los COLESTEATOMAS (ático/epitímpano).",
"<ul><li><b>Pars tensa</b>: externa (epitelio plano poliestratificado), media (fibrosa), interna (epitelio cúbico). Tiene el <b>triángulo luminoso</b>, que <b>desaparece en las retracciones</b>.</li><li><b>Pars fláccida</b>: le falta la capa fibrosa → más débil → se hunde hacia el oído medio. Corresponde al <b>ático o epitímpano</b>.</li></ul>",
"Colesteatoma = pars fláccida = ático. Triángulo luminoso ausente = tímpano retraído.",
"Retracción en el ático (Shrapnell) → pensar en colesteatoma.","«Shrapnell = Sin capa fibrosa»",
["OR_T1_fig1_timpano.png"],[("Colesteatoma","bolsa de piel (epitelio) dentro del oído medio que crece y destruye hueso.")],[])
card(D1,"B1","Cadena osicular: ¿qué parte de cada huesecillo se une al tímpano, cuál une yunque y estribo, y cuál se apoya en la ventana oval?",
"Mango del MARTILLO → tímpano · apófisis LENTICULAR del yunque → estribo · PLATINA del estribo → ventana oval.",
"<ul><li><b>Martillo</b>: mango (unido al tímpano; ahí se inserta el músculo del martillo), cuello, apófisis larga y corta, cabeza (con el yunque).</li><li><b>Yunque</b>: cuerpo, rama corta, rama larga que acaba en la apófisis lenticular.</li><li><b>Estribo</b>: cabeza (músculo del estribo), cruras anterior y posterior, <b>platina</b> en la ventana oval.</li></ul>",
"La otosclerosis fija la <b>platina del estribo</b> en la ventana oval.",None,None,["OR_T1_fig2_oido_medio.png"],[],[])
card(D1,"B1","Trompa de Eustaquio: función, qué parte es ósea/cartilaginosa y qué músculos la abren.",
"Iguala la presión del oído medio con la exterior. 1/3 posterolateral ÓSEO; 2/3 anteromediales CARTILAGINOSOS. La abren el tensor y el elevador del velo del paladar (al masticar y bostezar).",
"La mastoides comunica con la caja timpánica por el <b>additus ad antrum</b>.",
"Bostezar o masticar abre la trompa (músculos periestafilinos).",None,"Trompa: «1/3 hueso pegado al oído, 2/3 cartílago hacia la nariz».",[],[],[])
card(D1,"B1","Cóclea: ¿cuántas vueltas tiene, dónde está la 1.ª neurona auditiva y cuáles son sus 3 rampas (líquido y ventana de cada una)?",
"2,5 vueltas alrededor del modiolo; 1.ª neurona en el GANGLIO ESPIRAL (en el eje). Rampas: VESTIBULAR (perilinfa, ventana oval) · MEDIA o conducto coclear (endolinfa, órgano de Corti) · TIMPÁNICA (perilinfa, ventana redonda).",
"<ul><li>La vestibular y la timpánica se comunican en la punta por el <b>helicotrema</b>.</li><li><b>Membrana de Reissner</b>: separa la vestibular de la media.</li><li><b>Membrana basilar</b>: separa la timpánica de la media.</li><li>En el órgano de Corti, las <b>células ciliadas internas</b> son los auténticos receptores.</li></ul>",
"Ventana OVAL = estribo = rampa VESTIBULAR. Ventana REDONDA = rampa TIMPÁNICA.",None,"«Oval → Vestibular (las dos con V)»; «Redonda → timpánica».",
["OR_T1_fig3_coclea_corte.png","OR_T1_fig4_oido_interno.png"],[("Modiolo","eje óseo central del caracol.")],[])
card(D1,"B1","Laberinto posterior (vestibular): ¿qué estructuras lo forman y dónde está la 1.ª neurona vestibular?",
"Vestíbulo (SÁCULO y UTRÍCULO) + 3 conductos semicirculares (salen del utrículo). 1.ª neurona en el ganglio de SCARPA.",
"Llegan a Scarpa las fibras de las <b>máculas</b> (sáculo y utrículo) y de las <b>crestas ampulares</b> (conductos semicirculares).",
None,"Audición → ganglio ESPIRAL; equilibrio → ganglio de SCARPA.","«Scarpa = equilibrio (como escalar: hay que tener equilibrio)».",[],[],[])
card(D1,"B1","Líquidos del oído interno (MIR): perilinfa vs endolinfa (a qué se parecen, ion principal, dónde están, dónde se producen o entran y dónde se reabsorben).",
"PERILINFA: como el LCR/extracelular, rica en SODIO; rampas vestibular y timpánica; entra por el acueducto coclear. ENDOLINFA: como el intracelular, rica en POTASIO; dentro del laberinto membranoso; se produce en la estría vascular y se reabsorbe en el saco endolinfático.",
"<ul><li><b>Perilinfa</b>: también entre laberinto óseo y membranoso; viene del espacio subaracnoideo por el <b>acueducto coclear</b> (conducto perilinfático) a la rampa timpánica.</li><li><b>Endolinfa</b>: baña conducto coclear, utrículo, sáculo y conductos semicirculares; se sintetiza en <b>estría vascular, sáculo y utrículo</b>; sale por el <b>conducto endolinfático</b> (dentro del acueducto del vestíbulo) al <b>saco endolinfático</b> (espacio extradural de la fosa posterior).</li><li><b>Cortilinfa</b> (dentro del órgano de Corti): parecida a la perilinfa.</li></ul>",
"Endolinfa = POTASIO (como dentro de una célula). Exceso de endolinfa = hidrops = Ménière.",
"Rica en K = endolinfa; rica en Na = perilinfa.","«ENDOlinfa = DENTRO de la célula = K» · «PERIlinfa = PERIférico, fuera de la célula = Na».",
[],[],[("LCR","líquido cefalorraquídeo"),("K","potasio"),("Na","sodio")])
card(D1,"B1 caso","Al limpiar con un hisopo el CAE de un paciente, este tose. ¿Qué estructura explica el reflejo?<br>A) Rama auriculotemporal del V<br>B) Nervio de Arnold (X)<br>C) Nervio VIII<br>D) Nervio de Wrisberg (VII)",
"B) Nervio de Arnold, rama auricular del X.",
"El X da sensibilidad a parte del CAE por el nervio de Arnold y, al estimularlo, desencadena el reflejo tusígeno. El VIII (C) no da sensibilidad cutánea; A y D dan sensibilidad pero no provocan tos.",
"Tos al tocar el oído = Arnold.",None,None,[],[],[("CAE","conducto auditivo externo")])
card(D1,"B1 caso","En la otoscopia de un paciente con otitis crónica se ve una retracción en la zona superior del tímpano (ático). ¿Qué parte del tímpano es y qué complicación típica origina?<br>A) Pars tensa; perforación central<br>B) Pars fláccida (Shrapnell); colesteatoma<br>C) Pars tensa; otosclerosis<br>D) Pars fláccida; otitis externa maligna",
"B) Pars fláccida (Shrapnell) → colesteatoma.",
"La pars fláccida no tiene capa fibrosa, se retrae hacia el ático y forma bolsas de piel que crecen: el colesteatoma.",
"Ático + retracción = colesteatoma.",None,None,["OR_T1_fig1_timpano.png"],[],[])

# =================== B2 · FISIOLOGÍA, ACUMETRÍA, AUDIOMETRÍA ===================
card(D2,"B2","Equilibrio: ¿qué estructura detecta las aceleraciones LINEALES y cuál las ANGULARES?",
"Lineales → MÁCULAS del sáculo y utrículo (MIR). Angulares → CRESTAS AMPULARES de los conductos semicirculares.",
"En las angulares se mueve la endolinfa y dobla los estereocilios: se <b>estimula un conducto</b> y se <b>inhibe el contralateral</b>.",
"Ascensor / frenar el coche (lineal) = máculas. Girar la cabeza (angular) = conductos semicirculares.",
None,"«Lineal = Línea recta = máculas (sáculo/utrículo)»; «Angular = Girar = conductos semicirculares».",[],[],[])
card(D2,"B2","Vía vestibular: 1.ª neurona, qué lleva el nervio vestibular superior y el inferior, 2.ª neurona y conexiones.",
"1.ª: ganglio de Scarpa. N. vestibular SUPERIOR: utrículo + conductos superior y lateral. N. vestibular INFERIOR: sáculo + conducto posterior. 2.ª: núcleos vestibulares del tronco.",
"Conexiones: núcleos oculomotores (por eso el vértigo da nistagmo), vía espinal, X par (náuseas, vómitos), propiocepción cervical y cerebelo.",
None,None,"«Superior = Utrículo + Superior + lateral; Inferior = Sáculo + posterior».",[],[],[])
card(D2,"B2","¿Cuánto amplifican el CAE y el oído medio? ¿Qué tipo de hipoacusia aparece si fallan y cuál si falla el oído interno?",
"CAE +10-15 dB (en 2000-3000 Hz); oído medio +30 dB. Si fallan OE u OM → hipoacusia de TRANSMISIÓN. Si falla el OI → hipoacusia NEUROSENSORIAL (percepción).",
"",None,None,None,[],[HIPO],[("CAE","conducto auditivo externo"),("OE / OM / OI","oído externo / medio / interno"),("dB","decibelios")])
card(D2,"B2","Tonotopia coclear: ¿en qué parte de la cóclea se captan los agudos y en cuál los graves?",
"AGUDOS → BASE de la cóclea. GRAVES → ÁPEX (cerca del helicotrema).",
"Por eso el ruido y la edad (que dañan primero la base) afectan antes a los agudos.",
"Presbiacusia y trauma acústico = caída en AGUDOS.",None,"«Los agudos se quedan en la entrada (base); los graves llegan hasta el final (ápex)».",[],[],[])
card(D2,"B2","Vía auditiva: estaciones desde la 1.ª neurona hasta la corteza.",
"Ganglio ESPIRAL (1.ª) → nervio VIII → núcleo COCLEAR del tronco (2.ª) → la mayoría CRUZA al lado contrario → cuerpo GENICULADO MEDIAL → corteza temporal, áreas 41 y 42.",
"",None,"Audición = geniculado MEDIAL; visión = geniculado LATERAL.","«MEDIAL = Música (oído)»; «Lateral = Luz (vista)».",[],[],[])
card(D2,"B2","¿Qué es el decibelio (dB) (MIR)? ¿Rango de frecuencias audibles y frecuencias conversacionales?",
"dB = 10 × LOGARITMO decimal de la relación entre dos intensidades. Oímos 20-20 000 Hz; conversacionales 500, 1000 y 2000 Hz.",
"En clínica se usan 250-8000 Hz. Umbral normal 0-30 dB.",None,None,None,[],[],[("Hz","hercios (frecuencia: grave/agudo)"),("dB","decibelios (intensidad: fuerte/suave)")])
card(D2,"B2","¿Qué es la VÍA AÉREA (VA) y la VÍA ÓSEA (VO), y qué parte del oído mide cada una?",
"VA: el sonido viaja por el aire (CAE → tímpano → huesecillos → cóclea → nervio) y mide TODA la cadena. VO: el sonido hace vibrar el hueso del cráneo y llega DIRECTO a la cóclea, por lo que mide solo CÓCLEA + NERVIO.",
"<ul><li><b>VA mala + VO buena</b> → el fallo está ANTES de la cóclea → <b>transmisión</b>.</li><li><b>VA mala + VO mala</b> → el fallo está en la cóclea o el nervio → <b>percepción</b>.</li></ul>",
"Esta comparación es la base de TODA la acumetría y la audiometría.",
"VO normal + VA caída = transmisión.",None,["OR_T1_esquema_acumetria_VA_VO.png"],VAVO+[HIPO],S_VAVO)
card(D2,"B2","Hipoacusia de TRANSMISIÓN vs de PERCEPCIÓN: ¿dónde está la lesión en cada una? Da 3-4 ejemplos de cada.",
"Transmisión: oído EXTERNO o MEDIO (antes de la cóclea): tapón, otitis, perforación, otosclerosis. Percepción (neurosensorial): CÓCLEA o NERVIO: súbita, presbiacusia, trauma acústico, neurinoma, Ménière.",
"",
"Primero clasifica: ¿la lesión tapa el camino del aire (transmisión) o daña el «micrófono» (cóclea) o el «cable» (nervio) (percepción)?",
"Tumor del VIII (neurinoma) = percepción, aunque esté «en el oído».",None,[],[HIPO],[])
card(D2,"B2","Prueba de RINNE: ¿cómo se hace, qué significa positivo y qué significa negativo?",
"Compara VA y VO en UN oído. Rinne + = oye mejor por AIRE (lo NORMAL; también en la percepción). Rinne − = oye mejor por HUESO → el camino del aire está bloqueado → TRANSMISIÓN (MIR).",
"<ol><li>Diapasón vibrando apoyado en la <b>mastoides</b> (VO).</li><li>Luego delante del <b>CAE</b> (VA).</li><li>«¿Dónde lo oyes más fuerte?»</li></ol>Normal: gana el aire porque el CAE y el oído medio amplifican.<br>⚠️ <b>Rinne + NO significa oído sano</b>: en la percepción la cóclea oye peor por los dos caminos POR IGUAL, así que el aire sigue ganando.",
"El Rinne solo responde: <b>¿está bloqueado el camino del aire?</b> Sí → −; No → +.",
"Rinne − = transmisión (salvo cofosis).",None,[],VAVO,S_VAVO)
card(D2,"B2","Rinne FALSAMENTE negativo: ¿cuándo ocurre, por qué y cómo lo distingues con el Weber?",
"En la COFOSIS (sordera total de un oído). El hueso lleva la vibración al oído SANO, que la oye. Se distingue porque el WEBER va al SANO (en una transmisión real iría al enfermo).",
"<ol><li>Delante del oído muerto → la cóclea muerta no oye nada.</li><li>En la mastoides del oído muerto → la vibración cruza el cráneo y la oye la cóclea contraria (sana).</li><li>El paciente dice «lo oigo por el hueso» → parece Rinne −.</li></ol>",
"<b>Rinne − + Weber al SANO = cofosis</b> (neurosensorial), no transmisión. Ante la duda, <b>manda el Weber</b>.",
"Rinne − con Weber al oído contrario = cofosis.",None,[],[("Cofosis","pérdida auditiva neurosensorial total (profunda) de un oído.")],S_VAVO)
card(D2,"B2","Prueba de WEBER: ¿cómo se hace, qué es «lateralizar» y hacia dónde va en la transmisión y en la percepción?",
"Diapasón en el CENTRO de la frente; compara la VO de los dos oídos (más sensible que el Rinne). Lateralizar = oírlo más hacia un lado. Transmisión → al oído ENFERMO (mismo lado). Percepción → al oído SANO (lado contrario).",
"<ul><li><b>Centrado</b>: normal o hipoacusia simétrica.</li><li><b>Transmisión</b>: el oído tapado no deja entrar el ruido ambiente y el sonido del hueso «retumba» dentro → se oye en el ENFERMO. 🧪 Tápate un oído y tararea «mmm»: lo oyes en el tapado.</li><li><b>Percepción</b>: la cóclea dañada no oye → solo lo capta la sana.</li></ul>⚠️ «Sano» NO es siempre «lado contrario a la lesión» de forma automática: solo en la percepción.",
"Weber al enfermo = transmisión; Weber al sano = percepción.",
"Weber hacia el oído que el paciente dice que oye PEOR = transmisión.","<b>T-T-T</b>: Transmisión = Tapón → el Weber se va al Tapado.",["OR_T1_fig5_acumetria.png"],VAVO,S_VAVO)
card(D2,"B2","Prueba de SCHWABACH: ¿qué compara y qué significa alargado y acortado?",
"Compara la VO del paciente con la del explorador. ALARGADO = transmisión; ACORTADO = percepción.",
"En la transmisión el oído «tapado» oye más tiempo por hueso; en la percepción la cóclea dañada lo oye menos tiempo.",
None,None,"«Transmisión = Tapón = Tarda más (alargado)».",[],[],S_VAVO)
card(D2,"B2","Tabla resumen de acumetría (MIR 26, 8): Rinne, Weber y Schwabach en transmisión, percepción y normalidad.",
"Transmisión: Rinne −, Weber al ENFERMO, Schwabach alargado. Percepción: Rinne +, Weber al SANO, Schwabach acortado. Normal: Rinne +, Weber centrado, Schwabach igual.",
"OJO: en la <b>cofosis unilateral</b> puede salir Rinne − (falso) con Weber al sano.",
"Manda el Weber.",None,None,["OR_T1_tabla1_acumetria.png"],[],[])
card(D2,"B2","Detección rápida de acumetría en un caso clínico: ¿por qué prueba empiezas y cómo decides?",
"Paso 1: mira el WEBER. Al enfermo → transmisión (Rinne del enfermo −). Al sano → percepción (Rinne +; si sale Rinne − → cofosis). Centrado → normal o simétrica.",
"",
"Rinne − con Weber al SANO = cofosis, no transmisión.",
"Weber → enfermo = transmisión; Weber → sano = percepción.","T-T-T: Transmisión = Tapón = Tapado.",["OR_T1_esquema_acumetria_VA_VO.png"],[],S_VAVO)
card(D2,"B2","Audiometría tonal liminar: ¿qué aporta frente a la acumetría y cómo se ven la normalidad, la percepción y la transmisión?",
"Da el GRADO (dB por frecuencia) y el TIPO. Normal: ambas vías 0-30 dB y juntas. Percepción: VA y VO caídas y JUNTAS (más en AGUDOS, salvo Ménière: GRAVES). Transmisión: VO normal y VA caída con GAP > 20 dB (más en GRAVES).",
"VO = vibrador en la mastoides; VA = auriculares. En el gráfico la VO se dibuja por encima de la VA.",
"La única neurosensorial que afecta a los <b>graves</b> es el <b>Ménière</b>.",
"Dos líneas juntas y caídas = percepción; separadas (gap) = transmisión; caídas y separadas = mixta.",None,[],VAVO,S_VAVO+[("dB","decibelios")])
card(D2,"B2","Cómo leer un audiograma: ¿qué hay en cada eje y qué símbolo es la VA y la VO de cada oído?",
"Eje X: frecuencia (graves a la izquierda, agudos a la derecha). Eje Y: dB (más ABAJO = oye PEOR). VA: O = derecho, X = izquierdo. VO: &lt; = derecho, &gt; = izquierdo ([ y ] si está enmascarada).",
"",
None,None,"«En el aire hay OXígeno» (O y X = vía aérea). «O se parece a la D de Derecha». Vía ósea: una carita con orejas: la oreja &lt; es del oído derecho y la &gt; del izquierdo.",["OR_T1_mnemo_OXigeno.png"],[],S_VAVO+[("dB","decibelios")])
card(D2,"B2","¿Qué es el GAP en un audiograma y qué valor indica transmisión?",
"Es la SEPARACIÓN en dB entre la línea de la VO y la de la VA. Normal &lt; 20 dB (líneas juntas). GAP &gt; 20 dB = hipoacusia de TRANSMISIÓN.",
"Ejemplo: VO en 20 dB y VA en 60 dB → gap de 40 dB → transmisión.",
"«Gap» = «hueco» en inglés.",None,None,[],VAVO,S_VAVO)
card(D2,"B2","Lee esta audiometría: ¿de qué oído es, qué símbolos ves y cuál es el diagnóstico?<br><img src=\"OR_T1_fig6_normoacusia_sinpie.png\">",
"Oído DERECHO (O = VA derecha; &lt; = VO derecha), ambas entre 0-30 dB y juntas → NORMOACUSIA.",
"",None,None,None,[],[],S_VAVO)
card(D2,"B2","Lee esta audiometría: ¿de qué oído es, qué símbolo es la VA y cuál la VO, cuánto mide el gap y qué tipo de hipoacusia es?<br><img src=\"OR_T1_fig7_transmision_sinpie.png\">",
"Oído IZQUIERDO: X = VA izquierda (30-45 dB en graves) y &gt; = VO izquierda (5-10 dB). GAP ≈ 25-30 dB en graves (&gt; 20) → hipoacusia de TRANSMISIÓN del OI.",
"Además afecta más a los graves y mejora hacia los agudos, lo típico de la transmisión.",
None,"VO normal + VA caída + gap &gt; 20 = transmisión.",None,[],[],S_VAVO+S_OD)

# ---- valores normales por grupos (D3) ----
card(D3,"B2 valores","Valores normales · GRUPO 1 · AUDIOGRAMA: umbral de la VA, de la VO y gap normal.",
"VA 0-30 dB · VO 0-30 dB · gap VA-VO &lt; 20 dB.",
"&gt; 30 dB = hipoacusia. Gap &gt; 20 dB = transmisión.",None,None,None,[],[],S_VAVO+[("dB","decibelios")])
card(D3,"B2 valores","Valores normales · GRUPO 2 · ACUMETRÍA: resultado normal del Rinne y del Weber.",
"Rinne + (oye mejor por aire) · Weber centrado.",
"Rinne − = transmisión (salvo cofosis). Weber lateralizado = hipoacusia de un lado.",None,None,None,[],[],[])
card(D3,"B2 valores","Valores normales · GRUPO 3 · IMPEDANCIOMETRÍA: timpanometría y reflejo estapedial normales.",
"Timpanometría: PICO en 0 daPa · reflejo estapedial PRESENTE.",
"Curva plana = líquido en el oído medio (otitis serosa). Reflejo ausente = p. ej., estribo fijado (otosclerosis).",None,None,None,[],[],[("daPa","decapascales (unidad de presión)")])
card(D3,"B2 valores","Valores normales · GRUPO 4 · LOGOAUDIOMETRÍA: ¿cómo es la curva normal y qué indican sus alteraciones?",
"La curva LLEGA al 100 % de palabras entendidas.",
"Desplazada a la derecha pero llega al 100 % = transmisión. No llega al 100 % = percepción.",None,None,None,[],[("Logoaudiometría","audiometría verbal: % de palabras que entiende según la intensidad.")],[])
card(D3,"B2 valores","Valores normales · GRUPO 5 · FISIOLOGÍA: amplificación del CAE y del oído medio, frecuencias conversacionales y rango audible.",
"CAE +10-15 dB (2000-3000 Hz) · oído medio +30 dB · conversacionales 500-1000-2000 Hz · rango 20-20 000 Hz.",
"",None,None,None,[],[],[("CAE","conducto auditivo externo")])
card(D3,"B2 valores","Valores · GRUPO 6 · HIPOACUSIA SÚBITA: ¿cómo se define?",
"Pérdida NEUROSENSORIAL ≥ 30 dB en 3 frecuencias CONSECUTIVAS en &lt; 3 días.",
"Manejo: audiometría urgente + corticoides precoces (sistémicos y/o intratimpánicos). RM no urgente para descartar neurinoma.",None,None,"«3-3-30»: 3 frecuencias, 3 días, 30 dB.",[],[],[])

# ---- casos (D2) ----
card(D2,"B2 caso MIR","Audiometría normal en el OI; la del OD es esta. ¿Cómo será la acumetría con un diapasón de 512 Hz?<br><img src=\"OR_T1_MIR2026_img8.png\"><br>A) Rinne (+) OD y Weber al OD<br>B) Rinne (–) OD y Weber al OI<br>C) Rinne (+) OD y Weber al OI<br>D) Rinne (–) OD y Weber al OD",
"D) Rinne (–) en OD y Weber al OD.",
"<ol><li><b>&lt;</b> = VO del OD en 0-15 dB → normal (la cóclea funciona).</li><li><b>O</b> = VA del OD en 35-50 dB → caída.</li><li>Gap ≈ 35 dB (&gt; 20) → <b>transmisión del OD</b>.</li><li>Oye mejor por hueso → <b>Rinne −</b>; transmisión → <b>Weber al enfermo (OD)</b>.</li></ol>A: Rinne + no encaja con transmisión. B: Weber al OI sería percepción. C: es el patrón de percepción del OD.",
"Audiograma con VO arriba y VA abajo = transmisión = Rinne − y Weber al mismo lado.",None,None,["OR_T1_MIR2026_img8_anotada.png"],[],S_VAVO+S_OD)
card(D2,"B2 caso MIR","¿Qué resultado ofrecería la acumetría con un diapasón de 500 Hz en una sordera brusca idiopática del oído derecho?<br>A) Rinne (+) OD y Weber hacia el OI<br>B) Rinne (–) OD y Weber hacia el OI<br>C) Rinne (+) OI y Weber hacia el OD<br>D) Rinne (–) OI y Weber hacia el OD",
"A) Rinne (+) del OD y Weber hacia el OI.",
"<ol><li>Sordera brusca (súbita) = daño de la <b>cóclea</b> → percepción.</li><li>VA y VO bajan por igual → se mantiene VA &gt; VO → <b>Rinne +</b>.</li><li>Percepción → Weber al <b>sano (OI)</b>.</li></ol>B: Rinne − sería transmisión. C y D: Weber al OD (enfermo) sería transmisión.",
"Sordera súbita = Rinne + y Weber al sano.",None,None,[],[],S_OD)
card(D2,"B2 caso MIR","Mujer de 54 años con hipoacusia derecha brusca de horas, tras un cuadro viral. Sin vértigo, taponamiento, acúfeno, dolor ni parálisis facial. Otoscopia normal. Rinne + bilateral y Weber a la izquierda. ¿Sospecha y manejo?<br>A) Hipoacusia súbita; TC craneal urgente<br>B) Hipoacusia de conducción por otitis serosa; lavados y corticoides nasales<br>C) Hipoacusia súbita; audiometría tonal urgente y corticoides sistémicos y/o intratimpánicos<br>D) Ramsay Hunt; corticoides + valaciclovir",
"C) Hipoacusia súbita: audiometría urgente + corticoides.",
"<ol><li>«Rinne + bilateral» = en los DOS oídos el aire pasa bien (lo bilateral es la prueba, no la hipoacusia, que es solo derecha).</li><li>Weber al izquierdo (sano) → percepción del OD.</li><li>Brusca + viral + otoscopia normal → <b>súbita</b> (≥ 30 dB en 3 frecuencias seguidas en &lt; 3 días).</li></ol>B: la serosa es transmisión (Rinne −, Weber al OD) con otoscopia alterada. A: la TC no es la prueba; luego RM no urgente para descartar neurinoma. D: Ramsay Hunt da dolor, vesículas y parálisis facial.",
"Súbita → corticoides precoces + audiometría urgente.","Hipoacusia brusca unilateral + otoscopia normal + Weber al sano = súbita.",None,[],[],S_OD+[("TC","tomografía computarizada"),("RM","resonancia magnética")])
card(D2,"B2 caso MIR imagen","Mujer de 62 años; la familia dice que no oye bien. Otoscopia normal. Pruebas de la imagen (tonal, timpanometría, reflejo estapedial y verbal). ¿Diagnóstico?<br><img src=\"OR_T1_MIR2019_img31.png\"><br>A) Otitis serosa bilateral<br>B) Presbiacusia<br>C) Otosclerosis bilateral<br>D) Hipoacusia mixta de causa neurológica",
"C) Otosclerosis bilateral.",
"<ol><li><b>Tonal</b>: VO ([ ]) casi normal y VA (O / X□) en 50-60 dB, en ambos → gap → <b>transmisión bilateral</b>. Caída de la VO en 2000 Hz = <b>muesca de Carhart</b> (típica de otosclerosis).</li><li><b>Timpanometría</b>: pico en 0 → oído medio con aire, sin líquido (descarta serosa).</li><li><b>Reflejo estapedial</b>: líneas planas = AUSENTE → estribo fijado.</li><li><b>Logoaudiometría</b>: curva roja desplazada que llega al 100 % → transmisión.</li></ol>A: la serosa da otoscopia alterada y curva plana. B: presbiacusia = percepción (vías juntas, agudos). D: en la mixta la VO también estaría caída.",
"Transmisión + tímpano normal + reflejo ausente + mujer = <b>otosclerosis</b>.",
"Mujer + hipoacusia de transmisión progresiva + otoscopia normal = otosclerosis.",None,["OR_T1_MIR2019_img31_anotada.png"],[("Otosclerosis","hueso nuevo alrededor del estribo que fija la platina en la ventana oval: el sonido no pasa (transmisión).")],S_VAVO)
card(D2,"B2 caso","Varón de 30 años con un tapón de cerumen que ocluye por completo el oído izquierdo. ¿Qué acumetría esperas?<br>A) Rinne (+) OI y Weber al OD<br>B) Rinne (–) OI y Weber al OI<br>C) Rinne (–) OI y Weber al OD<br>D) Rinne (+) bilateral y Weber centrado",
"B) Rinne (–) en el OI y Weber al OI.",
"El tapón bloquea el CAE → el aire no pasa y la cóclea (sana) oye mejor por hueso → <b>Rinne −</b>. Es transmisión → el Weber se va al <b>ENFERMO</b> (mismo lado: OI). La regla del «lado contrario» es solo para la percepción.",
"T-T-T: Tapón → Weber al Tapado.",None,None,[],[],S_OD+[("CAE","conducto auditivo externo")])
card(D2,"B2 caso","Paciente con cofosis del OD tras una laberintitis; el Rinne del OD sale negativo. ¿Qué esperas en el Weber y cómo lo interpretas?<br>A) Weber al OD: transmisión<br>B) Weber al OI: falso Rinne negativo, lesión neurosensorial<br>C) Weber centrado: hipoacusia simétrica<br>D) Weber al OD: falso Rinne negativo",
"B) Weber al OI: falso Rinne negativo; lesión neurosensorial.",
"La cóclea derecha está muerta: delante del oído no oye nada, pero en la mastoide derecha la vibración cruza el cráneo y la oye la cóclea izquierda → parece Rinne −. El Weber va al <b>sano (OI)</b> → neurosensorial.",
"Rinne − + Weber al sano = cofosis.",None,None,[],[("Cofosis","sordera total de un oído.")],S_OD)
card(D2,"B2 caso","Otitis media aguda del oído derecho: ¿cómo salen el Rinne del OD y el Weber?<br>A) Rinne + OD, Weber al OI<br>B) Rinne − OD, Weber al OD<br>C) Rinne − OD, Weber al OI<br>D) Rinne + OD, Weber centrado",
"B) Rinne − en el OD y Weber al OD.",
"El pus en el oído medio bloquea la transmisión → oye mejor por hueso (Rinne −) → transmisión → Weber al enfermo (OD).",
"Otitis / tapón / perforación = transmisión = Rinne − y Weber al mismo lado.",None,None,[],[],S_OD)
card(D2,"B2 caso","Neurinoma del acústico IZQUIERDO (tumor del nervio VIII): ¿cómo salen el Rinne del OI y el Weber?<br>A) Rinne − OI, Weber al OI<br>B) Rinne + OI, Weber al OD<br>C) Rinne − OI, Weber al OD<br>D) Rinne + OI, Weber al OI",
"B) Rinne + en el OI y Weber al OD.",
"<ol><li>El neurinoma daña el <b>nervio</b> → <b>percepción</b> (el nervio es parte del camino de la VO).</li><li>¿Algo tapa el camino del aire (CAE, tímpano, huesecillos)? NO → <b>Rinne +</b>.</li><li>El nervio izquierdo no transmite → lo capta el lado bueno → <b>Weber al OD</b>.</li></ol>Error típico: aplicar el patrón de transmisión (A) por estar «en el oído».",
"Neurinoma = percepción = Rinne + y Weber al sano.","Hipoacusia unilateral progresiva + Weber al sano + acúfeno → descartar neurinoma (RM con contraste).",None,[],[],S_OD+S_VAVO)

out=open("anki_OR_T1_Top01_Oido_B1_B2_MIR.txt","w",encoding="utf-8")
out.write("#separator:tab\n#html:true\n#notetype:Basic\n#deck column:4\n#tags column:3\n")
for c in cards: out.write("\t".join(c)+"\n")
out.close()
import collections
print(len(cards), collections.Counter(c[3].split('::')[-1] for c in cards))
