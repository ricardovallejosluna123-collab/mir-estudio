# -*- coding: utf-8 -*-
# Tarjetas OR T1 B1-B2 (30 nov). Ojo: los símbolos < y > del audiograma van como &lt; &gt;
D1="MIR::Otorrinolaringologia::(Top 01) T1 Oído::B1 Embriología y anatomía"
D2="MIR::Otorrinolaringologia::(Top 01) T1 Oído::B2 Fisiología, acumetría y audiometría"
D3="MIR::Otorrinolaringologia::(Top 01) T1 Oído::B2b Valores normales (por grupos)"
cards=[]
import json,os
def card(deck,tag,front,ans,body="",pista=None,det=None,mnemo=None,img=(),conc=(),siglas=()):
    b="<b>Respuesta:</b> <b>%s</b>"%ans
    if body: b+="<br>"+body
    for i in img: b+='<br><img src="%s">'%i
    if pista: b+="<br><br>🔑 <b>Pista del examen:</b> "+pista
    if det: b+="<br>⚡ <b>Detección rápida:</b> "+det
    if mnemo: b+="<br>🧠 <b>Mnemotecnia:</b> "+mnemo
    if conc or siglas:
        b+="<br><br><br><hr><b>📘 Conceptos de esta tarjeta</b><ul>"
        for k,v in conc: b+="<li><b>%s:</b> %s</li>"%(k,v)
        if siglas: b+="<li><b>Siglas:</b> "+"; ".join("<b>%s</b> = %s"%(k,v) for k,v in siglas)+"</li>"
        b+="</ul>"
    for s in (front,b):
        assert "\t" not in s and "\n" not in s
    cards.append((front,b,"OR_T1 "+tag,deck))

VAVO=[("VA","vía aérea: el sonido entra por el aire → CAE → tímpano → huesecillos → cóclea → nervio VIII (mide TODA la cadena)"),
      ("VO","vía ósea: el sonido hace vibrar el hueso del cráneo y llega directo a la cóclea, saltándose CAE, tímpano y huesecillos (mide solo cóclea + nervio)")]
S_VAVO=[("VA","vía aérea"),("VO","vía ósea"),("CAE","conducto auditivo externo")]
S_OD=[("OD","oído derecho"),("OI","oído izquierdo")]
HIPO=("Hipoacusia","pérdida de audición. De TRANSMISIÓN (conducción): falla el oído externo o medio, el sonido no llega bien a la cóclea. De PERCEPCIÓN (neurosensorial): falla la cóclea o el nervio.")


def save(name):
    json.dump(cards,open(name,'w',encoding='utf-8'),ensure_ascii=False)
