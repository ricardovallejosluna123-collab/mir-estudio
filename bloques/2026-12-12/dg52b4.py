# -*- coding: utf-8 -*-
# DG T52 B4 gran quemado + repaso (corregido dom 13, 00:27): teóricas 1, 3 ✅; 2, 4, 5 incompletas; casos 5/7 + 10 dudosa (B/C), 12 ✗ (A).
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2
lib2.AUTO.update({"SCQ":"superficie corporal quemada","UGQ":"Unidad de Grandes Quemados","SNG":"sonda nasogástrica","IBP":"inhibidor de la bomba de protones",
 "HBPM":"heparina de bajo peso molecular","CO":"monóxido de carbono","FRA":"fracaso renal agudo","DIEP":"colgajo de perforantes de la epigástrica inferior profunda",
 "IPP":"injerto de piel parcial","IPT":"injerto de piel total","RT":"radioterapia","ALT":"colgajo anterolateral de muslo","BIA-ALCL":"linfoma anaplásico de células grandes asociado a implantes mamarios"})
D = "MIR::Digestivo::(Top 02) T52 Cirugia plastica::B4 Gran quemado y repaso"
T = "DG_T52 B4"
G=["DG_T52_esquema_gran_quemado.png"]; U=["DG_T52_tabla4_derivacion_UGQ.png"]; C=["DG_T52_cuadro_resumen_datos_clave.png"]
c2(D, T, "Gran quemado: ¿qué es lo primero? ¿Cuándo sospechar un síndrome de inhalación y qué hacer?",
   "ABCDE · Sospechar inhalación: quemaduras en la CARA, ↓ CONCIENCIA, incendio en LUGAR CERRADO, RONQUERA/ESTRIDOR, insuficiencia respiratoria, ESPUTO CARBONÁCEO → O2 al 100 % + INTUBACIÓN PRECOZ.",
   ["Porqué precoz: la vía aérea quemada se hincha en horas y después no se puede intubar", "Saturación normal NO descarta inhalación"], img=G)
c2(D, T, "Fórmula de Parkland: líquido, cálculo y reparto en el tiempo (con un ejemplo).",
   "RINGER LACTATO = 4 ml × kg × % SCQ en las primeras 24 h · 50 % en las PRIMERAS 8 h y 50 % en las 16 h siguientes.",
   ["Ejemplo: 70 kg y 40 % → 4 × 70 × 40 = 11 200 ml/24 h → 5 600 ml en 8 h (700 ml/h)", "Porqué: pérdidas por piel y vasos dañados → shock hipovolémico y FRA",
    "El 13 dic faltó decir el líquido (Ringer lactato) y que es en ml y en 24 h"], img=["DG_T52_parkland.png"])
c2(D, T, "Medidas generales del gran quemado. ¿Antibióticos profilácticos? ¿Heparina?",
   "DIETA ABSOLUTA + SNG · ANALGESIA · evitar HIPOTERMIA · IBP (úlceras de estrés) · ANTITETÁNICA · HBPM (profilaxis antitrombótica, descartando antes hemorragia activa) · antibióticos: NO profilácticos, solo si INFECCIÓN activa o riesgo muy alto.",
   ["MIR 2017 #208: lo que NO se hace = antibiótico profiláctico iv"], img=G)
c2(D, T, "Criterios de derivación a la Unidad de Grandes Quemados (1/2): según la QUEMADURA.",
   "> 10 % de ESPESOR PARCIAL (2.º grado) · cualquier 3.er GRADO · ÁREAS CRÍTICAS (CARA, MANOS, PIES, GENITALES, PERINÉ, ARTICULACIONES) · INHALACIÓN de humo/tóxicos.",
   ["El 13 dic faltó el 3.er grado", "Diferencia: quemado CRÍTICO = > 25 % (14-60 a) o > 15 % (< 14 o > 60); para DERIVAR basta mucho menos"],
   img=U, mnemo="Mucha (> 10 %), honda (3.º), en sitio delicado, o con algo más.")
c2(D, T, "Criterios de derivación a la Unidad de Grandes Quemados (2/2): según el MECANISMO y el PACIENTE.",
   "ELÉCTRICAS importantes (incluidos RAYOS) · QUÍMICAS graves · COMORBILIDAD (p. ej. diabetes) · POLITRAUMATIZADOS · necesidad de apoyo social, psicológico o rehabilitación.",
   ["El 13 dic faltaron eléctricas, químicas y politrauma"], img=U)
c2(D, T, "Complicaciones del quemado: 1.ª causa de muerte del quemado, 1.ª causa de muerte en incendios domésticos, antídoto del cianuro y otras.",
   "INFECCIÓN = 1.ª causa de muerte del quemado · CO = 1.ª causa de muerte en INCENDIOS DOMÉSTICOS (MIR 10, 24) · CIANURO (combustión de plásticos) → HIDROXICOBALAMINA (vitamina B12) precoz.",
   ["Cardiovasculares: hipovolemia · Respiratorias: síndrome de inhalación (CO2, CO, cianuro) → distrés", "Renales: FRA, RABDOMIÓLISIS · Articulares: retracciones",
    "Pista del cianuro: incendio cerrado + plásticos + confusión + ACIDOSIS LÁCTICA grave + hipotensión"], img=G)
c2(D, T, "Síndrome compartimental en el quemado: cuándo aparece, mecanismo, clínica, el dato del pulso y tratamiento.",
   "Quemaduras CIRCUNFERENCIALES y PROFUNDAS (extremidades, tórax) · la ESCARA no se estira y el EDEMA sube la presión · PARESTESIAS + DOLOR que NO cede y EMPEORA al ELEVAR · el PULSO distal puede estar CONSERVADO (no lo descarta) · PREVENIR: ESCAROTOMÍAS longitudinales · ESTABLECIDO: FASCIOTOMÍA.",
   ["En el tórax limita la ventilación", "El 13 dic faltó el tratamiento (escarotomía / fasciotomía)"], img=G,
   pista="Circunferencial + parestesias con pulso → escarotomía.")
for q,a in [
 ("Cuadro resumen T52 (1/4): injerto vs colgajo, IPP vs IPT y colgajos clave.",
  "Injerto SIN vaso (vive del lecho) · colgajo CON pedículo · IPP: parte de la dermis, prende mejor, + contracción SECUNDARIA · IPT: toda la dermis, + contracción PRIMARIA · rodilla interna → GASTROCNEMIO MEDIAL · mandíbula → PERONÉ · sonrisa → GRACILIS · mama → DIEP · libre llega a cualquier sitio; pediculado solo cerca."),
 ("Cuadro resumen T52 (2/4): expansión tisular, reconstrucción mamaria e implantes.",
  "Expansor: se llena a las 2 semanas; fallo más frecuente = BOLSILLO PEQUEÑO · sin RT → implantes; con RT → DIEP a vasos MAMARIOS INTERNOS · oncoplástica solo tras tumorectomía · CONTRACTURA CAPSULAR = la más frecuente (mama dura) · BIA-ALCL: texturizado + SEROMA > 1 año, CD30+ ALK−."),
 ("Cuadro resumen T52 (3/4): linfedema, lipedema y extensión de las quemaduras.",
  "Linfedema: linfa rica en proteínas, tras linfadenectomía ± RT, STEMMER +, NUNCA diuréticos · lipedema: grasa, mujeres, dolor → LIPOSUCCIÓN · regla de los 9, palma = 1 %, 1.er grado NO cuenta · crítico: > 25 % (14-60 a) o > 15 % (< 14 o > 60)."),
 ("Cuadro resumen T52 (4/4): profundidad, químicas/eléctricas y gran quemado.",
  "2.º superficial: ampollas, blanquea, muy dolorosa, pelo NO sale → curas · 2.º profundo: pelo SALE → injerto · químicas: AGUA, nunca neutralizar, bases > ácidos · alto voltaje → UGQ · Parkland 4 ml × kg × % (50 % en 8 h) · HBPM SÍ, antibiótico profiláctico NO · infección = 1.ª causa de muerte.")]:
    c2(D, T, q, a, [], img=C)
case(D, T + " caso", "Caso (propia) · Varón de 30 años con una quemadura de 2.º grado profundo en toda la palma y los dedos de la mano derecha (1 % de superficie), sin otras lesiones. ¿Qué es lo correcto? (Dudaste entre C y B el 13 dic)",
     ["A) Alta con curas en su centro de salud: la superficie es mínima","B) Derivación a una Unidad de Grandes Quemados por afectar a un área crítica (la mano)","C) Solo derivar si supera el 10 % de superficie","D) Antibiótico oral profiláctico y revisión en 48 h"],
     "B) UGQ: la MANO es un ÁREA CRÍTICA (función y secuelas) → se deriva aunque sea el 1 %.",
     ["Los criterios de derivación son INDEPENDIENTES: basta uno. > 10 % es uno; «área crítica» es otro.",
      "❌ C (tu duda): el > 10 % no es requisito para todos; cara, manos, pies, genitales, periné y articulaciones se derivan siempre.",
      "❌ A: la superficie engaña; el riesgo es la función de la mano.", "❌ D: nunca antibiótico profiláctico."],
     img=U, pista="Mano, cara, pies, genitales, periné o articulación quemados → UGQ aunque sea poco.")
case(D, T + " caso", "Caso (propia, repaso B2) · Mujer de 52 años con mastectomía y radioterapia torácica hace 2 años, buen panículo abdominal. La técnica de elección usa piel y grasa del abdomen conectadas por microcirugía a vasos del tórax. ¿A qué vasos? (Fallaste el 13 dic)",
     ["A) Toracodorsales","B) Mamarios internos","C) Epigástricos superiores","D) Subclavios"],
     "B) VASOS MAMARIOS INTERNOS: el DIEP (libre) se anastomosa a ellos.",
     ["❌ A (la que marcaste): los TORACODORSALES son el pedículo del DORSAL ANCHO (colgajo pediculado de la espalda), no los receptores del DIEP.",
      "Pedículo del DIEP en el abdomen: perforantes de la epigástrica INFERIOR profunda; receptores en el tórax: MAMARIOS INTERNOS."],
     img=["DG_T52_esquema_mama_linfedema.png"], pista="DIEP → mamarios internos · dorsal ancho → toracodorsales.")
save('cards_DG_T52_B4.json'); print(len(cards))
