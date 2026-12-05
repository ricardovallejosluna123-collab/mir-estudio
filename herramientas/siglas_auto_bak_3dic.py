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
