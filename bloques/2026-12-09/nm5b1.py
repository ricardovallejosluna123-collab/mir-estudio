# -*- coding: utf-8 -*-
# NM T5 Asma B1 (corregido 9 dic): concepto, T2, fenotipos, patogenia, desencadenantes, ASA, AP.
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.NM)
lib2.AUTO.update({"T2": "inflamación de tipo 2 (Th2 y células linfoides innatas tipo 2)", "TSLP": "linfopoyetina estromal tímica",
    "FeNO": "fracción exhalada de óxido nítrico", "EREA": "enfermedad respiratoria exacerbada por ácido acetilsalicílico",
    "AAS": "ácido acetilsalicílico (aspirina)", "AINE": "antiinflamatorios no esteroideos", "IL": "interleucina", "IgE": "inmunoglobulina E",
    "VRS": "virus respiratorio sincitial", "FEV1": "volumen espirado en el primer segundo", "LABA": "beta-agonista de acción larga",
    "COX": "ciclooxigenasa", "ppb": "partes por billón"})
D = "MIR::Neumologia::(Top 05) T5 Asma::B1 Concepto, fenotipos y patogenia"
T = "NM_T5 B1"
c2(D, T, "Asma: definición, sus 2 rasgos clave y si hace falta obstrucción en la espirometría.",
   "Enfermedad INFLAMATORIA CRÓNICA de la vía aérea con HIPERRESPUESTA bronquial + limitación VARIABLE al flujo, total o parcialmente REVERSIBLE.",
   ["NO hace falta obstrucción en el momento de la prueba: la clave es que VARÍA", "Diferencia con la EPOC: en la EPOC la obstrucción es FIJA"])
c2(D, T, "Criterios de INFLAMACIÓN T2 en el asma (basta UNO) y qué ocurre si no cumple ninguno. (Fallaste: confundiste criterios con fenotipos el 9 dic)",
   "Eosinófilos en sangre > 150/µL · FeNO > 20 ppb · eosinófilos en esputo > 2 % · asma desencadenada por ALÉRGENOS. Si no cumple NINGUNO → asma NO T2 (no se descarta el asma).",
   ["T2 se divide en ALÉRGICO y EOSINOFÍLICO; el resto es NO T2",
    "No confundir con la CLÍNICA de cada fenotipo (poliposis, EREA, fumador…): eso describe el fenotipo, no los criterios T2"],
   trampa="«No cumple criterios T2» NO significa «no es asma»: significa asma NO T2.")
c2(D, T, "Fenotipos del ASMA GRAVE no controlada: clínica, biomarcadores y tratamiento de cada uno (MIR 2025 #113).",
   "ALÉRGICO (T2) → OMALIZUMAB (anti-IgE) · EOSINOFÍLICO (T2) → MEPOLIZUMAB/reslizumab (anti-IL5) o BENRALIZUMAB (anti-receptor IL5) · NO T2 → AZITROMICINA, termoplastia.",
   ["Alérgico: síntomas alérgicos, prick test o IgE específica positiva; IgE, periostina", "Eosinofílico: RINOSINUSITIS/POLIPOSIS nasal, EREA, corticodependiente; eosinófilos en sangre y esputo; también antileucotrienos",
    "No T2: fumador, ↓ FEV1, atrapamiento aéreo; esputo NEUTROFÍLICO o paucigranulocítico; Th17, IL8", "TEZEPELUMAB (anti-TSLP): sirve en los TRES"],
   img=["NM_T5_tabla1_fenotipos_asma_grave.png"], mnemo="«OMA → Alérgico · MEPO/BENRA → Eosinófilo».",
   recuerda="Profesora: los fenotipos son de 2.ª vuelta; lo que más cae del tema es la CRISIS.")
c2(D, T, "Asma: patogenia (MIR) — dónde está la inflamación, qué libera el epitelio y qué citocinas mantienen la respuesta T2. (Fallaste el caso el 9 dic)",
   "La inflamación afecta a TODA la vía aérea (también la NARIZ) y PERSISTE aunque los síntomas sean episódicos.",
   ["Epitelio → TSLP, IL-33, IL-25 → células linfoides innatas tipo 2 y Th2 → IL-4, IL-5, IL-13 (inician y mantienen la T2)",
    "Asma «T2 bajo»: IL-17 e IFN-γ", "Por eso el tezepelumab (anti-TSLP) sirve en más fenotipos: bloquea el primer paso"],
   trampa="Es FALSO que la inflamación solo esté durante las crisis.")
c2(D, T, "Desencadenantes de las crisis de asma: el más frecuente y los virus típicos en niños y adultos.",
   "El MÁS común: ALÉRGENOS; después, INFECCIONES VÍRICAS. Adultos: RINOVIRUS e influenza. Niños: VRS y parainfluenza.",
   ["Otros: ejercicio, aire frío, gases irritantes, estrés, conservantes/colorantes, AAS y AINE",
    "Figura: factores predisponentes (atopia, intolerancia AINE), causales (ácaros, pólenes, AAS), favorecedores (tabaco, polución, virus, bajo peso al nacer) y desencadenantes"],
   img=["NM_T5_fig1_factores_riesgo_asma.png"])
c2(D, T, "Tríada ASA (de Widal): componentes, frecuencia, por qué ocurre y qué analgésico usar.",
   "ASMA + POLIPOSIS NASAL + INTOLERANCIA a AAS y AINE (≈ 10 % de los asmáticos) → PARACETAMOL (se tolera bien).",
   ["Por qué: los AINE bloquean la COX → el ácido araquidónico se desvía a LEUCOTRIENOS (broncoconstrictores) → crisis",
    "Útiles los ANTILEUCOTRIENOS en este fenotipo"],
   mnemo="«Widal = Nariz (pólipos) + Pulmón (asma) + Pastilla (AINE)».", pista="Asmático con pólipos y fiebre → paracetamol.")
c2(D, T, "Anatomía patológica del asma: hallazgo macroscópico, microscópico y los 3 hallazgos del ESPUTO (qué es cada uno). (Te faltó explicar cada uno el 9 dic)",
   "Esputo: espirales de CURSCHMANN = moldes de MOCO de los bronquiolos · cristales de CHARCOT-LEYDEN = restos de EOSINÓFILOS · cuerpos de CREOLA = grupos de células EPITELIALES desprendidas.",
   ["Macro: HIPERINSUFLACIÓN; los pulmones NO se colapsan al abrir la pleura",
    "Micro: hipertrofia del músculo bronquial, ↑ glándulas y células mucosas, edema, infiltrado EOSINÓFILO, descamación epitelial",
    "NO es del asma: destrucción alveolar con bullas (eso es ENFISEMA)"],
   mnemo="«Curschmann = Cilindro de moco · Charcot = Chatarra de eosinófilos · Creola = Crostas de epitelio».")
case(D, T + " caso", "Caso (MIR 2025 #113, reescrita) · Asma mal controlada pese a corticoide inhalado a dosis altas + LABA, varios ciclos de corticoide oral sin buena respuesta, rinosinusitis crónica con POLIPOSIS NASAL y 400 eosinófilos/µL (normal < 500; T2 si > 150). Fenotipo y tratamiento:",
     ["A) Eosinofílica (T2); añadir omalizumab", "B) Eosinofílica (T2); añadir mepolizumab", "C) No T2; antileucotrieno", "D) No T2; añadir benralizumab"],
     "B) EOSINOFÍLICA (T2) → MEPOLIZUMAB (anti-IL5).",
     ["Poliposis + eosinófilos > 150 → T2 eosinofílico. La IL5 fabrica eosinófilos → anti-IL5.",
      "❌ A: el omalizumab (anti-IgE) es para el ALÉRGICO, y aquí no dan datos de alergia.",
      "❌ C y D: no es no T2 (tiene eosinófilos altos); el benralizumab sí serviría, pero es para el eosinofílico, no para el no T2."])
case(D, T + " caso", "Caso (propia) · Varón de 55 años, exfumador de 30 paquetes-año, asma grave no controlada. Eosinófilos 80/µL (T2 si > 150), FeNO 12 ppb (T2 si > 20), prick test negativo, esputo de predominio NEUTROFÍLICO. ¿Fenotipo y opción terapéutica?",
     ["A) Alérgico (T2): omalizumab", "B) Eosinofílico (T2): benralizumab", "C) No T2: azitromicina", "D) Eosinofílico (T2): mepolizumab"],
     "C) NO T2 → AZITROMICINA.",
     ["No cumple NINGÚN criterio T2 (eosinófilos < 150, FeNO < 20, prick negativo) + fumador + esputo neutrofílico = NO T2.",
      "❌ A (la que marcaste): sin alergia (prick negativo) no es alérgico; el omalizumab no funcionaría.",
      "❌ B y D: los anti-IL5 bajan eosinófilos; con 80/µL no hay nada que bajar."])
case(D, T + " caso", "Caso (propia) · Sobre la patogenia del asma, señala la FALSA:",
     ["A) La inflamación afecta a toda la vía respiratoria, incluida la mucosa nasal", "B) La inflamación solo está presente durante las crisis y desaparece en asintomáticos",
      "C) El epitelio libera TSLP, IL-33 e IL-25, que activan la inmunidad innata tipo 2", "D) La IL-4, la IL-5 y la IL-13 inician y mantienen la respuesta T2"],
     "B) Es la FALSA: la inflamación PERSISTE aunque los síntomas sean episódicos.",
     ["❌ C (la que marcaste) es VERDADERA: es el primer paso de la cascada (epitelio → TSLP, IL-33, IL-25).",
      "A y D también son verdaderas. Truco: en las de «FALSA», busca la que contradice «inflamación crónica»."])
save('cards_NM_T5_B1.json'); print(len(cards))
