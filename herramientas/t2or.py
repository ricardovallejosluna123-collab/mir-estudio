# -*- coding: utf-8 -*-
# OR T2 express (4 dic): nariz y senos paranasales. Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.OR)
lib2.AUTO.update({"IgE": "inmunoglobulina E (la de la alergia)", "CENS": "cirugía endoscópica nasosinusal", "ASA": "ácido acetilsalicílico (aspirina)",
                  "TC": "tomografía computarizada", "RM": "resonancia magnética", "VPH": "virus del papiloma humano"})
D = "MIR::Otorrinolaringologia::(Top 04) T2 Nariz y senos paranasales::B1 Express"
T = "OR_T2 B1"
c2(D, T, "EPISTAXIS: de dónde sale más y pasos del tratamiento en orden. ¿Cuál necesita INGRESO?",
   "> 90 % del ÁREA DE KIESSELBACH (tabique anterior). Tras vasoconstrictor + aspirar coágulos: 1) COMPRESIÓN digital 2) se ve el punto → NITRATO DE PLATA / electrocoagulación 3) no se ve → TAPONAMIENTO ANTERIOR + antibiótico 4) TAPONAMIENTO POSTERIOR + antibiótico + INGRESO 5) embolización o LIGADURA: maxilar interna si sangra ABAJO, etmoidal si sangra ARRIBA.",
   [], trampa="El que necesita INGRESO es el taponamiento POSTERIOR.")
c2(D, T, "Nariz: CUERPO EXTRAÑO y HEMATOMA SEPTAL. ¿Cómo se presentan y qué se hace?",
   "CUERPO EXTRAÑO: NIÑO con obstrucción UNILATERAL + moco MALOLIENTE → sacarlo con un ganchito, NO con pinzas (lo empujan). HEMATOMA SEPTAL: DRENARLO siempre; si no, necrosa el cartílago → NARIZ EN SILLA DE MONTAR.", [])
c2(D, T, "Rinitis ALÉRGICA vs EOSINOFÍLICA NO ALÉRGICA vs VASOMOTORA: qué prueba diferencia cada una.",
   "ALÉRGICA: eosinófilos nasales SÍ + IgE ALTA + PRUEBAS ALÉRGICAS POSITIVAS (+ conjuntivitis, mucosa pálida). EOSINOFÍLICA NO ALÉRGICA: eosinófilos nasales SÍ, pero IgE normal y pruebas NEGATIVAS. VASOMOTORA: TODO NEGATIVO, ni eosinófilos (exceso de parasimpático; peor por la mañana, cambios de temperatura).",
   ["CORIZA (catarro): RINOVIRUS, aguda."], img=["OR_T2_tabla1_rinitis.png"],
   mnemo="Prueba alérgica separa la alérgica de las otras dos; los EOSINÓFILOS en el moco separan la eosinofílica de la vasomotora.")
c2(D, T, "Rinitis ALÉRGICA: tratamiento según gravedad y único tratamiento ETIOLÓGICO (con su duración).",
   "Evitar el alérgeno. LEVE: ANTIHISTAMÍNICO oral (bilastina) + CORTICOIDE NASAL (mometasona) (MIR 20, 48). MODERADA-GRAVE o congestión: CORTICOIDE INTRANASAL de 1.ª línea, también mejora los ojos (MIR 26, 201). ETIOLÓGICO: INMUNOTERAPIA ESPECÍFICA sublingual o subcutánea durante 3-5 AÑOS (MIR 22, 40).",
   ["El OMALIZUMAB (anti-IgE) NO es etiológico.", "Descongestionantes nasales mucho tiempo → RINITIS MEDICAMENTOSA (rebote)."])
c2(D, T, "OCENA: qué es, paciente típico y germen.",
   "Rinitis ATRÓFICA con COSTRAS MALOLIENTES; MUJER ADOLESCENTE; Klebsiella ozaenae (MIR 16).", [])
c2(D, T, "POLIPOSIS NASAL: aspecto, qué descartar en el NIÑO, tríada ASA, pólipo único, pólipo de Killian y tratamiento.",
   "Tumores nasales MÁS FRECUENTES; «GRANOS DE UVA» BILATERALES. NIÑO → descartar FIBROSIS QUÍSTICA. TRÍADA ASA (Widal): PÓLIPOS + ASMA + INTOLERANCIA A LA ASPIRINA. Pólipo ÚNICO → BIOPSIA. KILLIAN (antrocoanal): único, joven, del seno maxilar a la nasofaringe → CIRUGÍA directa.",
   ["Tratamiento: CORTICOIDES; si fallan, CENS. Recidivan mucho."], img=["OR_T2_fig4_poliposis.png"])
c2(D, T, "SINUSITIS: duración (aguda/crónica), gérmenes, seno más afectado en adulto y niño, y tratamiento.",
   "AGUDA < 4 semanas, subaguda 4-12, CRÓNICA > 12. Gérmenes: neumococo, H. influenzae, estreptococo, estafilococo. ADULTO: MAXILAR; NIÑO: ETMOIDAL (el primero que se desarrolla). Tratamiento: AMOXICILINA-CLAVULÁNICO (10-15 días aguda; 4 semanas crónica) + corticoide nasal; CENS si la crónica no responde o hay complicaciones.",
   [], img=["OR_T2_fig6_TC_sinusitis.png"])
c2(D, T, "SINUSITIS: ¿cuándo pedir TC y cuándo RM con gadolinio?",
   "Diagnóstico CLÍNICO. TC (coronal): sinusitis CRÓNICA, ver el COMPLEJO OSTEOMEATAL y antes de operar (MIR 20, 75). RM CON GADOLINIO: sospecha de complicación INTRACRANEAL (más sensible que la TC) (MIR 22, 68).", [],
   mnemo="«Hueso y anatomía = TC; cerebro = RM».")
c2(D, T, "Complicaciones graves de las infecciones nasosinusales (4) y su dato clave.",
   "1) CELULITIS ORBITARIA por sinusitis ETMOIDAL: causa más frecuente de EXOFTALMOS en el NIÑO. 2) MENINGITIS: la complicación intracraneal más frecuente. 3) TROMBOSIS DEL SENO CAVERNOSO por forúnculo nasal (S. aureus) del «triángulo de la muerte»: oftalmoplejía, quemosis, fiebre. 4) MUCORMICOSIS: DIABÉTICO con sinusitis + NECROSIS NEGRA en nariz o paladar.", [],
   det="Diabético (cetoacidosis) + escara negra en el paladar o la nariz = mucormicosis.")
c2(D, T, "PAPILOMA INVERTIDO: por qué es importante, relación vírica, paciente típico y tratamiento.",
   "Es el tumor benigno nasosinusal que se MALIGNIZA: hasta un 10 % pasa a CARCINOMA EPIDERMOIDE (MIR 26, 102). Relación con el VPH. VARÓN de 50-60 años con obstrucción y sangrado de UN lado. CIRUGÍA amplia; RECIDIVA mucho.",
   [], trampa="Osteoma, mucocele y schwannoma NO se malignizan.")
c2(D, T, "OSTEOMA vs MUCOCELE de senos: localización, densidad en TC y factor de riesgo.",
   "OSTEOMA: 2.º tumor benigno más frecuente, sobre todo SENO FRONTAL, densidad de HUESO. MUCOCELE: densidad de PARTES BLANDAS; factor de riesgo: CIRUGÍA PREVIA.", [])
c2(D, T, "Tumores MALIGNOS nasosinusales: tipo más frecuente del adulto y dónde, el del SERRÍN, el del niño y el síntoma de alarma.",
   "ADULTO: CARCINOMA EPIDERMOIDE del SENO MAXILAR. SERRÍN (carpinteros) → ADENOCARCINOMA de ETMOIDES. NIÑO: RABDOMIOSARCOMA y linfoma. Alarma: RINORREA CON SANGRE DE UN SOLO LADO en un adulto + hueso DESTRUIDO en la imagen.",
   [], img=["OR_T2_fig10_adenoCa_etmoides.png"], mnemo="«Carpintero que sangra por un lado = adenocarcinoma de etmoides».")
case(D, T + " caso", "Caso (MIR 2026 #201, reescrita) · ¿Cuál es el tratamiento de primera línea más eficaz para la congestión nasal y los síntomas oculares en la rinitis alérgica persistente moderada?",
     ["A) Antihistamínicos orales de 1.ª generación (difenhidramina)", "B) Descongestionantes nasales tópicos mucho tiempo", "C) CORTICOIDES INTRANASALES de alta potencia", "D) Cromoglicato oral como único tratamiento"],
     "C) CORTICOIDES INTRANASALES.",
     ["Son lo más eficaz para la CONGESTIÓN y también mejoran los síntomas OCULARES.",
      "A: los de 1.ª generación dan sueño y apenas mejoran la congestión (en la leve se usa uno de 2.ª generación, como la bilastina, junto al corticoide). B: dan rinitis medicamentosa. D: el cromoglicato es poco eficaz y no se usa solo."])
case(D, T + " caso", "Caso (MIR 2022 #40, reescrita) · Chica de 16 años con rinoconjuntivitis por pólenes de gramíneas desde los 10 años, mal controlada en primavera con antihistamínico oral y corticoide nasal. ¿Tratamiento etiológico?",
     ["A) INMUNOTERAPIA específica sublingual o subcutánea, MÍNIMO 3 AÑOS", "B) Inmunoterapia específica, máximo 1 año", "C) Omalizumab cada 4 semanas, máximo 1 año", "D) Omalizumab cada 4 semanas, mínimo 6 meses"],
     "A) INMUNOTERAPIA específica, mínimo 3 años (3-5).",
     ["Es el ÚNICO tratamiento que actúa sobre la causa. C y D: el omalizumab (anti-IgE) no es etiológico."])
case(D, T + " caso", "Caso (MIR 2022 #68, reescrita) · Mujer de 52 años con sinusitis maxilar, etmoidal y frontal derecha que mejoró con antibiótico, pero 2 semanas después tiene fiebre, cefalea intensa, náuseas y malestar. ¿Prueba más adecuada para una complicación supurada INTRACRANEAL?",
     ["A) TC del macizo facial", "B) Endoscopia nasal", "C) RM CON GADOLINIO", "D) Punción lumbar"],
     "C) RM con gadolinio.",
     ["Para complicaciones INTRACRANEALES (absceso, empiema) la RM con gadolinio es más sensible que la TC. A: la TC es para la anatomía ósea y la sinusitis crónica. D: la punción lumbar es peligrosa si hay un absceso (riesgo de herniación)."])
case(D, T + " caso", "Caso (MIR 2026 #102, reescrita) · De estos tumores benignos de los senos paranasales, ¿cuál se asocia con MALIGNIZACIÓN?",
     ["A) PAPILOMA INVERTIDO", "B) Mucocele", "C) Schwannoma", "D) Osteoma"],
     "A) PAPILOMA INVERTIDO.",
     ["Paso a paso: de los benignos nasosinusales, el único PREMALIGNO es el papiloma invertido (hasta 10 % → carcinoma epidermoide, relación con VPH).",
      "D: el osteoma es el 2.º benigno más frecuente (seno frontal) y no se maligniza. B: el mucocele es un quiste por obstrucción (tras cirugía). C: el schwannoma no se maligniza."])
save('cards_t2or.json')
print(len(cards))
