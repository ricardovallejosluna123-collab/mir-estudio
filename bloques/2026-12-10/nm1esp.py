# -*- coding: utf-8 -*-
# NM T1 repaso exprés de espirometría (corregido 10 dic): teóricas 4/6 completas (3 incompleta, 4 mal); casos 4/7 (fallos 7, 9, 13; dudosa 12).
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.NM)
lib2.AUTO.update({"VR":"volumen residual","CPT":"capacidad pulmonar total","CFR":"capacidad funcional residual","FEV1":"volumen espirado en el 1.er segundo",
 "CVF":"capacidad vital forzada","IT":"índice de Tiffeneau (FEV1/CVF)","PIM":"presión inspiratoria máxima","PEM":"presión espiratoria máxima",
 "SNIP":"presión inspiratoria máxima nasal","EPID":"enfermedad pulmonar intersticial difusa","EPOC":"enfermedad pulmonar obstructiva crónica",
 "EA":"espondilitis anquilosante","ELA":"esclerosis lateral amiotrófica","SEPAR":"Sociedad Española de Neumología y Cirugía Torácica","FPI":"fibrosis pulmonar idiopática"})
D = "MIR::Neumologia::(Top 01) T1 Fisiologia y fisiopatologia::Repaso espirometria (clase)"
T = "NM_T1 espirometria"
c2(D, T, "Algoritmo de la espirometría (profesora, clase NM 1): los 3 pasos y los 4 resultados posibles.",
   "1) IT: < 70 = obstrucción · ≥ 70 = no obstructivo. 2) CVF: con IT < 70 → CVF ≥ 80 obstrucción PURA / < 80 MIXTO; con IT ≥ 70 → CVF ≥ 80 NORMAL / < 80 sospecha de RESTRICCIÓN. 3) Mixto o restricción → PLETISMOGRAFÍA (CPT).",
   ["El FEV1 NO entra en el algoritmo: solo da la gravedad cuando ya hay obstrucción (MIR 13, 54)",
    "Trampa: IT = 70 exacto NO es obstrucción («70 o más, no hay obstrucción»)",
    "Si la CVF baja, el FEV1 baja «por narices»: si echas poco aire en total, en el 1.er segundo también"],
   img=["NM_T1_algoritmo_espirometria_clase.png"])
c2(D, T, "Informe de espirometría: en qué COLUMNA se mira el FEV1 y la CVF, en cuál el IT, y por qué.",
   "FEV1 y CVF → columna «% del teórico/predicho» · IT → columna «ACTUAL» (medido).",
   ["FEV1 y CVF dependen de edad, talla, sexo y raza: se comparan con su grupo (la nadadora y la abuela de 91 años pueden tener ambas un 93 %)",
    "El IT ya es un cociente del paciente consigo mismo: la población no importa",
    "Las columnas repetidas son post-broncodilatador: prueba positiva si el FEV1 sube > 12 % (y > 200 ml)",
    "Rara: obstrucción con FEV1 y CVF normales por separado pero IT < 70"],
   img=["NM_T1_fig4_informe_anotado.png"], pista="Azul = % pred. (FEV1, CVF) · Rojo = actual (IT).")
c2(D, T, "Patrón MIXTO: definición, los 2 pacientes que lo dan y qué prueba y qué parámetro los diferencian.",
   "Mixto = IT < 70 + CVF < 80 (es un PATRÓN, no un paciente). Se diferencian con PLETISMOGRAFÍA → CPT: NORMAL = obstructivo GRAVE · < 80 % = RESTRICTIVO + OBSTRUCTIVO.",
   ["Obstructivo grave (EPOC que sigue fumando): coge bien el aire pero no lo echa todo → VR ↑ → CVF ↓, CPT normal",
    "Restrictivo + obstructivo (minero con neumoconiosis que fumaba → EPOC): le cuesta coger y echar → CPT ↓",
    "El 10 dic recordaste los 2 pacientes pero no la prueba ni el parámetro: PLETISMOGRAFÍA y CPT"],
   img=["NM_T1_algoritmo_espirometria_clase.png"])
c2(D, T, "Patrón RESTRICTIVO: con qué prueba se SOSPECHA, con cuál se CONFIRMA y con qué criterio.",
   "Se SOSPECHA con la ESPIROMETRÍA (IT ≥ 70 + CVF < 80 %) · Se CONFIRMA con PLETISMOGRAFÍA (o dilución de helio): CPT < 80 % (definición, gold standard).",
   ["La restricción no se define por la CVF: la CVF baja solo la hace sospechar",
    "Profesora: en la práctica muchos asumen restricción sin pletismografía; en el examen, el gold standard es la pletismografía",
    "Obstrucción, en cambio, se diagnostica con la espirometría (IT < 70), sin más pruebas",
    "El 10 dic respondiste «se confirma con CVF > 80»: es al revés (CVF < 80 sospecha; CPT < 80 confirma)"],
   img=["NM_T1_tabla1_patron_restrictivo.png"], trampa="«Para diagnosticar restricción basta la CVF baja» → FALSO: hace falta la CPT < 80 %.")
c2(D, T, "Restrictivas: parenquimatosas vs extraparenquimatosas solo INSPIRATORIAS vs INSPIRATORIAS-ESPIRATORIAS (VR de cada grupo y ejemplos).",
   "Parenquimatosas (VR ↓, IT ≥ 0,8): sarcoidosis, neumoconiosis, FPI, otras EPID · Extra solo inspiratorias (VR ↓ o N): POCo (Parálisis diafragmática, Obesidad, Cifoescoliosis) · Extra inspiratorias-espiratorias (VR ↑, IT variable): miastenia, Guillain-Barré, distrofias, ELA y EA.",
   ["Obesidad = la restrictiva más frecuente", "Si cuesta también vaciar el pulmón, se queda aire dentro → VR ↑ (excepción de «todo VR ↑ es obstructivo»)",
    "Profesora: la obesidad y la cifoescoliosis GRAVES acaban afectando también a la espiración"],
   img=["NM_T1_tabla2_restrictivas.png","NM_T1_mnemo_POCo.png"], mnemo="POCo: las que dejan POCo aire (VR ↓).")
c2(D, T, "Las 6 EPID que, aunque suelen ser restrictivas, pueden dar patrón OBSTRUCTIVO (profesora).",
   "Las 2 raras: HISTIOCITOSIS X y LINFANGIOLEIOMIOMATOSIS + neumonitis por HIPERSENSIBILIDAD crónica, neumonía EOSINÓFILA crónica, SILICOSIS y SARCOIDOSIS.",
   ["Manual: también Churg-Strauss y ABPA (aspergilosis broncopulmonar alérgica)", "Obstructivas «de verdad»: asma, EPOC, bronquiolitis y bronquiectasias (incluida la fibrosis quística)"],
   mnemo="«2 raras + 4»: histiocitosis X, linfangioleiomiomatosis | hipersensibilidad, eosinófila, silicosis, sarcoidosis.")
c2(D, T, "FEF 25-75 % (flujo mesoespiratorio): qué mide, valor normal y qué significa si está bajo con IT normal.",
   "Flujo en la mitad de la espiración (25-75 % de la CVF): la medida MÁS SENSIBLE de daño precoz de la PEQUEÑA VÍA AÉREA (< 2 mm); normal ≥ 60 % del teórico.",
   ["Bajo con IT ≥ 70 = daño precoz de pequeña vía aérea SIN obstrucción establecida (fumador de pocos años)",
    "Suele ser la PRIMERA alteración en fumadores", "Se mide en L/s (MIR)",
    "El 10 dic marcaste «normal»: FEF 25-75 % del 48 % (< 60 %) NO es normal"],
   trampa="«El FEF 25-75 % no tiene valor sin obstrucción» → FALSO: detecta el daño ANTES de la obstrucción.")
c2(D, T, "Gravedad de la obstrucción según la SEPAR: qué parámetro y los 5 grados.",
   "Por el FEV1 (% del teórico): leve > 70 · moderada 60-69 · moderadamente grave 50-59 · GRAVE 35-49 · muy grave < 35.",
   ["El FEV1 da la gravedad, nunca el diagnóstico (MIR 13, 54)", "La EPOC tiene su propia clasificación (GOLD)"],
   img=["NM_T1_tabla3_SEPAR.png"])
case(D, T + " caso", "Caso (clase) · Mujer de 68 años remitida por disnea de > 6 meses. Espirometría: CVF 70 % del teórico (normal ≥ 80), FEV1 52 % (normal ≥ 80), IT 70 % (obstrucción si < 70). ¿Qué alteración presenta? (Fallaste el 10 dic)",
     ["A) Obstructiva pura","B) Mixta","C) Restrictiva","D) Normal"],
     "C) RESTRICTIVA (sospecha): IT 70 = NO obstructivo + CVF < 80.",
     ["Paso a paso: 1) IT = 70 → «70 o más, no hay obstrucción». 2) CVF 70 % < 80 → sospecha de restricción.",
      "❌ B (la que marcaste): mixto exige IT < 70; con 70 exacto no hay obstrucción. Es la trampa que la profesora puso a propósito.",
      "❌ A: obstrucción pura = IT < 70 + CVF ≥ 80; aquí ni una cosa ni la otra.",
      "❌ D: la CVF del 70 % no es normal.",
      "El FEV1 52 % no cuenta: baja porque baja la CVF."],
     pista="IT 70 exacto = NO obstrucción.")
case(D, T + " caso", "Caso (propia) · Varón de 42 años, fumador de 10 paquetes-año, asintomático. Espirometría: FEV1 92 %, CVF 95 % (normales ≥ 80), IT 78 % (obstrucción < 70), FEF 25-75 % 48 % del teórico (normal ≥ 60). ¿Qué indica? (Fallaste el 10 dic)",
     ["A) Espirometría normal: el FEF 25-75 % no tiene valor sin obstrucción","B) Daño precoz de la pequeña vía aérea, sin obstrucción establecida","C) Obstrucción leve según la SEPAR","D) Patrón restrictivo incipiente"],
     "B) Daño precoz de la PEQUEÑA VÍA AÉREA.",
     ["Paso a paso: IT 78 → no obstructivo; CVF 95 → no restrictivo; pero FEF 25-75 % 48 % (< 60 %) en un fumador → pequeña vía aérea dañada.",
      "❌ A (la que marcaste): el FEF 25-75 % es justo la medida más sensible para ver el daño ANTES de que el IT caiga.",
      "❌ C: la SEPAR gradúa una obstrucción ya diagnosticada (IT < 70); aquí el IT es normal.",
      "❌ D: la CVF del 95 % descarta restricción."],
     pista="Fumador joven + IT normal + FEF 25-75 < 60 % = pequeña vía aérea.")
case(D, T + " caso", "Caso (propia, datos MIR del manual) · Varón de 45 años con EA (espondilitis anquilosante) de larga evolución y tórax rígido. ¿Qué patrón funcional es el esperable? (Dudaste entre A y B el 10 dic)",
     ["A) Restrictivo con VR aumentado","B) Restrictivo con VR disminuido, como las EPID","C) Obstructivo con CPT aumentada","D) Mixto con CPT normal"],
     "A) RESTRICTIVO con VR ↑ (extraparenquimatosa inspiratoria-espiratoria).",
     ["La caja rígida impide tanto llenar como vaciar el pulmón → queda aire dentro → VR ↑ (MIR).",
      "❌ B: VR ↓ es de las parenquimatosas (EPID) y de las «POCo» (parálisis diafragmática, obesidad, cifoescoliosis).",
      "❌ C: no hay problema de vía aérea.", "❌ D: la CPT normal con mixto es el obstructivo grave."],
     img=["NM_T1_tabla2_restrictivas.png"])
case(D, T + " caso", "Caso (MIR 2019 #23, reescrita) · Mujer de 62 años (156 cm, 64 kg) con disnea progresiva de 1 año. Espirometría de la imagen (Med1 = basal, Med2 = post-broncodilatador). ¿Cuál de estos diagnósticos es el MENOS compatible? (No lo sabías el 10 dic)",
     ["A) Bronquiectasias","B) Fibrosis pulmonar idiopática","C) Cifoescoliosis grave","D) ELA"],
     "A) BRONQUIECTASIAS: la espirometría es RESTRICTIVA y las bronquiectasias dan patrón OBSTRUCTIVO.",
     ["Cómo leer la imagen: fila «FEV 1 % FVC», columna Med1 (actual) = 80,63 % → IT ≥ 70 → NO obstructivo (rojo).",
      "Filas FVC y FEV1, columna %Med1/Teor = 50,4 % y 48,7 % → ambas < 80 % y caen igual (azul).",
      "Post-broncodilatador apenas cambia (%Difer FEV1 3,1 %) → prueba negativa.",
      "Curva flujo-volumen: altura casi normal pero muy ESTRECHA (volumen pequeño) = restrictivo.",
      "Conclusión: IT normal + CVF < 80 = restricción → compatibles FPI (parenquimatosa), cifoescoliosis y ELA (extraparenquimatosas).",
      "❌ B, C y D: todas son restrictivas. ✅ A es la única obstructiva → la MENOS compatible.",
      "Original anulada: ofrecía «obesidad mórbida», pero con 156 cm y 64 kg el IMC es 26,3 (sobrepeso)."],
     fimg=["NM_T1_MIR2019_img23_espirometria.png"], img=["NM_T1_MIR2019_img23_anotada.png"],
     pista="IT normal + CVF y FEV1 bajos por igual = restrictivo → la obstructiva sobra.")
save('cards_NM_T1_espirometria.json'); print(len(cards))
