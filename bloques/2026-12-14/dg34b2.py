# -*- coding: utf-8 -*-
# DG T34 B2 periampulares + quísticos (corregido lun 14, 17:30): casos 7/7; teóricas 2, 3, 5, 6 ✅; 1 ⚠️ (faltó el orden de supervivencia), 4 ⚠️ (faltó el seguimiento con RM).
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2
lib2.AUTO.update({"NPMI":"neoplasia mucinosa papilar intraductal (IPMN; TPMI en el Libro Gordo)","NQM":"neoplasia quística mucinosa",
 "CPP":"conducto pancreático principal (Wirsung)","RM":"resonancia magnética","TC":"tomografía computarizada",
 "CPRE":"colangiopancreatografía retrógrada endoscópica","PAAF":"punción-aspiración con aguja fina","DM":"diabetes mellitus",
 "CA 19-9":"antígeno carbohidrato 19-9","VIP":"péptido intestinal vasoactivo","TVP":"trombosis venosa profunda"})
D = "MIR::Digestivo::(Top 03) T34 Tumores pancreaticos::B2 Periampulares y quisticos"
T = "DG_T34 B2"
M = "DG_T34_"
c2(D, T, "Tumores PERIAMPULARES: definición, 4 tipos, orden de supervivencia y tratamiento.",
   "Nacen a < 2 cm de la PAPILA MAYOR · tipos: CABEZA DE PÁNCREAS (el más frecuente), AMPULOMA, COLÉDOCO DISTAL y DUODENALES · supervivencia: AMPULAR y DUODENAL > VÍA BILIAR > PÁNCREAS (el peor) · todos se tratan con WHIPPLE.",
   ["Clínica parecida: todos obstruyen la vía biliar distal",
    "El 14 dic: tipos bien; te faltó el orden de supervivencia"],
   pista="Mismo sitio, misma cirugía (Whipple); el de páncreas, el de peor pronóstico.")
c2(D, T, "DETECCIÓN RÁPIDA · Ictericia que sube y baja + anemia ferropénica + heces de color gris plateado.",
   "AMPULOMA (tumor de la ampolla de Vater).",
   ["ICTERICIA INTERMITENTE: el tumor de la papila se NECROSA y se desprende a trozos → la obstrucción va y viene",
    "HECES PLATEADAS: heces ACÓLICAS (sin bilis = blancas) + MELENAS (el tumor sangra = negras)",
    "Mejor pronóstico que el cáncer de cabeza de páncreas · tratamiento: Whipple",
    "Hemoglobina normal: 13-17 g/dL (varón) · 12-16 g/dL (mujer)",
    "El 14 dic: bien (caso 10 acertado)"],
   pista="Ictericia fluctuante + heces plateadas = ampuloma.")
c2(D, T, "Tumores QUÍSTICOS de páncreas: los 3 más frecuentes, prueba de elección y papel de la ecoendoscopia. ¿En qué se diferencia el pseudoquiste?",
   "El 90 % son NPMI, NQM y CISTOADENOMA SEROSO · elección: RM PANCREÁTICA (más sensible que la TC) · ECOENDOSCOPIA: quistes grandes o pequeños con rasgos de malignidad → permite PAAF del líquido · PSEUDOQUISTE: colección TRAS una PANCREATITIS, SIN epitelio (no es tumor).",
   ["Claves para distinguirlos: ¿comunica con el Wirsung? · sexo y edad · cabeza o cola",
    "El 14 dic: bien; la TC no es la de elección (la RM es más sensible)"],
   img=[M+"fig4_TC_tumor_quistico.png"])
c2(D, T, "NPMI (neoplasia mucinosa papilar intraductal): qué es, dónde y en quién aparece, y clasificación en 3 tipos.",
   "Lesión quística PREMALIGNA que crece DENTRO de los conductos y PRODUCE MUCINA · CABEZA · 10-20 % MULTIFOCAL · ~60 años, AMBOS SEXOS · casi siempre ASINTOMÁTICA · TIPO I (rama PRINCIPAL): la MENOS frecuente y la que MÁS maligniza; DILATA el CPP; MOCO por la papila · TIPO II (rama SECUNDARIA): la MÁS frecuente y de BAJO riesgo; quistes que COMUNICAN con el CPP SIN dilatarlo · TIPO III: MIXTA.",
   ["A veces: dolor, pérdida de peso, ictericia, pancreatitis aguda o insuficiencia pancreática",
    "Wirsung normal ≤ 3 mm",
    "El 14 dic: bien"],
   mnemo="La principal es rara pero peligrosa; la secundaria, frecuente y tranquila.")
c2(D, T, "NPMI: los 4 ESTIGMAS DE ALTO RIESGO y las principales características de ALARMA (Tabla 1).",
   "ALTO RIESGO (→ cirugía): ICTERICIA obstructiva por el quiste · NÓDULO MURAL captante ≥ 5 mm o componente SÓLIDO (MIR 16, 79) · CPP ≥ 10 mm · CITOLOGÍA POSITIVA · ALARMA (→ ecoendoscopia y control estrecho): pancreatitis aguda, CA 19-9 ↑, DM nueva o que empeora, quiste ≥ 30 mm, nódulo < 5 mm, paredes engrosadas, CPP 5-9 mm, estenosis del CPP con atrofia distal, adenopatías, crecimiento ≥ 2,5 mm/año.",
   ["Truco: el MISMO dato cambia de columna con el tamaño → nódulo < 5 = alarma / ≥ 5 = alto riesgo · CPP 5-9 = alarma / ≥ 10 = alto riesgo",
    "El 14 dic: los 4 bien (ojo: es ≥ 5 y ≥ 10, con el igual)"],
   img=[M+"tabla1_predictores_NPMI.png"])
c2(D, T, "NPMI: ¿cuándo se opera, cuándo solo seguimiento (con qué prueba) y cuándo se puede dejar de seguir?",
   "CIRUGÍA (pancreatectomía RADICAL con LINFADENECTOMÍA): rama PRINCIPAL · rama SECUNDARIA con ESTIGMA DE ALTO RIESGO · rama secundaria SIN alarma → SEGUIMIENTO con RM (de por vida) · se puede SUSPENDER tras 5 AÑOS en mayores y frágiles con quistes < 20 mm estables y sin alarma.",
   ["Trampa MIR 2026 #97: «pancreatectomía TOTAL porque maligniza y es multifocal» = FALSO → solo ~10 % multifocal y la resección busca ser LO MÁS LIMITADA posible",
    "Así lo preguntó el MIR 2026 #97 (señale la falsa): verdaderas = cabeza/cuerpo con ~10 % multifocal, 3 tipos (I principal, II secundaria, III mixto), moco por la papila en el tipo I",
    "Caso propio (14 dic, acertado): NPMI secundaria de 24 mm con nódulo captante de 7 mm → resección con linfadenectomía (aunque mida < 30 mm)",
    "El 14 dic: cirugía bien; te faltó el seguimiento con RM"],
   pista="Rama secundaria sin alarma → RM · nódulo ≥ 5 mm → cirugía.")
case(D, T + " caso", "Caso (MIR 2023 #15, reescrita) · ver imagen · Mujer de 70 años con dilatación del colédoco y de la vía biliar intrahepática de causa no aclarada. TC: lesión QUÍSTICA con áreas sólidas de 2,8 cm en la CABEZA del páncreas, CONECTADA con el Wirsung pero SIN DILATARLO, sin infiltración ni metástasis. Se hace duodenopancreatectomía cefálica; la imagen muestra la pieza (macro) y la histología (micro). ¿Diagnóstico más probable?",
     ["A) Neoplasia quística mucinosa","B) NPMI de rama secundaria","C) Neoplasia sólida pseudopapilar","D) NPMI de rama principal con componente invasivo"],
     "B) NPMI DE RAMA SECUNDARIA: quiste que COMUNICA con el Wirsung SIN dilatarlo = definición de rama secundaria (lateral).",
     ["Cómo leer la imagen · MACRO: cavidad QUÍSTICA en la cabeza del páncreas (flecha) con contenido mucoso, junto al conducto",
      "Cómo leer la imagen · MICRO: epitelio que forma PAPILAS dentro de un conducto dilatado (neoplasia papilar INTRADUCTAL)",
      "❌ A) NQM: MUJER ~40 años, en la COLA y NO comunica con el Wirsung (estroma ovárico)",
      "❌ C) Sólida pseudopapilar: rara, mujeres JÓVENES (20-30 años), en la cola",
      "❌ D) Rama principal: DILATARÍA el Wirsung (aquí no está dilatado)",
      "Dato: la pregunta se anuló por una errata (decía 28 cm en vez de 2,8 cm), pero el concepto es fijo",
      "El 14 dic: acertada"],
     fimg=[M+"MIR2023_img15_NPMI.png"], pista="Comunica con el Wirsung sin dilatarlo = NPMI de rama secundaria.")
c2(D, T, "Neoplasia QUÍSTICA MUCINOSA (NQM): quién, dónde, rasgo diferencial y manejo.",
   "MUJERES de ~40 AÑOS · COLA del páncreas · NO COMUNICA con los conductos · ESTROMA de tipo OVÁRICO alrededor del epitelio · bajo riesgo de malignizar, pero RESECCIÓN QUIRÚRGICA (son jóvenes).",
   ["Diferencia clave con la NPMI: la NPMI SÍ comunica con el Wirsung (y aparece a los ~60 años en ambos sexos)",
    "Caso propio (14 dic, acertado): mujer de 38 años, quiste de 4 cm en la cola, sin comunicación, estroma ovárico → NQM → resección",
    "El 14 dic: bien"])
c2(D, T, "CISTOADENOMA SEROSO: quién, dónde, imagen típica y manejo. ¿Qué es la neoplasia sólida pseudopapilar?",
   "BENIGNO · MUJERES de ~60 AÑOS · CUERPO o COLA · MÚLTIPLES MICROQUISTES con CALCIFICACIÓN CENTRAL = «PANAL DE ABEJA» · NO se reseca salvo SÍNTOMAS (dolor, hemorragia, pancreatitis por crecimiento) → SEGUIMIENTO con RM (MIR 2021 #148) · SÓLIDA PSEUDOPAPILAR: rara, MUJERES JÓVENES (20-30 años), COLA, sólido-quística.",
   ["Así lo preguntó el MIR 2021 #148: mujer de 72 años asintomática, quiste de 2 cm en la cola con microquistes y calcificación central → seguimiento con RM (no pancreatectomía corporocaudal, no etanolización)",
    "El 14 dic: bien"],
   pista="Panal de abeja con calcificación central → se vigila, no se opera.")
c2(D, T, "Cuadro resumen T34 (1/2): dato clave y manejo del ADENOCARCINOMA DUCTAL, del AMPULOMA y de las NPMI de rama principal y secundaria.",
   "ADENOCARCINOMA: 60-80 años, CABEZA 70 %, sólido hipodenso, ictericia indolora + Courvoisier → Whipple/corporocaudal + FOLFIRINOX · AMPULOMA: ictericia INTERMITENTE + heces PLATEADAS → Whipple, mejor pronóstico · NPMI PRINCIPAL: CPP DILATADO + moco por la papila → cirugía · NPMI SECUNDARIA: comunica SIN dilatar el CPP → RM (cirugía si estigma de alto riesgo).",
   ["FOLFIRINOX = 5-FU + irinotecán + oxaliplatino (+ ácido folínico)"],
   img=[M+"cuadro_resumen_datos_clave.png"])
c2(D, T, "Cuadro resumen T34 (2/2) · DETECCIÓN RÁPIDA de los quísticos: ¿cómo distinguir NPMI, NQM y cistoadenoma seroso en 3 preguntas?",
   "¿COMUNICA con el Wirsung? SÍ → NPMI (¿lo dilata? sí = principal → cirugía; no = secundaria → RM) · ¿MUJER ~40, COLA, ESTROMA OVÁRICO, no comunica? → NQM → SE OPERA · ¿MUJER ~60, MICROQUISTES + CALCIFICACIÓN CENTRAL? → SEROSO → SE VIGILA.",
   ["Sólida pseudopapilar: mujer joven (20-30), cola, sólido-quística (distractor)",
    "Pseudoquiste: tras una pancreatitis, sin epitelio"],
   img=[M+"cuadro_resumen_datos_clave.png"], pista="Comunica = NPMI · 40 y ovárico = NQM · 60 y panal = seroso.")
c2(D, T, "Tumores endocrinos de páncreas (regla del manual): 3 manifestaciones típicas del GLUCAGONOMA, el SOMATOSTATINOMA y el VIPOMA.",
   "GLUCAGONOMA «DIENTe»: DIabetes · Eritema Necrolítico migratorio · Trombosis venosa profunda · SOMATOSTATINOMA «DEC»: Diabetes · Esteatorrea · Colelitiasis · VIPOMA «DAHA»: Diarrea Acuosa · Hipopotasemia · Aclorhidria.",
   ["Porqué somatostatinoma: la somatostatina lo FRENA todo (insulina → diabetes; enzimas → esteatorrea; vesícula → cálculos)",
    "Porqué VIPoma: el VIP hace secretar agua al intestino («cólera pancreático») → se pierde potasio",
    "Insulinoma (el más frecuente): hipoglucemias",
    "Caso propio (14 dic, acertado): diarrea acuosa > 3 L/día que no cede con el ayuno + K 2,6 mEq/L + aclorhidria → VIPoma",
    "Potasio normal: 3,5-5 mEq/L",
    "El 14 dic: bien"],
   img=[M+"regla_tumores_endocrinos.png"], mnemo="DIENTe · DEC · DAHA.")
save('cards_DG_T34_B2.json'); print(len(cards))
