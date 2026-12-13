# -*- coding: utf-8 -*-
# DG T30 B5 intestino delgado + repaso (corregido sáb 12, 20:01): teóricas 1-3 ✅, 4 ✗ (no recordaba adenoma velloso); casos 5 ✅, 10 ✅, 6/7/8 dudosas, 9 ✗.
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2
lib2.AUTO.update({"CCR":"cáncer colorrectal","TC":"tomografía computarizada","QT":"quimioterapia","RT":"radioterapia","EII":"enfermedad inflamatoria intestinal",
 "VIH":"virus de la inmunodeficiencia humana","SIDA":"síndrome de inmunodeficiencia adquirida","MALT":"tejido linfoide asociado a la mucosa","PAF":"poliposis adenomatosa familiar",
 "MSI":"inestabilidad de microsatélites","MMR":"proteínas reparadoras del ADN (mismatch repair)","EGFR":"receptor del factor de crecimiento epidérmico",
 "VEGF":"factor de crecimiento del endotelio vascular","PD-1":"receptor de muerte programada 1","CEA":"antígeno carcinoembrionario","RM":"resonancia magnética",
 "HCEPR":"hipertrofia congénita del epitelio pigmentario de la retina","AF":"antecedentes familiares","AP":"antecedentes personales","TSOH":"test de sangre oculta en heces",
 "FOLFOX":"5-fluorouracilo + leucovorina + oxaliplatino","CAPOX":"capecitabina + oxaliplatino","IHQ":"inmunohistoquímica"})
D = "MIR::Digestivo::(Top 01) T30 Tumores del intestino delgado y grueso::B5 Intestino delgado y repaso"
T = "DG_T30 B5"
c2(D, T, "Tumores de intestino delgado: frecuencia, % malignos, las 4 situaciones en que hay que sospecharlos y causa más frecuente de invaginación en el adulto.",
   "3-6 % de las neoplasias digestivas · 60 % MALIGNOS · Sospechar si: 1) DOLORES CÓLICOS recidivantes sin explicación 2) brotes de OBSTRUCCIÓN sin EII ni cirugía previa 3) INVAGINACIÓN en el ADULTO 4) HEMORRAGIA digestiva CRÓNICA con estudios normales · Invaginación en el adulto: TUMORES BENIGNOS.",
   ["Difíciles de diagnosticar: síntomas vagos y gastroscopia/colonoscopia normales (no llegan al delgado medio)",
    "Niño: invaginación idiopática · adulto: casi siempre una lesión que «tira»", "El 12 dic dijiste «un tumor»: precisa TUMORES BENIGNOS"])
c2(D, T, "Adenocarcinoma de intestino delgado: frecuencia, localización, 4 asociaciones, clínica, diagnóstico, tratamiento (periampular) y pronóstico.",
   "Maligno MÁS FRECUENTE del delgado · DUODENO y YEYUNO · LYNCH, PAF, PEUTZ-JEGHERS, CROHN ILEAL · obstrucción + hemorragia · endoscopia con biopsia + TC · CIRUGÍA; periampular → DUODENOPANCREATECTOMÍA CEFÁLICA (WHIPPLE) (MIR 25, 124) · 20 % a 5 años.",
   ["Nace de un adenoma y suele tener metástasis al diagnóstico", "Factores de riesgo de tumores malignos del delgado: EII, SIDA, celíaca",
    "Porqué Whipple: la 2.ª porción duodenal comparte riego y drenaje con la cabeza del páncreas y la vía biliar"])
c2(D, T, "Linfoma intestinal: tipo y localización más frecuentes, factores de riesgo, 3 grupos y criterios de linfoma intestinal PRIMARIO.",
   "Tipo B, ÍLEON (MIR 10, 27) · FR: H. PYLORI, CELÍACA, EII, VIH · Grupos: MALT · LINFOMA T ASOCIADO A ENTEROPATÍA (celíaca) · otros · PRIMARIO: sin adenopatías palpables ni en la Rx de tórax, sangre periférica normal, hígado y bazo sanos, solo ganglios regionales.",
   ["Íleon = tramo con más tejido linfoide (placas de Peyer)", "El 12 dic escribiste «enteroterapia»: es ENTEROPATÍA (por intolerancia al gluten)"])
for k,(q,a,p) in enumerate([
 ("Cuadro resumen T30 (1/3): dato llave, diagnóstico y tratamiento de ADENOMA, PAF y LYNCH.",
  "ADENOMA: velloso, > 1 cm, displasia alto grado, ≥ 5 pólipos = más riesgo · polipectomía; si invade SUBMUCOSA → colectomía · PAF: APC, > 100 adenomas, HCEPR · colonoscopia desde 10-15 años, cirugía antes de 25 · LYNCH: genes MMR, MSI, colon derecho, endometrio · MSI/IHQ en todo CCR → estudio GERMINAL · colonoscopia desde 20-25 c/1-2 años.",
  ["Adenoma velloso de RECTO: moco rico en K⁺ → hipopotasemia + alcalosis metabólica"]),
 ("Cuadro resumen T30 (2/3): dato llave, diagnóstico y tratamiento del CCR DERECHO, CCR IZQUIERDO y CCR de RECTO.",
  "DERECHO: anemia ferropénica sin clínica, vegetante · hemicolectomía derecha · IZQUIERDO: rectorragia, cambio del ritmo, obstrucción, estenosante, «manzana mordida» · hemicolectomía izquierda/sigmoidectomía · RECTO: tenesmo, heces acintadas, tercio inferior → pulmón/hueso · RM pélvica + TC · T3-T4/N+: RT + QT PREOP · anterior / anterior baja / MILES · mesorrecto.",
  ["Siempre colonoscopia COMPLETA (tumores sincrónicos)"]),
 ("Cuadro resumen T30 (3/3): CRIBADO, ADYUVANCIA y CCR METASTÁSICO.",
  "CRIBADO: riesgo medio ≥ 50 sin AF/AP → TSOH inmunológico BIENAL 50-75 · ≥ 2 familiares de 1.er grado → colonoscopia a los 40 o 10 antes, c/5 · ADYUVANCIA: III siempre, II con factores (II con MSI: no) → FOLFOX/CAPOX < 8 semanas, 3-6 meses, SIN biológicos · METASTÁSICO: pedir RAS, BRAF, MSI (nunca EGFR) → MSI: anti-PD-1 · mutado o derecho: bevacizumab · nativo e izquierdo: anti-EGFR · resecables → cirugía.",
  [])]):
    c2(D, T, q, a, p, img=["DG_T30_cuadro_resumen_datos_clave.png"])
case(D, T + " caso", "Caso (MIR 2025 #124, reescrita) · Mujer de 57 años con epigastralgia de meses, vómitos biliosos ocasionales, pérdida de 7 kg y anemia ferropénica. Gastroscopia: lesión ulcerada en la 2.ª porción duodenal; biopsia: adenocarcinoma. TC: limitado al duodeno, sin ganglios ni metástasis. ¿Siguiente paso?",
     ["A) Observación y endoscopias periódicas","B) QT neoadyuvante y reevaluar","C) Duodenopancreatectomía cefálica (Whipple)","D) RT sobre el duodeno antes de la cirugía"],
     "C) WHIPPLE: adenocarcinoma de delgado localizado = cirugía; si está en la región periampular (2.ª porción duodenal) → duodenopancreatectomía cefálica.",
     ["❌ A: un adenocarcinoma resecable no se observa.", "❌ B y D: la QT o RT previas no son el estándar en el adenocarcinoma duodenal localizado."],
     pista="Adenocarcinoma de 2.ª porción duodenal → Whipple.")
case(D, T + " caso", "Caso (propia, repaso B1) · Varón de 72 años con diarrea mucosa abundante, debilidad y calambres. K⁺ 2,8 mEq/L (normal 3,5-5), bicarbonato 32 mEq/L (normal 22-26), pH 7,49 (normal 7,35-7,45). Colonoscopia: pólipo sésil de 5 cm en el recto. ¿Tipo de pólipo más probable? (Dudaste entre B y C el 12 dic)",
     ["A) Pólipo hiperplásico","B) Adenoma tubular","C) Adenoma velloso","D) Pólipo hamartomatoso"],
     "C) ADENOMA VELLOSO DE RECTO: secreta mucho MOCO rico en POTASIO → HIPOPOTASEMIA + ALCALOSIS METABÓLICA.",
     ["Paso a paso: 1) K⁺ bajo + bicarbonato alto + pH alto = hipopotasemia con alcalosis metabólica; 2) diarrea mucosa + pólipo grande, sésil, en RECTO; 3) el único pólipo que «secreta» tanto es el velloso.",
      "Porqué la alcalosis: se pierde K⁺ con el moco → el riñón intenta ahorrar K⁺ intercambiándolo por H⁺ → pierde ácido → alcalosis metabólica.",
      "❌ B (tu duda): el tubular es el más frecuente (85 %) pero es pequeño, pediculado y no secreta moco en cantidad.",
      "❌ A: el hiperplásico es pequeño (< 5 mm) y no da clínica.", "❌ D: hamartomatoso = juvenil o Peutz-Jeghers, en niños o jóvenes; sangra, no da alteraciones iónicas.",
      "Lo vimos en el B1 (10 dic, apartado «Clínica»), pero no estaba en el cuadro ni en el repaso del B5."],
     pista="Pólipo grande de recto + diarrea mucosa + hipopotasemia = adenoma velloso.")
case(D, T + " caso", "Caso (propia, repaso B2) · Varón de 45 años operado de adenocarcinoma de colon ascendente. En el cribado universal, la IHQ muestra pérdida de MSH2 y MSH6. Madre con cáncer de endometrio a los 48 y tío materno con CCR a los 44. ¿Qué es lo correcto? (Dudaste entre B y D el 12 dic)",
     ["A) Diagnosticar ya un Lynch por los antecedentes","B) Estudio de mutaciones germinales de los genes reparadores","C) Descartar Lynch: el tumor es esporádico hasta demostrar lo contrario","D) Gastroscopia para descartar poliposis duodenal"],
     "B) ESTUDIO GERMINAL: una IHQ/MSI alterada NO diagnostica Lynch (el 15 % de los CCR esporádicos tienen MSI por mutación somática); el diagnóstico lo da la mutación germinal.",
     ["Paso a paso: 1) pérdida de MSH2/MSH6 = déficit MMR en el TUMOR; 2) la historia familiar (endometrio, CCR < 50) lo hace muy probable, pero 3) se confirma con la mutación en la línea GERMINAL (sangre).",
      "❌ D (tu duda): la poliposis duodenal es de la PAF (gen APC), no del Lynch; aquí no hay pólipos múltiples.",
      "❌ A: los antecedentes orientan, pero no bastan para el diagnóstico.", "❌ C: con este patrón y esta familia no se descarta: se estudia."],
     pista="IHQ/MSI alterada en un CCR → estudio germinal (no es diagnóstico de Lynch).")
case(D, T + " caso", "Caso (propia, repaso B4) · Varón de 64 años operado de adenocarcinoma de colon derecho: T3, 0/18 ganglios, sin invasión vascular ni perineural, bien diferenciado, CEA prequirúrgico normal, MSI alta, TC sin metástasis. ¿Tratamiento complementario? (Dudaste entre D y B el 12 dic)",
     ["A) FOLFOX 6 meses","B) Ninguno: solo seguimiento","C) Pembrolizumab por la MSI","D) RT sobre el lecho quirúrgico"],
     "B) NINGUNO: estadio II (T3 N0 M0) SIN factores de mal pronóstico y con MSI (buen pronóstico, riesgo de recaída muy bajo) → solo seguimiento.",
     ["Paso a paso: 1) T3 N0 M0 = estadio II; 2) repasar la lista de factores (T4, perforación/obstrucción, CEA alto, < 12 ganglios, invasión, poco diferenciado): ninguno; 3) además MSI → no QT.",
      "❌ D (tu duda): en el COLON nunca hay RT; la RT es solo del RECTO y preoperatoria.",
      "❌ A: FOLFOX es para estadio III o II con factores.", "❌ C: el pembrolizumab es para el CCR METASTÁSICO con MSI, no para la adyuvancia."],
     pista="Estadio II + MSI → sin QT.")
case(D, T + " caso", "Caso (propia, repaso B4) · Mujer de 69 años, buen estado, adenocarcinoma de sigma con metástasis hepáticas irresecables. RAS nativo, BRAF V600E MUTADO, sin MSI. ¿1.ª línea? (Fallaste el 12 dic)",
     ["A) QT + cetuximab, por ser RAS nativo y colon izquierdo","B) QT + bevacizumab","C) Pembrolizumab en monoterapia","D) Trasplante hepático"],
     "B) QT + BEVACIZUMAB: BRAF mutado → el anti-EGFR no sirve aunque RAS sea nativo y el colon izquierdo.",
     ["Paso a paso (orden del flujograma): 1) ¿MSI? No → no inmunoterapia; 2) ¿RAS o BRAF mutado? BRAF SÍ → bevacizumab; 3) el lado ya no importa.",
      "❌ A (la que marcaste): cumple 2 llaves (RAS nativo, izquierdo) pero falla la de BRAF; la señal está encendida por debajo del EGFR (el «cable» BRAF en cortocircuito).",
      "❌ C: sin MSI no hay inmunoterapia.", "❌ D: el trasplante no se indica en metástasis de CCR.",
      "BRAF V600E además es de mal pronóstico."],
     pista="BRAF mutado = como RAS mutado → bevacizumab.")
save('cards_DG_T30_B5.json'); print(len(cards))
