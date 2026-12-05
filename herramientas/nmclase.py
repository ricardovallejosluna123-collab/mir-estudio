# -*- coding: utf-8 -*-
# Deuda: extras de la clase de Neumo (Irene Casado) para temas ya estudiados: TEP B1-B2 (clínica y diagnóstico) y EPOC (corticoides en la agudización).
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.NM)
TEP = "MIR::Neumologia::(Top 05) T6 Tromboembolismo pulmonar::B1-B2 Clinica y diagnostico"
EPOC = "MIR::Neumologia::(Top 04) T4 EPOC::10_Exacerbaciones"
T = "NM_T6 clase"
PR = "🎓 Profesora (clase NM): "
c2(TEP, T, "Enfermedad tromboembólica venosa (ETEV): las 4 entidades y manejo de la TROMBOFLEBITIS SUPERFICIAL.",
   "ETEV = TROMBOFLEBITIS SUPERFICIAL, TVP, TEP y TEP INESTABLE (masivo). Tromboflebitis superficial (safena): FRÍO + AINE; si es MUY EXTENSA → anticoagular.",
   [], pista=PR + "cuánto de extensa no está claro, «por eso lo pueden preguntar».",
   siglas=[("TVP / TEP", "trombosis venosa profunda / tromboembolismo pulmonar"), ("AINE", "antiinflamatorios no esteroideos")])
c2(TEP, T, "TVP: cuándo se anticoagula según la localización (suprapoplítea, infrapoplítea, ilíaca).",
   "SUPRAPOPLÍTEA (poplítea, femoral, ilíaca) → SIEMPRE anticoagular. INFRAPOPLÍTEA → solo si es MUY SINTOMÁTICA. ILÍACA → anticoagular + VIGILANCIA HOSPITALARIA 24-48 h (la de más riesgo de TEP).",
   [], siglas=[("TVP / TEP", "trombosis venosa profunda / tromboembolismo pulmonar")])
c2(TEP, T, "TEP masivo: por qué mata (fisiopatología dibujada en clase).",
   "Trombo en el TRONCO de la pulmonar → DILATACIÓN de cavidades DERECHAS → el TABIQUE se desplaza hacia el VI → el VI se llena mal → FE baja → SHOCK CARDIOGÉNICO.",
   [], siglas=[("VI / FE", "ventrículo izquierdo / fracción de eyección")])
c2(TEP, T, "TEP: clínica «FRECUENTE» (sensible) vs clínica «TÍPICA» (específica).",
   "FRECUENTE: disnea, dolor torácico, taquipnea y TAQUICARDIA (sin taquicardia, piensa en otra cosa salvo bradicardizantes). TÍPICA: DISNEA SÚBITA (en el MIR = TEP o neumotórax), DESDOBLAMIENTO FIJO del 2.º ruido, SOPLO SISTÓLICO «chirriante» (patognomónico), S1Q3T3.",
   [], img=["NM_T6_fig2_ECG_S1Q3T3.png"], pista=PR + "la taquicardia tiene alto valor predictivo: un TEP sin taquicardia es raro.")
c2(TEP, T, "TEP: qué significan la HEMOPTISIS con FEBRÍCULA y el SÍNCOPE.",
   "Hemoptisis + febrícula en sospecha de TEP = INFARTO PULMONAR. SÍNCOPE = TEP de ALTO RIESGO.", [])
c2(TEP, T, "TEP: radiografía de tórax (signos que han caído en el MIR y el que nunca ha caído).",
   "Normal o inespecífica. Típicos: JOROBA DE HAMPTON (infiltrado triangular subpleural = infarto) y signo de WESTERMARK (oligoemia, «agujero negro»). La AMPUTACIÓN HILIAR nunca ha caído (muy difícil de ver).", [], img=["NM_T6_fig1_Westermark.png"])
c2(TEP, T, "TEP: probabilidad BAJA vs ALTA según la profesora y qué prueba pedir en cada caso.",
   "BAJA = factor de riesgo DÉBIL (tabaco, anticonceptivos, inmovilidad/viaje largo) + clínica solo «frecuente» → D-DÍMERO (negativo DESCARTA; positivo → angioTC). ALTA = factor FUERTE (CÁNCER —páncreas, estómago—, CIRUGÍA traumatológica, TROMBOFILIAS: déficit de proteína C/S, SAF) y/o clínica «típica» → ANGIOTC DIRECTO.",
   [], img=["NM_T6_fig6_algoritmo_dx.png", "NM_T6_fig3_angioTC.png"], siglas=[("SAF", "síndrome antifosfolípido"), ("angioTC", "tomografía con contraste de las arterias pulmonares")])
c2(TEP, T, "TEP: escala PESI baja → ¿qué permite?",
   "PESI BAJO → MANEJO EXTRAHOSPITALARIO (sale como opción verdadera/falsa; nunca ha sido el centro de una pregunta).",
   [], siglas=[("PESI", "Pulmonary Embolism Severity Index (escala pronóstica del TEP)")])
c2(EPOC, "NM_T4 clase", "Agudización de EPOC: los «4 mandamientos» de los corticoides (pregunta MIR real 2021-23).",
   "Vía ORAL preferida (la IV no es más eficaz) · DOSIS MÍNIMA eficaz 0,5-1 mg/kg/día (p. ej. PREDNISONA 40 mg/día) · pauta CORTA de 5 DÍAS (rango 5-14) · SIN pauta descendente (solo hay supresión del eje a partir de ~3 semanas).",
   [], mnemo="«Oral, Poca, Pronto se acaba, Sin bajar».", siglas=[("EPOC", "enfermedad pulmonar obstructiva crónica"), ("IV", "intravenosa")])
save('cards_nmclase.json')
print(len(cards))
