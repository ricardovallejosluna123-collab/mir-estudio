# -*- coding: utf-8 -*-
# CD T3 B3 (5 dic): antiarrítmicos (v2, habilidad actualizada). Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.CD)
lib2.AUTO.update({"BB": "betabloqueante(s)", "CA": "calcioantagonista(s)", "FC": "frecuencia cardiaca", "PA": "presión arterial",
                  "AV": "auriculoventricular", "NAV": "nodo auriculoventricular", "FA": "fibrilación auricular",
                  "TV": "taquicardia ventricular", "FV": "fibrilación ventricular", "WPW": "síndrome de Wolff-Parkinson-White (vía accesoria)",
                  "SNC": "sistema nervioso central", "TSH": "hormona estimulante del tiroides", "CVE": "cardioversión eléctrica",
                  "ANA": "anticuerpos antinucleares", "NYHA": "clase funcional de la IC (I-IV)", "i.v.": "intravenosa", "QT": "intervalo QT del ECG",
                  "LES": "lupus eritematoso sistémico"})
D = "MIR::Cardiologia::(Top 10) T3 Farmacos en Cardiologia::B3 Antiarritmicos"
T = "CD_T3 B3"
VN = "Valores normales: QT corregido < 440 ms (varón) / < 460 ms (mujer), > 500 ms = riesgo alto de torsades · PR 0,12-0,20 s · QRS < 0,12 s · FC 60-100 lpm · FEVI ≥ 50 %."

c2(D, T, "Clasificación de Vaughan-Williams de los antiarrítmicos: ¿qué bloquea cada clase?",
   "I = canales de SODIO (fase 0). II = BETABLOQUEANTES. III = canales de POTASIO (alargan el potencial de acción y el QT). IV = CALCIOANTAGONISTAS no dihidropiridínicos (verapamilo, diltiazem).",
   [], img=["CD_T3_tabla2_antiarritmicos.png"])
c2(D, T, "Antiarrítmicos de clase I: regla mnemotécnica del manual y fármacos de IA, IB e IC.",
   "«PROCura Que FÉLIx PROPAgue panFLEtos»: IA = PROCainamida, Quinidina (y disopiramida). IB = FEnitoína, LIdocaína (y mexiletina). IC = PROPAfenona, FLEcainida.",
   ["Tu respuesta: los fármacos principales bien, pero faltó la REGLA y el segundo de cada grupo (quinidina, fenitoína). Se escribe IA, IB, IC (no 1a, 2a, 3a)."],
   img=["CD_T3_regla_PROCura_claseI.png"], mnemo="PROCura Que FÉLIx PROPAgue panFLEtos.")
c2(D, T, "FA PREEXCITADA (WPW) estable: fármaco de elección, por qué NO se frena el NAV y qué hacer si está inestable.",
   "PROCAINAMIDA i.v. (clase IA): frena la VÍA ACCESORIA y la FA pasa a conducirse por el nodo. PROHIBIDOS los frenadores del NAV (BB, verapamilo/diltiazem, digoxina, adenosina): si cierras el nodo, todo pasa por la vía (que no frena) → ~300 lpm en el ventrículo → FV. Inestable → CVE SINCRONIZADA; después, ABLACIÓN de la vía.",
   ["Clase: «procainamida, no confundir con propafenona»."],
   pista="FA + QRS anchos, irregulares y distintos entre sí en un joven → procainamida (o CVE si inestable). Nunca verapamilo/adenosina/digoxina.")
c2(D, T, "Detección rápida: ¿cómo se reconoce en el ECG una FA PREEXCITADA?",
   "Taquicardia MUY RÁPIDA (≈ 200-300 lpm), IRREGULAR (FA) y con QRS ANCHOS y DISTINTOS ENTRE SÍ (cada latido llega a los ventrículos por un frente distinto: vía accesoria, nodo o fusión).",
   ["Cómo mirar el ECG: 1) ¿regular o irregular? → irregular = FA. 2) ¿QRS estrecho o ancho? → ancho. 3) ¿todos iguales? → NO, cambian de forma latido a latido → preexcitada.",
    "Diferencia con la torsades: la torsades «gira» alrededor de la línea sobre un QT largo; la FA preexcitada es irregular, rapidísima y sin ese giro."],
   img=["CD_T6_fig13_ECG_FA_preexcitada_sinpie.png", "CD_T6_ECG_FA_preexcitada_ANOTADO.png"],
   det="Joven + palpitaciones + FA con QRS anchos, irregulares y cambiantes = FA preexcitada (WPW).")
c2(D, T, "Antiarrítmicos IA (procainamida, quinidina): efectos adversos. ¿Qué es el LUPUS INDUCIDO por fármacos?",
   "IA: alargan el QT (MIR 21, 127) → torsades · bloqueos AV/asistolia. QUINIDINA: ↑ toxicidad de la DIGOXINA, hipotensión ortostática, trombocitopenia, CINCONISMO (cefalea, mareo, tinnitus). PROCAINAMIDA prolongada: LUPUS INDUCIDO.",
   ["Lupus inducido: un fármaco tomado meses-años provoca un cuadro de lupus: artralgias/artritis, fiebre, serositis (pleuritis, pericarditis).",
    "Laboratorio: ANA (+) y anticuerpos ANTIHISTONA (+); anti-ADN de doble cadena NEGATIVOS; casi nunca riñón ni SNC.",
    "Fármacos típicos: PROCAINAMIDA e HIDRALAZINA (los dos más clásicos), isoniazida, metildopa.",
    "Se cura al retirar el fármaco."],
   pista="Antihistona (+) + antiarrítmico → procainamida.", recuerda="Lupus (LES, Reumatología): el anti-ADN de doble cadena es el típico del lupus «de verdad» y se asocia a afectación renal.")
c2(D, T, "LIDOCAÍNA (clase IB): mecanismo, dos indicaciones i.v. y efectos adversos.",
   "Reduce el automatismo ANORMAL (MIR); NO alarga el QT. Indicaciones: TV durante un IAM y arritmias de la INTOXICACIÓN DIGITÁLICA. Efectos: bloqueos, paradas sinusales, efectos sobre el SNC.", [])
c2(D, T, "FLECAINIDA y PROPAFENONA (clase IC): indicaciones, contraindicación clave y efectos.",
   "FA en CORAZÓN SANO: cardioversión y control de ritmo (prevenir recaídas); también en el WPW (bloquean la vía). CONTRAINDICADAS en CARDIOPATÍA ESTRUCTURAL (sobre todo ISQUÉMICA): favorecen arritmias ventriculares. Efectos: náuseas, vómitos, alargan PR y QRS, IC.",
   ["Clase: «joven sin cardiopatía → fleca; abuela o con cardiopatía → amiodarona».",
    "Clase: «pastilla en el bolsillo»: con FA paroxística poco frecuente y corazón sano, el paciente toma la flecainida en casa cuando nota la FA."],
   trampa="FA + antecedente de INFARTO → flecainida/propafenona NO.")
c2(D, T, "¿POR QUÉ la amiodarona es el antiarrítmico de elección en la cardiopatía estructural (IC, FEVI baja) y la flecainida está prohibida?",
   "En un corazón con CICATRIZ o dañado, los bloqueadores del SODIO (IC) enlentecen aún más la conducción y crean CIRCUITOS de reentrada → TV/FV y más mortalidad (además son inotropos negativos). La AMIODARONA casi no provoca arritmias ventriculares (bajo efecto proarrítmico) y no deprime la contractilidad → es la más SEGURA con el corazón enfermo.",
   ["Lo que pediste: el «porqué» de tu respuesta 5.",
    "Precio de la amiodarona: toxicidad a largo plazo (tiroides, pulmón, hígado, córnea) → en jóvenes sin cardiopatía se prefiere la flecainida."],
   pista="Corazón enfermo → amiodarona; corazón sano → flecainida/propafenona; isquémico → sotalol.")
c2(D, T, "Control de ritmo de la FA: ¿qué antiarrítmico según el corazón del paciente?",
   "CORAZÓN SANO → IC (FLECAINIDA, PROPAFENONA). CARDIOPATÍA ISQUÉMICA → SOTALOL (BB + clase III). CARDIOPATÍA ESTRUCTURAL / IC / MCH → AMIODARONA. FA paroxística SIN IC sistólica (p. ej. tras hipertiroidismo por amiodarona) → DRONEDARONA. FA PREEXCITADA → PROCAINAMIDA i.v.",
   [], img=["CD_T3_esquema_elegir_antiarritmico.png"])
c2(D, T, "AMIODARONA: indicaciones, efectos adversos y controles.",
   "Indicaciones: arritmias en CARDIOPATÍA ESTRUCTURAL (la más segura ahí) y de ELECCIÓN en la MCH. Efectos: FIBROSIS PULMONAR · HIPO e HIPERTIROIDISMO (MIR; lleva YODO) · PIEL AZULADA · HEPATITIS · DEPÓSITOS CORNEALES (córnea verticillata) · menor crecimiento. Controles: TSH y revisión en OFTALMOLOGÍA (clase).",
   ["Tu respuesta: faltó la FIBROSIS PULMONAR (la más grave y la que más cae en casos: disnea + tos seca + patrón intersticial)."],
   mnemo="Amiodarona «toca» los órganos con «P-T-H-O-P»: Pulmón, Tiroides, Hígado, Ojo, Piel.")
c2(D, T, "DRONEDARONA y SOTALOL: diferencias, indicación y efecto adverso principal de cada uno.",
   "DRONEDARONA: amiodarona SIN YODO (sin problemas tiroideos); efecto: HEPATOTOXICIDAD (controles hepáticos); solo FA PAROXÍSTICA SIN IC sistólica. SOTALOL: BB + clase III; FA + CARDIOPATÍA ISQUÉMICA; efecto: QT LARGO / torsades.",
   ["Clase: uso real de la dronedarona → paciente que hizo HIPERTIROIDISMO por amiodarona y necesita seguir previniendo la FA."])
c2(D, T, "¿Qué antiarrítmicos ALARGAN EL QT y cómo es la torsades de pointes en el ECG?",
   "Alargan el QT: clase IA (procainamida, quinidina) y clase III (amiodarona, sotalol). La IB y la IC NO (MIR 21, 127). TORSADES DE POINTES: TV polimórfica cuyos QRS CAMBIAN de altura y GIRAN alrededor de la línea («cinta retorcida»), sobre un QT largo.",
   [VN], img=["CD_T6_fig15_ECG_torsades.png"], mnemo="QT largo = «1A y 3»: IA y III.")
c2(D, T, "Causas de QT LARGO ADQUIRIDO (Tabla 3 de taquicardias).",
   "HIPO: hipocalcemia, hipomagnesemia, hipopotasemia, bradicardias extremas. HIPER: dietas hiperproteicas, hipertensión intracraneal. FÁRMACOS: antidepresivos tricíclicos, neurolépticos, ANTIARRÍTMICOS IA y III, antibióticos macrólidos y quinolonas.",
   [], img=["CD_T6_tabla3_QT_largo_adquirido.png"],
   pista="QT largo + antiarrítmico/macrólido + potasio o magnesio bajos → riesgo de torsades.")
c2(D, T, "VERNAKALANT: mecanismo, vía, indicación y contraindicaciones.",
   "Bloquea canales de K y Na sobre todo en la AURÍCULA. Solo vía i.v. Indicación: CARDIOVERSIÓN FARMACOLÓGICA RÁPIDA de la FA sin cardiopatía o con cardiopatía mínima. Contraindicado: estenosis aórtica severa, IC III-IV de la NYHA, hipotensión, QT largo, SCA reciente.",
   ["No es un tratamiento crónico (no sirve para prevenir recaídas)."])
c2(D, T, "FA: control de FRECUENCIA vs control de RITMO, y cuándo se puede cardiovertir.",
   "FRECUENCIA = frenar el NAV (BB, verapamilo/diltiazem, digoxina). RITMO = devolver y mantener el sinusal (IC si corazón sano; amiodarona si cardiopatía; sotalol si isquémica). Cardiovertir si: < 24 h de evolución, o 3 semanas anticoagulado, o ecocardiograma TRANSESOFÁGICO sin trombos; después, 4 semanas de anticoagulación.",
   ["Clase: «si pongo digoxina y cardiovierte, eso no es un fármaco cardioversor»."])

# ---------- Casos ----------
case(D, T + " caso", "Caso (MIR 2021 #127, reescrita) · ¿Con qué grupo de antiarrítmicos es más probable que aparezcan torsades de pointes por alargamiento del QT?",
     ["A) IA (por ejemplo, procainamida)", "B) IB (por ejemplo, lidocaína)", "C) II (por ejemplo, bisoprolol)", "D) IV (por ejemplo, diltiazem)"],
     "A) IA (procainamida).",
     ["Alargan el QT la IA y la III (amiodarona, sotalol). La IB y la IC no. BB y verapamilo/diltiazem no alargan el QT.", VN],
     img=["CD_T6_fig15_ECG_torsades.png"])
case(D, T + " caso", "Caso (propia) · TU FALLO · Mujer de 34 años, deportista, sin antecedentes, con 4 episodios al año de FA paroxística sintomática. Ecocardiograma: FEVI 63 %, sin hipertrofia ni valvulopatía; ergometría sin isquemia. No quiere ablación. ¿Qué fármaco es el más adecuado para prevenir las recurrencias?",
     ["A) Amiodarona", "B) Flecainida", "C) Digoxina", "D) Sotalol"],
     "B) FLECAINIDA.",
     ["Paso a paso: 1) Control de RITMO (prevenir recaídas). 2) Corazón SANO (FEVI normal, sin hipertrofia ni isquemia) → clase IC: flecainida/propafenona.",
      "Tu respuesta fue D (sotalol): es para FA + cardiopatía ISQUÉMICA (aquí no hay); además alarga el QT y como BB limita a una deportista.",
      "A: funciona, pero es tóxica a largo plazo → no en una joven sin cardiopatía. C: solo frena la FC (control de frecuencia), no previene recaídas.", VN],
     pista="Joven + corazón sano + FA paroxística → flecainida (incluso «pastilla en el bolsillo»).")
case(D, T + " caso", "Caso (propia) · TU FALLO · Varón de 67 años con IAM anterior hace 4 años, revascularizado, FEVI 52 %, sin IC. Episodios sintomáticos de FA paroxística; se decide control de ritmo. QT corregido 420 ms. ¿Qué fármaco es el más adecuado?",
     ["A) Flecainida", "B) Propafenona", "C) Sotalol", "D) Vernakalant i.v. de forma crónica"],
     "C) SOTALOL.",
     ["Paso a paso: 1) Infarto antiguo = CARDIOPATÍA ISQUÉMICA. 2) Eso PROHÍBE la clase IC (A y B: provocan arritmias ventriculares sobre la cicatriz). 3) FA + isquémica → SOTALOL (BB + clase III); QT normal → se puede usar.",
      "Tu respuesta fue D: el vernakalant es solo i.v. y solo para CARDIOVERTIR rápido una FA (no crónico), y está contraindicado con SCA reciente.", VN],
     pista="FA + infarto previo → sotalol (o amiodarona); nunca flecainida/propafenona.")
case(D, T + " caso", "Caso (propia) · Varón de 71 años con miocardiopatía dilatada, con amiodarona desde hace 3 años. Disnea progresiva y tos seca, afebril, crepitantes secos bibasales «en velcro», sin edemas ni ingurgitación yugular. Rx: patrón intersticial bilateral. NT-proBNP normal; TSH 2,1 mUI/l. ¿Diagnóstico más probable?",
     ["A) Descompensación de su IC", "B) Toxicidad pulmonar (fibrosis) por amiodarona", "C) Hipotiroidismo por amiodarona", "D) Neumonía atípica"],
     "B) Toxicidad pulmonar (FIBROSIS) por AMIODARONA.",
     ["Amiodarona años + disnea + tos seca + crepitantes en velcro + intersticial = fibrosis.",
      "A: NT-proBNP normal y sin congestión la descartan. C: TSH normal (0,4-4). D: afebril y curso de meses."])
case(D, T + " caso", "Caso (propia) · NO LO SABÍAS · Varón de 23 años con episodios previos de palpitaciones. Palpitaciones de 1 h. Consciente, PA 125/80 mmHg, sin signos de bajo gasto. FC ≈ 220 lpm. ECG en la imagen. ¿Tratamiento farmacológico más adecuado?",
     ["A) Verapamilo i.v.", "B) Adenosina i.v.", "C) Procainamida i.v.", "D) Digoxina i.v."],
     "C) PROCAINAMIDA i.v.",
     ["Cómo leer el ECG: 1) IRREGULAR (los QRS no salen a intervalos iguales) → FA. 2) QRS ANCHOS. 3) Cada QRS con FORMA DISTINTA (unos más anchos, otros menos). 4) Muy rápido. → FA conducida por una vía accesoria = FA PREEXCITADA (WPW). Bien visto que era una FA: el dato que faltaba eran los QRS anchos y cambiantes.",
      "Paso a paso: joven + palpitaciones previas + FA con QRS anchos y cambiantes = WPW. Estable → PROCAINAMIDA (frena la vía). Inestable → CVE sincronizada.",
      "A, B y D frenan el NODO → todo pasa por la vía accesoria → riesgo de FV. Están PROHIBIDOS.", VN],
     fimg=["CD_T6_fig13_ECG_FA_preexcitada_sinpie.png"], img=["CD_T6_ECG_FA_preexcitada_ANOTADO.png"], pista="FA + QRS anchos y distintos entre sí → no frenar el nodo → procainamida.")
case(D, T + " caso", "Caso (propia) · NO LO SABÍAS · Mujer de 62 años en tratamiento crónico con un antiarrítmico desde hace 1 año. Artralgias, fiebre, dolor pleurítico y derrame pericárdico leve. ANA positivos, ANTIHISTONA positivos, anti-ADN de doble cadena negativos. ¿Qué antiarrítmico tomaba?",
     ["A) Amiodarona", "B) Procainamida", "C) Flecainida", "D) Sotalol"],
     "B) PROCAINAMIDA (lupus inducido por fármacos).",
     ["Paso a paso: 1) Artralgias + fiebre + serositis (pleura, pericardio) = cuadro de LUPUS. 2) ANTIHISTONA (+) con anti-ADN de doble cadena (−) = LUPUS INDUCIDO por fármacos. 3) El antiarrítmico que lo produce es la PROCAINAMIDA (el otro clásico es la hidralazina).",
      "A: la amiodarona da pulmón, tiroides, hígado, ojo y piel, no lupus. C y D: no dan lupus."],
     pista="Antihistona (+) → procainamida o hidralazina.")
save('cards_cd3b3.json')
print(len(cards))
