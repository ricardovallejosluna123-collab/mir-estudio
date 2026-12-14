# -*- coding: utf-8 -*-
# DM T3 (Top 04) Dermatosis eritematoescamosas · CONDENSADO 14 dic: 60 sin ver → tarjetas en formato actual.
# Fuentes: tarjetas viejas, manual AMIR págs. 39-46 (marcas MIR) y Libro Gordo (4 preguntas, PDF 70-71).
from conds import *
import lib2, siglas_dm
lib2.AUTO.update(siglas_dm.DM)
lib2.AUTO.update({"HLA": "antígeno leucocitario humano", "AP": "artritis psoriásica", "PASI": "índice de área y gravedad de la psoriasis",
  "BSA": "% de superficie corporal afectada", "DLQI": "índice de calidad de vida en dermatología (0-30)", "PGA": "valoración global del médico (0-6)",
  "TNF": "factor de necrosis tumoral", "TNF-α": "factor de necrosis tumoral alfa", "IL": "interleucina", "UVB": "radiación ultravioleta B",
  "UVBbe": "ultravioleta B de banda estrecha", "PUVA": "psoraleno + radiación ultravioleta A", "UVA": "radiación ultravioleta A",
  "TB": "tuberculosis", "ITL": "infección tuberculosa latente", "IGRA": "prueba de liberación de interferón gamma (detecta TB latente)",
  "PDE4": "fosfodiesterasa 4", "TYK2": "tirosina cinasa 2", "VVZ": "virus varicela-zóster", "VHH": "virus del herpes humano",
  "SC": "subcutáneo", "ADN": "ácido desoxirribonucleico", "EM": "esclerosis múltiple", "Th17": "linfocitos T colaboradores tipo 17",
  "Th1": "linfocitos T colaboradores tipo 1", "CPK": "creatina fosfocinasa (enzima muscular)", "CTLA-4": "receptor inhibidor del linfocito T (diana de inmunoterapia)", "CD20": "proteína de los linfocitos B (diana del rituximab)"})
D = "MIR::Dermatologia::(Top 04) T3 Dermatosis eritematoescamosas::Condensado"
T = "DM_T3 condensado_14dic"
TC = T + " caso"

# ───────────── PSORIASIS: CLÍNICA ─────────────
k(D, T, "PSORIASIS: qué es, genética (¿herencia mendeliana?), HLA, epidemiología y comorbilidades.",
  "Inflamatoria CRÓNICA y recurrente, INMUNOMEDIADA: queratinocitos que proliferan de más + linfocitos T que liberan mediadores · Base genética: 40 % con antecedentes familiares, pero SIN herencia mendeliana (ni AD ni AR) · HLA: B-13, B-17, B-37, CW-6 · 2-6 % (España ~2,7 %); igual en ambos sexos (antes en mujeres); más en personas blancas.",
  ["Comorbilidades: ARTRITIS PSORIÁSICA, enfermedad CARDIOVASCULAR y sus factores (obesidad, HTA, dislipemia, DM2, hígado graso, síndrome metabólico), ansiedad-depresión y EII",
   "Artritis psoriásica: 6-41 % de los pacientes; espondiloartropatía seronegativa (HLA-B27); la piel suele PRECEDER a la articulación; cribado con el cuestionario PURE-4 (ver Reumatología)",
   "Así lo preguntó el MIR 2024 #99: «herencia autosómica recesiva» era FALSO (agregación familiar, no mendeliana)"])

k(D, T, "PSORIASIS: desencadenantes (psicológicos, hábitos, infecciones, FÁRMACOS, traumatismos) y qué la mejora.",
  "Estrés · tabaco, obesidad, alcohol · ESTREPTOCOCO (guttata); en el VIH se duplica, eritrodérmica y mala respuesta · FÁRMACOS: LITIO, BETABLOQUEANTES (propranolol), ANTIPALÚDICOS, AINE, calcioantagonistas, retirada de CORTICOIDES sistémicos, inhibidores de checkpoint · Traumatismos (KOEBNER) · Mejora con CALOR, HUMEDAD y SOL.",
  ["Caso: psoriasis estable que empeora tras empezar propranolol (no paracetamol, omeprazol ni metformina) → el betabloqueante",
   "Antipalúdicos en la artritis psoriásica: mejoran la articulación pero pueden EMPEORAR la piel"],
  mnemo="«LIBRA»: LItio, Betabloqueantes, Retirada de corticoides, Antipalúdicos (+ AINE).",
  conc=["Koebner: lesiones nuevas donde hay roce o traumatismo",
        "Inhibidores de checkpoint: inmunoterapia del cáncer (anti-PD-1, anti-CTLA-4)"])

k(D, T, "PSORIASIS: lesión elemental (MIR 13, 17) y raspado metódico de BROCQ (MIR): qué 3 signos salen y en qué orden.",
  "Placa ERITEMATOESCAMOSA INFILTRADA, a veces con halo blanco (WORONOFF), con KOEBNER · BROCQ (raspar con cucharilla): 1) signo de la BUJÍA (la escama sale como cera) 2) membrana de DUNCAN-BUCKLEY (lámina fina) 3) ROCÍO HEMORRÁGICO de AUSPITZ (punteado de sangre).",
  ["Koebner NO es una maniobra: es la aparición de lesiones en zonas de trauma (MIR 2024 #99: Koebner NO indica comorbilidades metabólicas ni articulares)",
   "Patergia (pústula tras un pinchazo) es del pioderma gangrenoso, Behçet y Sweet, no de la psoriasis"],
  conc=["Placa infiltrada: palpable, engrosada", "Halo de Woronoff: anillo blanquecino alrededor de la placa"])

k(D, T, "PSORIASIS: histología de la EPIDERMIS y de la DERMIS (MIR 24, 199) y diferencia Munro / Kogoj / Pautrier.",
  "Epidermis: HIPERPLASIA regular (acantosis) con crestas ALARGADAS y adelgazamiento suprapapilar, HIPERQUERATOSIS PARAQUERATÓSICA, HIPOGRANULOSIS, neutrófilos: MUNRO (en la capa CÓRNEA) y pústula espongiforme de KOGOJ (en el estrato ESPINOSO) · Dermis: vasos papilares PROLIFERADOS y TORTUOSOS + infiltrado perivascular de linfocitos, neutrófilos y macrófagos (MIR 24, 199).",
  ["Así lo preguntó el MIR 2024 #99: la correcta era «acantosis con crestas elongadas, hipogranulosis, hiper y paraqueratosis, vasos dilatados y neutrófilos en la epidermis»",
   "Pautrier = nidos de LINFOCITOS atípicos de la micosis fungoide (T8), no de la psoriasis; Auspitz es del raspado, no de la biopsia",
   "Fallo previo: neutrófilos en la capa córnea = MUNRO"],
  mnemo="Munro = arriba (córnea), Kogoj = debajo (espinoso). Psoriasis = HIPOgranulosis; liquen plano = HIPERgranulosis.",
  conc=["Paraqueratosis: células córneas que conservan el núcleo (lo normal, ortoqueratosis, no lo tiene)",
        "Hipogranulosis: capa granulosa disminuida"])

k(D, T, "PSORIASIS EN PLACAS, GUTTATA e INVERSA: cómo es cada una, dónde y su diferencial.",
  "PLACAS (vulgar): la más común; placas eritematodescamativas SIMÉTRICAS en EXTENSORAS (codos, rodillas), CUERO CABELLUDO y zona LUMBAR · GUTTATA: pápulas en gotas AGUDAS en NIÑOS y adolescentes tras FARINGITIS ESTREPTOCÓCICA; forma de inicio en 1/3 · INVERSA: placas rojas bien delimitadas en PLIEGUES SIN escama.",
  ["Inversa vs intértrigo candidiásico: la cándida tiene lesiones SATÉLITE y mejora con antifúngicos",
   "Caso: niño de 10 años con pápulas eritematoescamosas en el tronco 2 semanas después de una faringitis → guttata (no atopia, tiña ni urticaria)"],
  img=["T3_fig1_psoriasis_placas.png", "T3_fig2_psoriasis_guttata.png"],
  det="Faringitis hace 2 semanas + lluvia de gotitas rosadas descamativas en el tronco = psoriasis guttata.")

k(D, T, "PSORIASIS PUSTULOSA: localizadas (2) y generalizadas (VON ZUMBUSCH e impétigo herpetiforme): clínica y desencadenantes.",
  "Localizadas: PUSTULOSIS PALMOPLANTAR (brotes de pústulas en palmas y plantas) y ACRODERMATITIS CONTINUA DE HALLOPEAU (pústulas con destrucción ungueal y reabsorción de la falange distal) · VON ZUMBUSCH: FIEBRE brusca + PÚSTULAS ESTÉRILES generalizadas ± leucocitosis, HIPOCALCEMIA, hipoalbuminemia, fallo hepático y renal.",
  ["Desencadenantes de Von Zumbusch: SUPRESIÓN DE CORTICOIDES (clásico), infecciones, irritantes, EMBARAZO, salicilatos, fenilbutazona, yodo, litio",
   "IMPÉTIGO HERPETIFORME = pustulosa del EMBARAZO: antes del 6.º mes, dura hasta semanas tras el parto; puede dar INSUFICIENCIA PLACENTARIA",
   "Tratamiento: se empieza con RETINOIDES ORALES (acitretino); anti-IL-36 (espesolimab) aprobado en la generalizada"],
  img=["T3_fig3_pustulosis_palmar.png"],
  det="Fiebre + pústulas estériles por todo el cuerpo tras dejar corticoides orales + hipocalcemia = Von Zumbusch.",
  conc=["Pústula estéril: pústula sin microorganismos"])

k(D, T, "PSORIASIS ERITRODÉRMICA (MIR 16, 214): definición, gravedad y con qué sistémico ORAL se empieza.",
  "> 90 % de la superficie corporal · FIEBRE y DESHIDRATACIÓN → INGRESO · Se empieza con RETINOIDE ORAL (ACITRETINO).",
  ["Fallo previo: en la eritrodermia NO prednisona (rebote y pustulosas), NO hidroxicloroquina (empeora la piel) y la fototerapia no es lo inicial en un paciente tan agudo",
   "También en VIH aparecen cuadros eritrodérmicos"],
  img=["T3_fig4_eritrodermia_psoriasica.png"], pista="Pustulosa o eritrodérmica → acitretino.")

k(D, T, "PSORIASIS UNGUEAL (MIR 16, 214): con qué se asocia, hallazgo más frecuente (matriz) y signo casi PATOGNOMÓNICO (lecho).",
  "Se asocia a psoriasis del CUERO CABELLUDO, del pliegue INTERGLÚTEO y a ARTRITIS PSORIÁSICA · MATRIZ → PITTING (piqueteado) = el MÁS FRECUENTE · LECHO → onicólisis, hiperqueratosis subungueal y MANCHAS DE ACEITE (salmón) = casi PATOGNOMÓNICO.",
  ["Fallo previo: el pitting es el más frecuente pero NO el patognomónico; las líneas de Beau (surcos horizontales) son de enfermedad sistémica/hepatopatía; la leuconiquia (uña blanca) no es de la psoriasis"],
  img=["T3_fig5_pitting_ungueal.png"], pista="Patognomónico ungueal = mancha de aceite.",
  conc=["Pitting: piqueteado como pinchazos de alfiler", "Onicólisis: la uña se despega del lecho"])

# ───────────── PSORIASIS: TRATAMIENTO ─────────────
k(D, T, "PSORIASIS: escalas de gravedad, corte leve vs moderada-grave y tratamiento TÓPICO de la leve (Tabla 1).",
  "Escalas: PASI, PGA (0-6), DLQI (0-30), BSA (%) · LEVE: BSA, PASI y DLQI ≤ 10 → TÓPICO · MODERADA-GRAVE: alguno > 10 → SISTÉMICO · Tópico: CORTICOIDE (INDUCCIÓN, brote) + ANÁLOGO DE VITAMINA D (calcipotriol, MANTENIMIENTO) o la combinación betametasona + calcipotriol (inducción y mantenimiento).",
  ["Corticoide tópico: atrofia y taquifilaxia · calcipotriol: irritación",
   "Coadyuvantes: retinoides tópicos, brea, antralina, emolientes",
   "Cuestionario PURE-4 = cribado de artritis psoriásica"],
  img=["T3_tabla1_psoriasis_leve.png"], mnemo="Regla del 10: BSA, PASI o DLQI > 10 = sistémico.",
  conc=["Taquifilaxia: el fármaco pierde efecto y hay que subir la dosis"])

k(D, T, "¿Por qué NUNCA corticoides SISTÉMICOS en la psoriasis? (y qué preguntó el MIR sobre la palmoplantar)",
  "TAQUIFILAXIA + REBOTE al retirarlos con riesgo de formas PUSTULOSAS (Von Zumbusch) · En el MIR la prednisona oral NUNCA es la respuesta en psoriasis.",
  ["Así lo preguntó el MIR 2024 #99: «el tratamiento sistémico principal de la palmoplantar son ciclos cortos de corticoides orales» → FALSO",
   "MIR 2021 #10: la prednisona oral era el distractor"])

k(D, T, "Psoriasis moderada-grave · FOTOTERAPIA y METOTREXATO: cómo actúan, indicación y efectos adversos / contraindicaciones.",
  "FOTOTERAPIA (UVB de banda estrecha o PUVA): la luz frena linfocitos T y proliferación; carcinogénesis cutánea (PUVA > UVBbe); PUVA: hepatopatía y cataratas · CONTRAINDICADA con dermatosis fotosensibles y con FINGOLIMOD/siponimod (esclerosis múltiple: ↑ basocelular) · METOTREXATO (VO o SC): antimetabolito que frena la división de queratinocitos y linfocitos; HEPATOTÓXICO, inmunodepresor, TERATÓGENO en hombres y mujeres hasta 3 MESES tras dejarlo.",
  ["Metotrexato y apremilast: los clásicos con indicación en artritis psoriásica (tratan piel y articulación)",
   "La fototerapia también sirve en el PRP generalizado"],
  conc=["Antimetabolito: bloquea la síntesis de folato y ADN y frena la división celular", "Psoraleno: fármaco que sensibiliza a la luz"])

k(D, T, "Psoriasis · ACITRETINO y CICLOSPORINA: cómo actúan, cuándo se eligen y efectos adversos (teratogenia de cada uno).",
  "ACITRETINO (retinoide ORAL): normaliza la diferenciación del queratinocito; de inicio en PUSTULOSA y ERITRODÉRMICA (y PRP); XEROSIS (lo más frecuente), hiperlipidemia, hepatotoxicidad, efluvio telógeno, calcificaciones tendinosas, TERATÓGENO hasta 3 AÑOS · CICLOSPORINA (oral, anticalcineurínico): frena linfocitos T; cuando se necesita RESPUESTA RÁPIDA; NEFROTÓXICA e HTA; NO teratógena.",
  ["Retinoides orales vs tópicos: los que empiezan por VOCAL van por BOCA (Acitretino, Isotretinoína); Tazaroteno y Tretinoína = Tópicos",
   "Ciclosporina mala elección en hipertensos (MIR 2025 #199)"],
  mnemo="Vocal → boca; T → tópico.",
  conc=["Retinoide: derivado de la vitamina A", "Anticalcineurínico: inmunosupresor que frena la activación del linfocito T"])

k(D, T, "Psoriasis · otros orales: APREMILAST, DIMETILFUMARATO y DEUCRAVACITINIB (diana, cuándo y efectos adversos).",
  "APREMILAST (inhibidor de PDE4): ACEPTADO con antecedente de CÁNCER; efectos digestivos leves; NO en embarazo; también en artritis psoriásica · DIMETILFUMARATO: infecciones oportunistas (LEUCOENCEFALOPATÍA MULTIFOCAL PROGRESIVA), leucopenia/linfopenia; NO en embarazo · DEUCRAVACITINIB (inhibidor de TYK2): infecciones (herpes, VVZ), CPK alta, acné.",
  [], pista="Psoriasis + cáncer previo → apremilast (los biológicos están contraindicados).",
  conc=["PDE4 / TYK2: enzimas de las células inmunes; bloquearlas baja la inflamación"])

k(D, T, "BIOLÓGICOS en la psoriasis (Tabla 3, MIR 25, 199): indicación, efecto adverso principal, cribado previo (MIR 13, 228), contraindicaciones y vía.",
  "Adulto con psoriasis MODERADA-GRAVE que NO responde, no tolera o tiene contraindicado ≥ 1 SISTÉMICO CLÁSICO (fototerapia incluida) · Efecto adverso principal: REACTIVAR INFECCIONES LATENTES · Antes: descartar TB LATENTE (Mantoux con booster o IGRA), VHB/VHC y VIH (MIR 13, 228) · Contraindicados: CÁNCER previo y, en general, EMBARAZO y lactancia (salvo CERTOLIZUMAB).",
  ["Todos SUBCUTÁNEOS excepto INFLIXIMAB (intravenoso)",
   "Grupos: anti-TNF-α · anti-IL-12/23 · anti-IL-17 · anti-IL-23 · anti-IL-36; todos terminan en «-mab» (anticuerpos)",
   "Indicación en artritis psoriásica: todos EXCEPTO brodalumab y tildrakizumab"],
  img=["T3_tabla3_biologicos.png"],
  conc=["Biológico: anticuerpo o proteína que bloquea una citoquina concreta",
        "TB latente: bacilos «dormidos» que el biológico puede despertar"])

k(D, T, "Ficha ANTI-TNF-α (infliximab, adalimumab, etanercept, certolizumab): mecanismo, vía, contraindicaciones y el dato de cada fármaco.",
  "Bloquean el TNF-α (citoquina clave) → frenan linfocitos T y queratinocitos · Contraindicados en TUBERCULOSIS, INSUFICIENCIA CARDIACA y enfermedad DESMIELINIZANTE (esclerosis múltiple) · INFLIXIMAB: único intravenoso y el más RÁPIDO · ADALIMUMAB (MIR 21, 10): también HIDRADENITIS supurativa · CERTOLIZUMAB: único en EMBARAZO y lactancia.",
  ["Así lo preguntó el MIR 2021 #10 (imagen): varón con psoriasis en placas extensa y 4 uñas afectadas; de prednisona, leflunomida, adalimumab y rituximab → ADALIMUMAB (el único aprobado en psoriasis; leflunomida sirve en la artritis pero no en la piel; rituximab no está indicado)"],
  conc=["Enfermedad desmielinizante: daño de la mielina (p. ej. esclerosis múltiple)",
        "Hidradenitis supurativa: nódulos y abscesos crónicos en axilas e ingles"])

k(D, T, "Fichas ANTI-IL-12/23 (ustekinumab), ANTI-IL-23 (guselkumab, risankizumab, tildrakizumab) y ANTI-IL-36 (espesolimab).",
  "USTEKINUMAB: bloquea la subunidad p40 común de IL-12 e IL-23 → frena Th1 y Th17; SC; también artritis psoriásica y ADOLESCENTES (MIR 18, 26) · ANTI-IL-23: cortan la cascada IL-23 → IL-17; SC; artritis psoriásica salvo tildrakizumab; RISANKIZUMAB = único con estudios en TB LATENTE · ESPESOLIMAB: bloquea el receptor de IL-36 (citoquina de las pústulas) → PSORIASIS PUSTULOSA GENERALIZADA.",
  ["Efecto adverso común: reactivar infecciones latentes",
   "Subunidad p40: ampliación; el manual dice «inhibidores de la IL-12/23»"])

k(D, T, "Ficha ANTI-IL-17 (secukinumab, ixekizumab, brodalumab, bimekizumab): diana de cada uno, efectos adversos y CONTRAINDICACIÓN clave.",
  "Bloquean la IL-17 (citoquina de los Th17) → frenan la hiperproliferación · Más CANDIDIASIS · CONTRAINDICADOS en la ENFERMEDAD INFLAMATORIA INTESTINAL · BRODALUMAB: único contra el RECEPTOR (IL-17R); DEPRESIÓN e IDEACIÓN SUICIDA; sin indicación en artritis psoriásica.",
  ["SECUKINUMAB: anti-IL-17A; niños > 6 años; espondilitis anquilosante e hidradenitis",
   "IXEKIZUMAB: anti-IL-17A; espondiloartritis · BIMEKIZUMAB: IL-17A y F; espondiloartritis e hidradenitis",
   "Caso: psoriasis + Crohn → el contraindicado es el secukinumab (anti-IL-17)"],
  pista="Psoriasis + EII → NO anti-IL-17.")

k(D, T, "DETECCIÓN RÁPIDA · Psoriasis moderada-grave: qué tratamiento EVITAR o ELEGIR según el paciente.",
  "EMBARAZO → certolizumab · EII (Crohn, CU) → NO anti-IL-17 · ESCLEROSIS MÚLTIPLE o insuficiencia cardiaca → NO anti-TNF · FINGOLIMOD → NO fototerapia · HTA o nefropatía → NO ciclosporina · CÁNCER previo → apremilast · TB latente → risankizumab (o tratar antes) · Deseo gestacional → NO acitretino (3 años) ni metotrexato (3 meses) · Pustulosa generalizada → acitretino / espesolimab.",
  [])

kc(D, TC, "Caso (MIR 2025 #199, reescrita) · Varón de 45 años con HTA, dislipemia, hígado graso y ESCLEROSIS MÚLTIPLE tratada con FINGOLIMOD; toma también enalapril y simvastatina. Psoriasis con > 10 % de superficie y PASI 14; tras 15 meses de acitretino, escasa mejoría. ¿Mejor opción?",
   ["A) Fototerapia", "B) Biológico anti-TNF", "C) Ciclosporina", "D) Biológico anti-IL-23"],
   "D) ANTI-IL-23.",
   ["Valores: PASI y BSA > 10 = moderada-grave → sistémico; ya falló uno clásico (acitretino) → biológico",
    "❌ A) fototerapia → CONTRAINDICADA con fingolimod (↑ cáncer cutáneo)",
    "❌ B) anti-TNF → empeoran la enfermedad DESMIELINIZANTE",
    "❌ C) ciclosporina → sube la tensión y es nefrotóxica: mala en un hipertenso",
    "Fallo previo: la clave es descartar por las comorbilidades"],
   pista="Esclerosis múltiple: ni anti-TNF ni fototerapia (si toma fingolimod).")

kc(D, TC, "Caso (MIR 2018 #26, reescrita) · Hombre de 26 años con brotes de placas eritematoescamosas en cuero cabelludo, codos, región sacra, periumbilical y rodillas desde hace 7 años. Acitretino, metotrexato, ciclosporina y fototerapia solo han funcionado a medias o le han dado efectos adversos. ¿Cuál tiene indicación aprobada para él?",
   ["A) Abatacept", "B) Ustekinumab", "C) Leflunomida", "D) Tocilizumab"],
   "B) USTEKINUMAB (anti-IL-12/23).",
   ["Psoriasis crónica con fallo de varios sistémicos → biológico aprobado en psoriasis",
    "❌ A) abatacept → modula linfocitos T en la artritis reumatoide",
    "❌ C) leflunomida → artritis (también psoriásica) pero sin efecto en la piel",
    "❌ D) tocilizumab → anti-IL-6 de la artritis reumatoide",
    "Con otras opciones (rituximab, leflunomida, tocilizumab) la respuesta sería un anti-IL-17 como secukinumab: mismo razonamiento"])

# ───────────── PITIRIASIS ROSADA, LIQUEN PLANO, PRP ─────────────
k(D, T, "PITIRIASIS ROSADA DE GIBERT: epidemiología (MIR), virus, lesión inicial, erupción y tratamiento.",
  "La ÚNICA eritematoescamosa AGUDA · ADOLESCENTES y adultos jóvenes, PRIMAVERA y OTOÑO (MIR) · VHH-6 y VHH-7; no contagiosa · MEDALLÓN HERÁLDICO (placa ovalada con collarete) → a los días erupción en «ÁRBOL DE NAVIDAD» siguiendo las líneas de tensión del tronco, SIN cara ni extremidades · Se va sola en ~1 mes → tratamiento SINTOMÁTICO (picor).",
  [], img=["T3_fig6_pitiriasis_rosada.png"],
  det="Adolescente con una placa ovalada con collarete y, 10 días después, placas pequeñas en el tronco «en árbol de Navidad» = pitiriasis rosada.",
  conc=["Medallón heráldico: primera placa, grande y ovalada, con borde de escama fina"])

k(D, T, "LIQUEN PLANO: causa, qué virus descartar, lesión (las 5P), localización típica (MIR) y variantes (palmoplantar, hipertrófica, anular).",
  "Crónico de piel, mucosas y uñas; autoinmune probable · Idiopático (lo más frecuente); secundario a VHC, VHB, CBP → descartar VHB y VHC (sobre todo en las formas MUCOSAS EROSIVAS) · PÁPULA PLANA, POLIGONAL, PURPÚRICA (violácea), PRURIGINOSA con ESTRÍAS DE WICKHAM · SIMÉTRICO en cara FLEXORA de MUÑECAS, antebrazos, tobillos y lumbar (MIR).",
  ["Palmoplantar: pápulas amarillentas SIN Wickham (córnea gruesa); rara y casi siempre con picor (MIR 2023 #16)",
   "HIPERTRÓFICA: cara ANTERIOR de las PIERNAS (MIR) · ANULAR: genitales",
   "Clínica marcada en el manual (MIR 12, 170)"],
  img=["T3_fig7_liquen_plano.png"], mnemo="5P: Pápula, Plana, Poligonal, Purpúrica, Pruriginosa.",
  conc=["Estrías de Wickham: red blanquecina sobre la pápula"])

k(D, T, "LIQUEN PLANO mucoso, ungueal y pilar + HISTOLOGÍA y TRATAMIENTO.",
  "MUCOSO (2/3): lesiones RETICULADAS blancas orales o genitales; las EROSIVAS de larga evolución pueden degenerar a CARCINOMA EPIDERMOIDE · UNGUEAL (10 %): PTERIGIUM · PILAR: alopecia cicatricial linfocítica (subtipo: alopecia frontal fibrosante) · Histología: HIPERGRANULOSIS, degeneración vacuolar de la basal, cuerpos coloides de CIVATTE, crestas en DIENTES DE SIERRA, infiltrado linfohistiocitario EN BANDA.",
  ["Tratamiento: leve → corticoides tópicos + antihistamínicos orales · grave/generalizado → corticoides orales, fototerapia o inmunosupresores",
   "Caso: varón de 60 años con VHC y liquen oral erosivo antiguo → vigilar carcinoma epidermoide"],
  img=["T3_fig8_liquen_plano_oral.png"],
  det="Mujer con pápulas violáceas poligonales que pican en las muñecas + red blanca en la mucosa yugal = liquen plano.",
  conc=["Pterigium ungueal: la cutícula crece sobre la uña y la parte", "Cuerpos de Civatte: queratinocitos muertos (bolitas rosas)"])

k(D, T, "LIQUEN PLANO vs TOXICODERMIA LIQUENOIDE (Tabla 4) y diferencia con la PÚRPURA SENIL.",
  "LIQUEN PLANO: idiopático (VHC, VHB, CBP); inicio INSIDIOSO; mucosa MUY frecuente; Wickham SÍ; SIN eosinófilos · TOXICODERMIA LIQUENOIDE: FÁRMACOS (ANTIPALÚDICOS, sales de ORO, TIAZIDAS, BETABLOQUEANTES); inicio ABRUPTO; mucosa RARA; Wickham raras; CON EOSINÓFILOS.",
  ["Púrpura senil: ancianos (anticoagulados, corticoides); manchas moradas pasajeras en DORSO de manos y antebrazos por fragilidad capilar; NO pica y no está en zonas de flexión",
   "Caso: 3 semanas tras empezar un antipalúdico, pápulas liquenoides bruscas con eosinófilos y sin mucosa → toxicodermia liquenoide"],
  img=["T3_tabla4_LP_vs_toxicodermia.png"], pista="Liquenoide + fármaco nuevo + eosinófilos = toxicodermia.")

k(D, T, "PITIRIASIS RUBRA PILARIS (PRP): lesión, rasgos típicos, histología y tratamiento según extensión.",
  "Hereditaria (infancia) o adquirida · Pápula HIPERQUERATÓSICA FOLICULAR sobre base roja que confluye en placas ANARANJADAS con ISLOTES DE PIEL SANA (tronco, extremidades) + QUERATODERMIA PALMOPLANTAR AMARILLENTA e hiperqueratosis subungueal; puede ir a ERITRODERMIA · Histología: orto y paraqueratosis alternas «en TABLERO DE AJEDREZ».",
  ["Tratamiento: localizada → tópico (corticoides, vitamina D, queratolíticos) · generalizada → FOTOTERAPIA + ACITRETINO · resistente → metotrexato, ciclosporina, biológicos",
   "Fallo previo: placas anaranjadas con islotes sanos + palmas amarillas + «tablero de ajedrez» = PRP (no psoriasis: placas plateadas, sin islotes, y nunca corticoides orales; no liquen plano; no pitiriasis rosada)"],
  img=["T3_fig9_PRP.png"], mnemo="PRP = naranja con islas.")

faltan = check('17 Dermatologia::(Top 04) T3 Dermatosis eritematoescamosas', 'cards_DM_T3.json')
