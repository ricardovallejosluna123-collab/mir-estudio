# -*- coding: utf-8 -*-
# NM T5 Asma B3 (corregido 9 dic, 8/10): fármacos, escalones GINA 2025, AIR/MART, control, situaciones especiales.
import sys; sys.path.insert(0,'/root/.claude/skills/synced/8a965aa0-d109-4f5e-a305-27d7d4eed514_93b10cc4-043b-4e80-85a0-174d2ca6a16e/bloque-mir/scripts')
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.NM)
lib2.AUTO.update({"CI": "corticoide inhalado", "SABA": "β2-agonista de acción corta", "LABA": "β2-agonista de acción larga",
    "LAMA": "antimuscarínico de acción larga", "ARL": "antagonista del receptor de leucotrienos", "AIR": "Anti-Inflammatory Reliever (rescate antiinflamatorio)",
    "MART": "Maintenance And Reliever Therapy (mismo inhalador de mantenimiento y rescate)", "GINA": "Global Initiative for Asthma",
    "GEMA": "Guía Española para el Manejo del Asma", "IgE": "inmunoglobulina E", "IL": "interleucina", "TSLP": "linfopoyetina estromal tímica",
    "AINE": "antiinflamatorio no esteroideo", "ASA": "ácido acetilsalicílico", "PEF": "pico de flujo espiratorio", "FEV1": "volumen espirado en el primer segundo"})
D = "MIR::Neumologia::(Top 05) T5 Asma::B3 Tratamiento de mantenimiento"
T = "NM_T5 B3"
c2(D, T, "Asma: los 3 grupos de fármacos (controladores, de rescate y terapias añadidas), con el fármaco fundamental de cada uno.",
   "CONTROLADORES (diarios, antiinflamatorios): el CI (± LABA o ARL) · RESCATE (a demanda): SABA o combo formoterol + CI · AÑADIDAS (asma grave): LAMA (tiotropio) y biológicos.",
   ["Profesora: TODO asmático debe tener CI, sea de mantenimiento o de rescate (desde 2019)", "En el asma NUNCA se da un LABA solo sin CI"])
c2(D, T, "Corticoides en el asma: los inhalados (cuáles y efectos adversos típicos) y las DOS únicas situaciones en que se usan corticoides orales.",
   "CI: budesonida, fluticasona, beclometasona, ciclesonida → DISFONÍA y CANDIDIASIS orofaríngea (MIR), sin supresión suprarrenal. ORALES solo en la CRISIS y en el ESCALÓN 5 cuando se probó todo.",
   ["Enjuagarse la boca tras el CI", "IV (hidrocortisona, metilprednisolona) en crisis graves", "Corticoide oral NUNCA como paso intermedio en consulta (distractor típico)"])
c2(D, T, "Formoterol: qué tipo de fármaco es y por qué puede usarse como rescate.",
   "Es un LABA (≈ 12 h) pero con INICIO DE ACCIÓN EN MINUTOS → sirve como controlador Y como rescate, siempre combinado con CI.",
   ["Es el LABA preferido por la GINA", "Base de las terapias AIR y MART"])
c2(D, T, "Antileucotrienos, cromonas y tiotropio en el asma: cómo actúan y cuándo se usan.",
   "ANTILEUCOTRIENOS (montelukast): en desuso, NUNCA en MONOTERAPIA (MIR) · CROMONAS: estabilizan la membrana del MASTOCITO, NO broncodilatan (MIR) · TIOTROPIO (LAMA): añadido en el asma grave (escalón 5).",
   ["Antileucotrienos: pacientes que no pueden o no quieren CI y tríada ASA; siempre como complemento", "Cromonas (cromoglicato, nedocromil): 2.ª opción en asma ocupacional o alérgica",
    "Ipratropio (anticolinérgico corto): en las crisis graves"])
c2(D, T, "Biológicos del asma grave: diana y fenotipo de omalizumab, anti-IL5, dupilumab y tezepelumab.",
   "OMALIZUMAB (anti-IgE): alérgico con IgE > 100 UI/ml (MIR 2013 #51) · MEPOLIZUMAB/RESLIZUMAB (anti-IL5) y BENRALIZUMAB (anti-receptor IL5): eosinofílico · DUPILUMAB (anti-IL4/IL13): T2 · TEZEPELUMAB (anti-TSLP): incluso no T2.",
   ["Omalizumab: subcutáneo mensual, dosis según la IgE", "Asma neutrofílica: azitromicina (inmunomodulador)", "Profesora: biológicos en segunda vuelta"])
c2(D, T, "Tratamiento de inicio del asma: en qué escalón empezar según los síntomas (los 4 supuestos de la tabla). (Te faltó el tratamiento del 4.º supuesto el 9 dic)",
   "0-1 vez/mes → escalón 1 · ≥ 2 veces/mes → escalón 2 · a diario o despertares ≥ 1/semana → escalón 3 · graves o DEBUT CON EXACERBACIÓN → CICLO CORTO DE CORTICOIDE ORAL (5-7 días) + escalón 4 o 5.",
   ["Siempre: evitar desencadenantes, vacuna antigripal anual y tratar la rinitis"], img=["NM_T5_tabla2_tratamiento_inicio.png"])
c2(D, T, "Terapias AIR y MART del asma: qué es cada una, en qué escalones de la GINA 2025 se prefieren y su beneficio.",
   "AIR = formoterol + CI a dosis bajas SOLO A DEMANDA (escalones 1-2, sin tratamiento diario) · MART = formoterol + CI PAUTADO 2 veces al día Y como rescate con el MISMO inhalador (escalones 3-4-5).",
   ["AIR reduce un 65 % las exacerbaciones y las visitas a urgencias frente al rescate con SABA",
    "Profesora: el escalón 1 es el más preguntable (cambió en 2019)"], mnemo="«AIR = aire solo cuando falta (a demanda) · MART = Mantenimiento + Rescate».")
c2(D, T, "Escalones GINA 2025 del asma (1 a 5): tratamiento preferido de cada uno, su alternativa y qué se AÑADE en el escalón 5. (Te faltó el escalón 5 el 9 dic)",
   "1-2: formoterol + CI bajas A DEMANDA (AIR) · 3: formoterol + CI BAJAS pautado (MART) · 4: formoterol + CI MEDIAS (MART) · 5: formoterol + CI ALTAS + AÑADIR LAMA + REMITIR a asma grave para estudiar FENOTIPO → BIOLÓGICO.",
   ["Alternativas: E1 SABA tomando CI cada vez · E2 CI bajas pautado ± ARL con SABA · E3 LABA + CI bajas con SABA (MIR 2012 #62) · E4 LABA + CI medias ± ARL · E5 LABA + CI altas + LAMA",
    "LAMA no en < 6 años; corticoide oral a dosis bajas solo como ÚLTIMA opción", "Escalón 4: síntomas diarios pero hace su vida · Escalón 5: le impiden hacer su vida (profesora)",
    "Antes de subir: comprobar ADHERENCIA y TÉCNICA inhalatoria",
    "GEMA 5.5: 6 escalones (el 6 = biológico según fenotipo); base CI, rescate SABA"],
   img=["NM_T5_fig5_escalones_GINA2025.png"], mnemo="Resumen de la profesora: base CI · 1-2 solo rescate con el combo · desde 3, LABA + CI pautado · 3→5 sube el CI (baja, media, alta) · 5: LAMA + biológico.")
c2(D, T, "Grados de control del asma (controlada, parcial, incontrolada) y qué hacer en cada uno.",
   "CONTROLADA (síntomas y rescate ≤ 2/semana, sin limitación ni despertares, PEF o FEV1 > 80 %) → mantener y BAJAR tras 3 meses · PARCIAL (1-2 datos en una semana) → mantener o subir · INCONTROLADA (≥ 3 datos en la misma semana) → SUBIR 1-2 escalones.",
   ["Profesora: tabla poco rentable, no suele caer", "Remisión clínica = ≥ 12 meses sin síntomas ni exacerbaciones; completa = además sin hiperrespuesta ni inflamación"],
   img=["NM_T5_tabla3_grados_control.png"])
c2(D, T, "Asma en situaciones especiales: embarazo, ejercicio, niños, asma por AINE y asma laboral.",
   "EMBARAZO: tratar lo necesario (el mal control es peor), CI de elección BUDESONIDA; los β2 (tocolíticos) solo si el CI no basta · EJERCICIO: formoterol + CI antes o durante · NIÑOS: CI de 1.ª línea · AINE: antileucotrienos · LABORAL: alejar de la exposición.",
   ["Embarazo: 1/3 mejora, 1/3 empeora, 1/3 igual; mínima dosis eficaz; si está bien controlada, desescalar retirando PRIMERO el LABA (MIR 2018 #139)",
    "Laboral sin poder alejarse: β2-agonistas o ARL"])
case(D, T + " caso", "Caso (MIR 2018 #139, reescrita) · Mujer de 29 años con asma bien controlada desde hace meses con fluticasona/salmeterol (CI + LABA) cada 12 h y terbutalina a demanda. Descubre que está embarazada de 5 semanas. ¿Qué es lo más correcto?",
     ["A) Cambiar fluticasona/salmeterol por budesonida/formoterol a la misma dosis", "B) Suspender fluticasona/salmeterol y dejar solo salbutamol a demanda",
      "C) Suspender fluticasona/salmeterol y mantener solo montelukast", "D) Retirar fluticasona/salmeterol y mantener solo budesonida a dosis medias"],
     "D) Desescalar: retirar el LABA y dejar CI solo con BUDESONIDA.",
     ["Paso a paso: está BIEN controlada → toca bajar un escalón; en el embarazo lo primero que se retira es el β2 (tocolítico, taquicardizante); el CI con más experiencia es la budesonida.",
      "❌ A: cambia de fármaco pero no desescala; mantiene el LABA sin necesidad.", "❌ B: dejarla sin CI = mal control, que es más dañino que la medicación.",
      "❌ C: el montelukast nunca en monoterapia."])
case(D, T + " caso", "Caso (clase) · Mujer de 28 años con asma leve que usaba su rescate un par de veces al mes. Desde hace 2 meses tiene síntomas a diario y limitación importante para el ejercicio, con buena técnica y adherencia. ¿Qué es lo más adecuado?",
     ["A) Aumentar la dosis del SABA a demanda", "B) Añadir montelukast al CI a dosis bajas", "C) Pasar a formoterol + CI pautado, manteniendo el rescate", "D) Iniciar corticoides orales a dosis bajas de forma mantenida"],
     "C) Subir de escalón: LABA (formoterol) + CI PAUTADO.",
     ["Síntomas a diario = al menos escalón 3 → LABA + CI pautado.",
      "❌ A: «pan para hoy y hambre para mañana» (profesora).", "❌ B: antileucotrienos en desuso.", "❌ D: corticoide oral solo en la crisis o en el escalón 5."])
save('cards_NM_T5_B3.json'); print(len(cards))
