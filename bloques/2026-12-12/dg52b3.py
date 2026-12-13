# -*- coding: utf-8 -*-
# DG T52 B3 quemaduras I (corregido dom 13, 00:01): teóricas 2, 5 ✅; 1, 3, 4, 6 incompletas; casos 6/7 (fallo 8 → C).
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2
lib2.AUTO.update({"SCQ":"superficie corporal quemada","UGQ":"Unidad de Grandes Quemados","V":"voltios","IPP":"injerto de piel parcial"})
D = "MIR::Digestivo::(Top 02) T52 Cirugia plastica::B3 Quemaduras I"
T = "DG_T52 B3"
F1=["DG_T52_fig1_regla_nueves.png"]; T3=["DG_T52_tabla3_profundidad_quemaduras.png","DG_T52_esquema_profundidad_quemaduras.png"]
c2(D, T, "Quemaduras: 4 factores pronósticos y los 2 métodos para calcular la extensión. ¿Qué quemaduras NO se cuentan?",
   "EDAD + COMORBILIDADES + EXTENSIÓN + PROFUNDIDAD · Extensión: REGLA DE LOS NUEVES de Wallace y PALMA DE LA MANO del paciente CON LOS DEDOS = 1 % · NO se cuentan las de 1.er GRADO.",
   ["La palma sirve para manchas sueltas", "El 13 dic faltó el método de la palma de la mano"], img=F1)
c2(D, T, "Regla de los nueves de Wallace (adulto): cabeza, cada brazo, cada pierna, tronco y periné.",
   "CABEZA 9 % (4,5 + 4,5) · CADA BRAZO 9 % · CADA PIERNA 18 % (9 delante + 9 detrás) · TRONCO 36 % (18 anterior + 18 posterior) · PERINÉ 1 %.",
   ["Suma: 9 + 9 + 9 + 18 + 18 + 36 + 1 = 100"], img=F1)
c2(D, T, "Definición de quemado CRÍTICO según la edad (y por qué el umbral es distinto).",
   "> 25 % de SCQ entre 14 y 60 años · > 15 % en < 14 o > 60 años.",
   ["Niños y ancianos toleran peor la pérdida de líquidos y las infecciones → umbral más bajo",
    "Ojo: para DERIVAR a la UGQ basta > 10 % de espesor parcial (criterio distinto, B4)"],
   pista="27 % a los 40 años → crítico (> 25) · 18 % a los 70 años → crítico (> 15).")
c2(D, T, "Quemaduras TÉRMICAS: frecuencia y gravedad según el mecanismo (llama, agua, aceite, contacto).",
   "Las MÁS FRECUENTES · la LLAMA es la MÁS GRAVE · la escaldadura por AGUA es MENOS grave que el ACEITE o el CONTACTO (más tiempo de contacto o más densidad → más profundas).")
c2(D, T, "Quemaduras QUÍMICAS: qué hacer, qué NO hacer (y por qué) y qué es más grave, ácidos o bases.",
   "RETIRAR LA ROPA + IRRIGAR con ABUNDANTE AGUA · NUNCA NEUTRALIZAR con pH contrario (reacción EXOTÉRMICA: libera CALOR y agrava la quemadura) · las BASES (álcalis) son MÁS GRAVES (penetran más).",
   ["Se infravaloran y siguen profundizando", "CEMENTO (óxido cálcico) = ÁLCALI (MIR 2019 #208): lavado exhaustivo, comprobar pH, sulfadiazina argéntica, reevaluar",
    "El 13 dic faltó el lavado con agua y el porqué (calor); las que penetran más son las BASES"])
c2(D, T, "Quemaduras ELÉCTRICAS: bajo vs alto voltaje (umbral, ámbito y tipo de daño).",
   "BAJO: < 1000 V, DOMÉSTICO (corriente alterna) → como una quemadura térmica, SIN daño interno · ALTO: ≥ 1000 V, LABORAL/industrial (construcción) → piel poco dañada pero DAÑO INTERNO grave (ARRITMIAS, parálisis respiratoria, lesión cerebral, renal/rabdomiólisis, SÍNDROME COMPARTIMENTAL).",
   ["La quemadura de la piel NO refleja el daño interno", "3-5 % de las quemaduras",
    "Entrada: centro hundido con necrosis · salida: ulcerada con borde elevado"])
c2(D, T, "Marca electroespecífica de JELLINEK y figuras de LICHTENBERG. ¿A dónde va el paciente con quemadura eléctrica de alto voltaje?",
   "JELLINEK: la marca reproduce la FORMA DEL CONDUCTOR, en la entrada o en la SALIDA · PATOGNOMÓNICA · lesión por CALOR sobre la DERMIS (MIR 25, 181) · LICHTENBERG: figuras ARBORIFORMES por RAYO · Alto voltaje → UNIDAD DE GRANDES QUEMADOS aunque la quemadura sea pequeña (MIR 17, 207).",
   ["Trampas MIR 2025 #181: «la marca indica solo la entrada» (FALSO) · «el bajo voltaje da lesiones profundas» (FALSO, al revés)",
    "El 13 dic faltaron las figuras de Lichtenberg"], pista="Alto voltaje con lesión mínima → UGQ (riesgo de arritmias).")
c2(D, T, "Quemadura de 1.er grado: capa, clínica, curación y tratamiento.",
   "EPIDERMIS · ERITEMA, DOLOR, calor · SIN AMPOLLAS · puede descamar · cura sola en 5-10 DÍAS · solo HIDRATACIÓN.",
   ["No cuenta para la superficie quemada"], img=T3)
c2(D, T, "🔎 Detección rápida: 2.º grado SUPERFICIAL vs PROFUNDO (capa, lecho, blanqueo, dolor, tracción del folículo, curación).",
   "SUPERFICIAL: dermis PAPILAR · AMPOLLAS · lecho ROJO intenso que BLANQUEA · MUY dolorosa · el pelo NO sale (tracción NEGATIVA) · cura sola en 2-3 SEMANAS · PROFUNDO: dermis RETICULAR · lecho BLANQUECINO que NO blanquea · MENOS dolor · el pelo SE ARRANCA (tracción POSITIVA) · NO reepiteliza → injerto.",
   ["Porqué: en la dermis reticular están los FOLÍCULOS con las CÉLULAS MADRE; si se queman no hay de dónde regenerar",
    "MIR 2026 #76: el 2.º profundo pierde sensibilidad, tiene más riesgo de infección y necesita injerto"], img=T3,
   det="Ampolla + blanquea + duele mucho + pelo no sale = 2.º superficial", mnemo="Cuanto más honda, menos duele.")
c2(D, T, "Quemadura de 3.er grado: capas, aspecto, dolor y evolución.",
   "TODO el espesor (epidermis + dermis + HIPODERMIS; músculo/fascia = «4.º grado») · SIN ampollas · NO DUELE (terminaciones nerviosas destruidas) · ESCARA blanca o grisácea, APERGAMINADA, tacto de CUERO · no cura sola.",
   [], img=T3)
c2(D, T, "Tratamiento de las quemaduras según la profundidad. ¿Qué es la bromelaína?",
   "1.er grado: HIDRATACIÓN · 2.º superficial: DESBRIDAR ampollas + curas TÓPICAS ANTIBACTERIANAS (SULFADIAZINA ARGÉNTICA, nitrofurazona, polihexanida) · 2.º PROFUNDO y 3.º: DESBRIDAMIENTO + INJERTO DE PIEL · BROMELAÍNA (Nexobrid®): desbridamiento ENZIMÁTICO que quita SELECTIVAMENTE el colágeno desnaturalizado por el calor.",
   ["Después: cirugía de secuelas (Z-plastias, colgajos, láser)", "El 13 dic faltó la bromelaína"], img=T3)
case(D, T + " caso", "Caso (propia) · Varón de 40 años rescatado de un incendio: quemaduras de 2.º grado en todo el brazo derecho y en toda la cara anterior del tronco, y eritema sin ampollas en la cara. ¿Superficie quemada y es quemado crítico? (Fallaste el 13 dic)",
     ["A) 27 %; sí es quemado crítico","B) 36 %; sí es quemado crítico","C) 27 %; no es quemado crítico","D) 18 %; no es quemado crítico"],
     "A) 27 % y SÍ crítico: brazo 9 + tronco anterior 18 = 27 % (la cara de 1.er grado NO cuenta); entre 14 y 60 años el umbral es > 25 % → 27 > 25.",
     ["Paso a paso: 1) suma solo 2.º y 3.º grado (9 + 18); 2) mira la edad (40 → umbral 25 %); 3) compara: 27 > 25 → crítico.",
      "❌ C (la que marcaste): el cálculo era bueno, pero 27 % SÍ supera el 25 %.", "❌ B: sumaría la cara (9 %), que es de 1.er grado.", "❌ D: olvida el brazo."],
     img=F1, pista="Primero quita el 1.er grado, luego compara con 25 % (14-60) o 15 % (< 14 o > 60).")
case(D, T + " caso", "Caso (MIR 2017 #207, reescrita) · Varón de 80 años, consciente y bien, que toca un cable de ALTA TENSIÓN: quemadura de 3.er grado en la mano derecha (0,2 %) y una pequeña lesión con «estallido» < 1 cm en el primer dedo del pie derecho. ¿Qué es lo correcto?",
     ["A) Curas con sulfadiazina en su centro de salud y revisión en 48 h","B) Traslado urgente medicalizado a una Unidad de Grandes Quemados tras estabilizarlo","C) Observación 8 h y alta si no empeora","D) Desbridar el dedo, abrir el túnel del carpo, sulfadiazina e ingreso en planta"],
     "B) UGQ: alto voltaje = daño INTERNO que no se ve (entrada en la mano, salida en el pie → la corriente cruzó el cuerpo, corazón incluido) → monitorizar.",
     ["❌ A y C: la poca superficie engaña: el riesgo son las arritmias y las lesiones profundas.", "❌ D: el tratamiento local pasa a segundo plano."],
     pista="Alto voltaje → UGQ aunque la quemadura sea mínima.")
case(D, T + " caso", "Caso (MIR 2019 #208, reescrita) · Albañil de 46 años con lesiones blanquecinas y rojas, sin ampollas, muy dolorosas en ambos pies tras trabajar con CEMENTO (óxido cálcico) que le entró en las botas. ¿Qué es lo correcto?",
     ["A) Química por ácido: neutralizar con un álcali y luego sulfadiazina","B) Química por álcali: lavado exhaustivo con agua, comprobar el pH, sulfadiazina argéntica y reevaluar","C) Reacción alérgica: corticoide tópico y antihistamínico","D) Hongos por las botas: antifúngico"],
     "B) Cemento = ÁLCALI → LAVADO con mucha agua (nunca neutralizar) → comprobar pH → sulfadiazina argéntica → reevaluar (las químicas siguen profundizando).",
     ["❌ A: el cemento no es ácido y NUNCA se neutraliza (libera calor).", "❌ C y D: la exposición laboral y las lesiones rojas y blancas indican quemadura química."])
save('cards_DG_T52_B3.json'); print(len(cards))
