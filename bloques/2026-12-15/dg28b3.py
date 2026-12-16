# -*- coding: utf-8 -*-
# DG T28 B3 (15 dic): diagnóstico y tratamiento médico de la EII
import sys; sys.path[:0] = ['/home/claude/mir-estudio/herramientas', '/home/claude/mir-estudio/habilidad/bloque-mir/scripts']
from lib2 import *
import lib2
lib2.AUTO.update({"EII": "enfermedad inflamatoria intestinal", "CU": "colitis ulcerosa", "EC": "enfermedad de Crohn", "5-ASA": "ácido 5-aminosalicílico (mesalazina)",
 "6-MP": "6-mercaptopurina", "TPMT": "tiopurina metiltransferasa, enzima que elimina la azatioprina", "TNF-α": "factor de necrosis tumoral alfa", "anti-TNF": "fármacos contra el factor de necrosis tumoral",
 "JAK": "quinasas Janus", "S1P": "esfingosina 1 fosfato", "CMV": "citomegalovirus", "IGRA": "análisis de sangre para tuberculosis latente", "RM": "resonancia magnética",
 "i.v.": "intravenoso", "VIH": "virus de la inmunodeficiencia humana", "IL-12": "interleucina 12", "IL-23": "interleucina 23"})
D = "MIR::Digestivo::(Top 04) T28 Enfermedad inflamatoria intestinal::B3 Diagnostico y tratamiento medico"
T = "DG_T28 B3"
c2(D, T, "EII, diagnóstico: prueba principal, para qué sirve la CALPROTECTINA FECAL y cuándo es peligrosa la CÁPSULA ENDOSCÓPICA.",
   "PRUEBA PRINCIPAL: COLONOSCOPIA + ILEOSCOPIA con biopsias. CALPROTECTINA FECAL: marca INFLAMACIÓN de la mucosa; diagnóstico y seguimiento. CÁPSULA: para el Crohn del intestino delgado; peligrosa si hay ESTENOSIS (se queda RETENIDA).",
   ["El diagnóstico SUMA clínica, radiología, endoscopia y biopsia; no hace falta que estén todas", "Complicaciones (masa, fístula, absceso): ecografía, TC o RM; se prefieren ecografía y RM porque no irradian", "ENTERO-RM: muy usada en el Crohn; distingue inflamación de fibrosis"])
c2(D, T, "Enema opaco en la EII: ¿qué panel es colitis ulcerosa y cuál es Crohn? ¿Qué signo lo dice?",
   "A = COLITIS ULCEROSA: úlceras en «BOTÓN DE CAMISA». B = CROHN: íleon en «EMPEDRADO».",
   ["Rectoscopia de la colitis ulcerosa: enrojecimiento y granularidad CONTINUOS, sin vasos normales, con exudado blanquecino"], fimg=["DG_T28_fig5_enema_CU_vs_EC.png"], img=["DG_T28_fig5_anotada.png", "DG_T28_fig6_rectoscopia_CU.png"])
c2(D, T, "MESALAZINA (5-ASA): ¿en qué enfermedad se usa, para qué, y por qué NO en el Crohn?",
   "COLITIS ULCEROSA: brote LEVE-MODERADO y MANTENIMIENTO. CROHN: NO se recomienda; actúa solo en la MUCOSA y el Crohn es TRANSMURAL.",
   ["Si es solo proctitis, basta el tratamiento tópico"], pista="Lees «Crohn» en el enunciado → tacha la mesalazina.")
c2(D, T, "CORTICOIDES en la EII: ¿brote o mantenimiento? ¿Cuándo BUDESONIDA y cuándo BECLOMETASONA?",
   "BROTE: sí, en ambas. MANTENIMIENTO: NUNCA, no evitan recaídas (MIR 10, 30). BUDESONIDA: CROHN ILEOCECAL leve-moderado. BECLOMETASONA: COLITIS ULCEROSA moderada.",
   ["Budesonida y beclometasona son de ACCIÓN TÓPICA: el hígado las inactiva al primer paso y dan menos efectos sistémicos", "Se retiran poco a poco, nunca de golpe"])
c2(D, T, "EII: CORTICORREFRACTARIO vs CORTICODEPENDIENTE. Definición y tratamiento en la colitis ulcerosa.",
   "CORTICORREFRACTARIO: NO responde tras 3-7 DÍAS de corticoide i.v. → CICLOSPORINA i.v. o BIOLÓGICO. CORTICODEPENDIENTE: responde, pero RECAE al bajar o retirar → AZATIOPRINA; si falla, infliximab o adalimumab.",
   ["Antes de escalar en el refractario: BIOPSIA RECTAL para descartar CMV («ojo de búho») → GANCICLOVIR", "Tras un brote grave refractario, mantenimiento con AZATIOPRINA (MIR)"])
c2(D, T, "AZATIOPRINA / 6-MP en la EII: por qué no sirve para el brote, indicaciones, efectos adversos y qué vigilar.",
   "BROTE: no, tarda unos 6 MESES. INDICACIONES: corticodependencia, brote previo corticorrefractario, Crohn fistulizante, perianal y prevención tras cirugía del Crohn. EFECTOS: molestias digestivas, PANCREATITIS, MIELOSUPRESIÓN, cáncer de piel NO MELANOMA y linfoma. VIGILAR: HEMOGRAMAS seriados.",
   ["Más mielosupresión si falla la TPMT", "En el CROHN es el mantenimiento de ENTRADA"], trampa="Azatioprina → piel NO melanoma. Anti-TNF → MELANOMA.")
c2(D, T, "CICLOSPORINA y METOTREXATO en la EII: ¿en qué enfermedad sirve cada uno y qué toxicidad tienen?",
   "CICLOSPORINA i.v.: brote grave de COLITIS ULCEROSA CORTICORREFRACTARIO (MIR); NO en el Crohn ni de mantenimiento; tóxica para el RIÑÓN, hipertensión e HIPERPLASIA GINGIVAL. METOTREXATO: MANTENIMIENTO del CROHN si la azatioprina falla o no se tolera; tóxico para el HÍGADO.",
   [], img=["DG_T28_cuadro_farmacos_EII.png"])
c2(D, T, "EII: infliximab, adalimumab, golimumab, vedolizumab y ustekinumab. ¿Qué tipo de fármacos son y qué bloquea cada uno?",
   "Todos son BIOLÓGICOS (terminan en -MAB). INFLIXIMAB, ADALIMUMAB, GOLIMUMAB: TNF-α. VEDOLIZUMAB: INTEGRINA α4β7. USTEKINUMAB: p40 (IL-12 e IL-23).",
   ["Golimumab: solo en colitis ulcerosa; los demás, también en el Crohn", "Risankizumab, mirikizumab, guselkumab: p19 → solo IL-23", "Se asocia AZATIOPRINA al anti-TNF para que no se formen anticuerpos contra él"],
   img=["DG_T28_cuadro_biologicos_diana.png"], pista="«Dar un biológico» puede aparecer como «infliximab i.v.».")
c2(D, T, "ANTI-TNF en la EII (infliximab, adalimumab): riesgos y qué antecedente de cáncer obliga a evitarlos.",
   "RIESGOS: reactivan TUBERCULOSIS y HEPATITIS B; linfoma. ANTECEDENTE QUE LOS EVITA: MELANOMA (MIR 25, 120).",
   ["Así lo preguntó el MIR 2025 #120: Crohn corticodependiente con melanoma previo → evitar el anti-TNF; vedolizumab y ustekinumab son más seguros"], trampa="La azatioprina se asocia a cáncer de piel NO melanoma.")
c2(D, T, "VEDOLIZUMAB: mecanismo exacto (llave y cerradura), en quién es útil y su inconveniente.",
   "MECANISMO: bloquea la INTEGRINA α4β7 del linfocito → no se une a MAdCAM-1 → NO PASA de la sangre al INTESTINO (MIR 20, 46). ÚTIL: INMUNODEPRIMIDOS o con CÁNCER activo, porque es selectivo del intestino. INCONVENIENTE: inicio LENTO.",
   ["Integrina = llave (linfocito); MAdCAM-1 = cerradura (vaso del intestino)"], trampa="ICAM-1 es de otros tejidos: no es su diana.")
c2(D, T, "Pequeñas moléculas ORALES en la EII: inhibidores de JAK (tofacitinib, filgotinib, upadacitinib) y moduladores de S1P (ozanimod, etrasimod). Efectos llave.",
   "JAK: HERPES ZÓSTER, TROMBOSIS, lípidos altos, tumores; no de primera opción en > 65 AÑOS, FUMADORES, riesgo cardiovascular o neoplasia. S1P: retienen linfocitos en los ganglios (linfopenia); BRADICARDIA y EDEMA MACULAR.",
   ["Todos en la colitis ulcerosa; en el Crohn, solo UPADACITINIB"])
c2(D, T, "EII: ¿cuándo se indica un BIOLÓGICO y qué se pide ANTES de empezarlo? (MIR 14, 93)",
   "INDICACIONES: brote CORTICORREFRACTARIO, perianal compleja, Crohn FISTULIZANTE, extraintestinales graves o fallo de la azatioprina. ANTES: HEMOGRAMA + SEROLOGÍAS (hepatitis B y C, VIH, varicela, sarampión, rubeola, parotiditis) + TUBERCULOSIS (RADIOGRAFÍA DE TÓRAX + MANTOUX o IGRA).",
   ["Vacunar ANTES; vacunas VIVAS prohibidas durante el tratamiento", "IGRA positivo con radiografía normal = tuberculosis LATENTE: tratarla primero y después empezar el biológico"])
c2(D, T, "Escalera del brote de COLITIS ULCEROSA: leve, moderado, grave y corticorrefractario. (MIR 14, 83)",
   "1) LEVE: 5-ASA oral y tópico 2) MODERADO: añadir corticoide oral de acción tópica; si falla, corticoide oral 1 mg/kg/día 3) GRAVE: CORTICOIDE i.v. 1 MG/KG/DÍA 4) 3-7 días sin respuesta: CICLOSPORINA i.v. o BIOLÓGICO 5) CIRUGÍA",
   [], img=["DG_T28_fig7_brote_CU.png"])
c2(D, T, "Escalera del brote de CROHN: leve-moderado según la zona, grave y qué cambia si es ESTENOSANTE.",
   "1) ÍLEON TERMINAL Y CIEGO: BUDESONIDA oral; otras zonas: corticoide oral 0,7-1 mg/kg/día 2) GRAVE: corticoide i.v. 1 mg/kg/día 3) sin respuesta en 3-7 días: BIOLÓGICO 4) CAMBIAR de biológico 5) CIRUGÍA",
   ["ESTENOSANTE: predomina la FIBROSIS, los fármacos no la abren → cirugía, con ESTRICTUROPLASTIA si se puede", "No hay ciclosporina ni mesalazina en esta escalera"], img=["DG_T28_fig8_brote_EC.png"])
case(D, T + " caso", "Caso (patrón MIR 2014 #83) · Mujer de 31 años con brote grave de colitis ulcerosa, 11 deposiciones con sangre al día. Tras 6 días de metilprednisolona i.v. 1 mg/kg/día sigue igual. Radiografía de abdomen normal y biopsia rectal sin CMV. ¿Siguiente paso?",
   ["A) Añadir azatioprina oral y esperar su efecto", "B) Infliximab i.v., manteniendo el corticoide", "C) Cambiar a metotrexato", "D) Subir la mesalazina oral y tópica"],
   "B) INFLIXIMAB: es el BIOLÓGICO que toca tras 3-7 días sin respuesta.",
   ["Paso a paso: 6 días de corticoide i.v. sin mejorar = corticorrefractaria → ciclosporina o biológico → infliximab ES un biológico", "A) se descarta: tarda 6 meses", "C) se descarta: es mantenimiento del Crohn", "D) se descarta: es para brotes leves o moderados"])
case(D, T + " caso", "Caso · Varón de 27 años con Crohn de colon que responde a la prednisona, pero ha recaído 3 veces al bajar la dosis. Ahora está controlado con 20 mg al día. ¿Mantenimiento inicial?",
   ["A) Prednisona a dosis baja indefinida", "B) Mesalazina oral", "C) Azatioprina, con retirada progresiva de la prednisona", "D) Ciclosporina oral"],
   "C) AZATIOPRINA: es CORTICODEPENDIENTE.",
   ["A) se descarta: el corticoide nunca es mantenimiento", "B) se descarta: es CROHN, aunque esté en el colon", "D) se descarta: no sirve en el Crohn"])
case(D, T + " caso", "Caso · Mujer de 24 años con dolor en fosa ilíaca derecha y diarrea sin sangre desde hace 3 meses, buen estado general. Enema opaco: panel B. La enfermedad se limita al íleon terminal y el ciego, sin estenosis ni fístulas; brote leve. ¿Tratamiento inicial?",
   ["A) Budesonida oral", "B) Mesalazina oral y tópica", "C) Ciclosporina i.v.", "D) Metilprednisolona i.v."],
   "A) BUDESONIDA ORAL: Crohn ILEOCECAL leve.",
   ["En la imagen B: íleon estrecho en «empedrado» → Crohn", "B) se descarta: es la respuesta de la colitis ulcerosa leve, y la vía rectal no llega al íleon", "C) se descarta: no sirve en el Crohn", "D) se descarta: se reserva para el brote grave"],
   fimg=["DG_T28_fig5_enema_CU_vs_EC.png"], img=["DG_T28_fig5_anotada.png"])
save('/home/claude/mir-estudio/bloques/2026-12-15/cards_DG_T28_B3.json'); print(len(cards))
