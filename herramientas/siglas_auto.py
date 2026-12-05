# -*- coding: utf-8 -*-
COMUN = {"ECG": "electrocardiograma", "Rx": "radiografía", "TC": "tomografía computarizada", "RM": "resonancia magnética",
 "HTA": "hipertensión arterial", "TEP": "tromboembolismo pulmonar", "UCI": "unidad de cuidados intensivos", "RN": "recién nacido",
 "IAM": "infarto agudo de miocardio", "SCA": "síndrome coronario agudo", "VIH": "virus de la inmunodeficiencia humana",
 "IECA": "inhibidores de la enzima convertidora de angiotensina", "dB": "decibelios", "VPPB": "vértigo posicional paroxístico benigno"}
OR = dict(COMUN, **{"CAE": "conducto auditivo externo", "CAI": "conducto auditivo interno", "OMA": "otitis media aguda", "OMC": "otitis media crónica",
 "VIII": "VIII par craneal (vestibulococlear)", "PEATC": "potenciales evocados auditivos del tronco cerebral", "AD": "autosómica dominante",
 "TGV": "transposición de grandes vasos", "TGA": "transposición de grandes arterias", "CIA": "comunicación interauricular", "CIV": "comunicación interventricular", "DAP": "ductus arterioso persistente"})
CD = dict(COMUN, **{"FEVI": "fracción de eyección del VI (normal ≥ 50 %)", "IC": "insuficiencia cardiaca", "VI": "ventrículo izquierdo", "VD": "ventrículo derecho",
 "AD": "aurícula derecha", "MCH": "miocardiopatía hipertrófica", "MCD": "miocardiopatía dilatada", "MCR": "miocardiopatía restrictiva",
 "MCNDVI": "miocardiopatía no dilatada del VI", "MCAVD": "miocardiopatía arritmogénica del VD", "AL": "amiloidosis de cadenas ligeras",
 "TTR": "transtirretina", "IM": "insuficiencia mitral", "SAM": "movimiento sistólico anterior de la mitral", "HER2": "receptor 2 del factor de crecimiento epidérmico humano",
 "CIA": "comunicación interauricular", "CIV": "comunicación interventricular", "TGV": "transposición de grandes vasos", "TGA": "transposición de grandes arterias",
 "DAP": "ductus arterioso persistente"})
NM = dict(COMUN, **{"TVP": "trombosis venosa profunda", "VI": "ventrículo izquierdo"})
# 3 dic: OR T4 B2-B3 (tumores de cabeza y cuello)
OR.update({"VHS-1": "virus herpes simple tipo 1", "VEB": "virus de Epstein-Barr", "VPH": "virus del papiloma humano",
 "OSM": "otitis serosa media", "RT": "radioterapia", "QT": "quimioterapia", "BIO": "tratamiento biológico (anticuerpo dirigido)",
 "ECOG": "escala del estado general del paciente con cáncer (0 normal … 4 encamado)", "PD-L1": "proteína «freno» inmune que fabrica el tumor",
 "EGFR": "receptor del factor de crecimiento epidérmico", "5FU": "5-fluorouracilo", "TPF": "docetaxel + cisplatino + 5-fluorouracilo",
 "TNM": "Tumor, Nódulos (ganglios), Metástasis", "ORL": "otorrinolaringología", "N0": "sin ganglios afectados", "N+": "con ganglios afectados"})
# 4 dic: Neumo T1 Fisiología
NM.update({"CPT": "capacidad pulmonar total (≈ 5.800 ml)", "CV": "capacidad vital (≈ 4.600 ml)", "CVF": "capacidad vital forzada", "VR": "volumen residual (≈ 1.200 ml)",
 "CFR": "capacidad funcional residual (≈ 2.300 ml)", "CI": "capacidad inspiratoria (≈ 3.500 ml)", "VRI": "volumen de reserva inspiratorio (≈ 3.000 ml)", "VRE": "volumen de reserva espiratorio (≈ 1.100 ml)",
 "VT": "volumen corriente o tidal (≈ 500 ml)", "FEV1": "volumen espirado en el 1.er segundo", "IT": "índice de Tiffeneau = FEV1/CVF (normal ≈ 0,8; obstrucción < 0,7)",
 "FEF25-75": "flujo mesoespiratorio (normal ≥ 60 % del teórico)", "PEF": "pico de flujo espiratorio", "PIF": "pico de flujo inspiratorio", "PIM": "presión inspiratoria máxima", "PEM": "presión espiratoria máxima",
 "SNIP": "presión inspiratoria máxima en la nariz", "DLCO": "difusión pulmonar de monóxido de carbono", "PaO2": "presión arterial de O2 (normal > 80 mmHg)", "PaCO2": "presión arterial de CO2 (normal 35-45 mmHg)",
 "SaO2": "saturación arterial de O2", "FiO2": "fracción inspirada de O2 (aire = 0,21)", "D(A-a)O2": "gradiente alveoloarterial de O2 (normal < 15 mmHg en jóvenes)", "V/Q": "relación ventilación/perfusión",
 "Hb": "hemoglobina", "DPG": "2,3-difosfoglicerato", "CO": "monóxido de carbono", "CN": "cianuro", "HbCO": "carboxihemoglobina (> 5 % = intoxicación)", "SDRA": "síndrome de distrés respiratorio agudo",
 "TEP": "tromboembolismo pulmonar", "EPOC": "enfermedad pulmonar obstructiva crónica", "LCR": "líquido cefalorraquídeo", "PEEP": "presión positiva al final de la espiración",
 "SEPAR": "Sociedad Española de Neumología y Cirugía Torácica", "PaFi": "PaO2/FiO2 (normal 400-500)", "SvO2": "saturación venosa mixta de O2", "ELA": "esclerosis lateral amiotrófica", "IC": "insuficiencia cardiaca"})
