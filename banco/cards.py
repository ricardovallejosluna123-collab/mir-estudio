import json
S=json.load(open('mixto-01.json'))
P={q['id']:q for q in S['preguntas']}
R={'q02':'C','q06':'B','q07':'A','q08':'A','q09':'A','q10':'A','q12':'A','q21':'D','q22':'B'}
DUD=['q03','q05','q11','q13','q16','q18','q19','q20','q24','q26','q27','q28']
X={
'q02':dict(k='Hipoxemia que NO corrige con O₂ al 100 % → SHUNT.',p=['La neumonía llena los alvéolos de exudado: esos alvéolos no ventilan.','La sangre que pasa por ellos sale sin oxigenar, dé lo que dé de O₂ (el O₂ no llega a ese alvéolo).','La difusión, el V/Q y la hipoventilación SÍ mejoran con O₂ → el que no mejora es el shunt.'],s='FiO2: fracción inspirada de O₂ · V/Q: ventilación/perfusión'),
'q06':dict(k='Hipercapnia + gradiente A-a NORMAL → HIPOVENTILACIÓN (falla el centro o la «bomba», no el pulmón).',p=['¿Hay hipercapnia? Sí (PaCO₂ 70) → algo ventila poco.','¿El gradiente A-a es normal? Sí → el pulmón intercambia bien.','Pulmón sano + ventila poco = hipoventilación (opioides, sedantes, neuromuscular).','V/Q, shunt y difusión tienen el gradiente AUMENTADO.'],s='A-a: gradiente alveoloarterial de O₂ · PaCO₂: presión arterial de CO₂'),
'q07':dict(k='Nefrótico en NIÑO sin datos atípicos → cambios mínimos → CORTICOIDES SIN biopsia.',p=['Niño de 2-6 años + nefrótico puro (sin hematuria, HTA, insuficiencia renal ni C3 bajo) = cambios mínimos casi seguro.','Por eso se trata de entrada con corticoides, sin biopsiar.','Biopsia solo si es corticorresistente o tiene datos atípicos.'],s='C3: fracción 3 del complemento'),
'q08':dict(k='Estenosis aórtica SEVERA + SÍNTOMAS → cambiar la válvula; anciano/frágil/alto riesgo → TAVI.',p=['¿Severa? Área 0,7 cm² (<1) y gradiente medio 50 (>40) → sí.','¿Síntomas? Síncope de esfuerzo → sí. Severa + síntomas = indicación de recambio, aunque la FEVI sea normal (por eso no vale «seguimiento»).','¿Cirugía o percutánea? 86 años y frágil → TAVI.','La valvuloplastia con balón solo es puente: la válvula se vuelve a estrechar.'],s='TAVI: implante percutáneo de válvula aórtica · FEVI: fracción de eyección del VI'),
'q09':dict(k='Criterios de Light: basta UNO → EXUDADO (prot. líq/suero >0,5 · LDH líq/suero >0,6 · LDH líq >2/3 del límite normal).',p=['Proteínas 0,7 → >0,5 → criterio cumplido.','LDH 0,8 → >0,6 → criterio cumplido.','Con uno basta → exudado. La glucosa no hace falta para clasificar.','IC y cirrosis dan TRASUDADOS (ningún criterio).'],s='LDH: lactato deshidrogenasa · IC: insuficiencia cardiaca'),
'q10':dict(k='Ampollas FLÁCIDAS + empieza en BOCA + Nikolsky + → PÉNFIGO VULGAR (antidesmogleína 3).',p=['¿Flácidas o tensas? Flácidas → la ampolla es intraepidérmica (frágil) → pénfigo.','¿Mucosas? Empezó en la boca → típico del pénfigo vulgar.','Nikolsky + (la piel se despega al frotar) → pénfigo.','Penfigoide = anciano, ampollas TENSAS, sin mucosas, Nikolsky −, anti-BP180.'],s='BP180: antígeno del penfigoide ampolloso'),
'q12':dict(k='Estable con sospecha ALTA de TEP → HBPM YA + angioTC, SIN dímero D.',p=['¿Estable o inestable? Estable → probabilidad clínica.','¿Sospecha alta? Sí → el dímero D no sirve (un negativo no descarta con sospecha alta).','Así que: dosis de HBPM ya + angioTC directa.','Dímero D = solo sospecha baja-media. Gammagrafía = solo si la angioTC está contraindicada.'],s='HBPM: heparina de bajo peso molecular · TEP: tromboembolismo pulmonar'),
'q21':dict(k='Taquicardia regular QRS estrecho ESTABLE → vagales → ADENOSINA. Inestable → cardioversión.',p=['¿Estable? TA 120/75 → sí.','Regular, QRS estrecho, sin P, inicio y fin bruscos = reentrada intranodal (TPSV).','1.º maniobras vagales; si fallan → adenosina en bolo rápido (o verapamilo).','La cardioversión eléctrica es solo para el paciente inestable.'],s='TPSV: taquicardia paroxística supraventricular · QRS: complejo ventricular del ECG'),
'q22':dict(k='Fibrosis pulmonar → RESTRICTIVO: FVC ↓, FEV1/FVC normal o ↑, DLCO ↓.',p=['Crepitantes «en velcro» + acropaquias → fibrosis pulmonar.','El pulmón rígido tiene poco volumen → FVC baja. Vacía rápido → FEV1/FVC normal o alto.','La membrana engrosada difunde mal → DLCO baja.','FEV1/FVC <0,7 = obstrucción (EPOC, asma): no encaja.'],s='FVC: capacidad vital forzada · FEV1: volumen espirado en el 1.er segundo · DLCO: capacidad de difusión del CO'),
'q03':dict(k='Melanoma localizado: factor pronóstico más importante → ESPESOR DE BRESLOW.',s=''),
'q05':dict(k='Taponamiento: tríada de Beck + PULSO PARADÓJICO. Kussmaul + knock → constrictiva.',s='PAS: presión arterial sistólica'),
'q11':dict(k='Presión diferencial amplia + pulso céler + Musset + soplo diastólico → INSUFICIENCIA AÓRTICA.',s='PAD: presión arterial diastólica'),
'q13':dict(k='Fiebre + rigidez + confusión + CK alta tras antipsicótico → SNM → suspender + dantroleno/bromocriptina.',s='SNM: síndrome neuroléptico maligno · CK: creatina cinasa'),
'q16':dict(k='«Espículas / plata / subepitelial / anti-PLA2R» → NEFROPATÍA MEMBRANOSA (1.ª causa de nefrótico en el adulto).',s='MBG: membrana basal glomerular · PLA2R: receptor de la fosfolipasa A2'),
'q18':dict(k='Asma leve → budesonida-formoterol A DEMANDA (ya NO salbutamol solo).',s='SABA: β2 de acción corta · GCI: glucocorticoide inhalado'),
'q19':dict(k='Pápula PERLADA + telangiectasias en la cara → CARCINOMA BASOCELULAR.',s='CBC: carcinoma basocelular'),
'q20':dict(k='Depresión mayor → ISRS de 1.ª elección.',s='ISRS: inhibidores selectivos de la recaptación de serotonina · IMAO: inhibidores de la monoaminooxidasa'),
'q24':dict(k='IC con FEVI ↓: los 4 pilares (ARNI/IECA, BB, ARM, iSGLT2) bajan la mortalidad; la FUROSEMIDA solo alivia síntomas.',s='ARNI: sacubitrilo-valsartán · BB: betabloqueante · ARM: antagonista mineralocorticoide · iSGLT2: glucosúricos'),
'q26':dict(k='Eritema nodoso → paniculitis SEPTAL SIN vasculitis.',s=''),
'q27':dict(k='Delirium tremens (48-72 h sin alcohol) → BENZODIACEPINAS + TIAMINA.',s=''),
'q28':dict(k='Anión gap = Na − (Cl + HCO₃). Diarrea → acidosis metabólica con AG NORMAL (hiperclorémica).',s='AG: anión gap'),
}
L='ABCD'
cards=[]
for qid in list(R)+DUD:
  q=P[qid]; x=X[qid]
  i=L.index(q['correcta'])
  front=f"<b>{q['tema']}</b><br><br>{q['enunciado']}<br><br>"+'<br>'.join(f"{L[j]}. {o}" for j,o in enumerate(q['opciones']))
  back=f"<b>{q['correcta']}. {q['opciones'][i]}</b><br><br>"
  if qid in R:
    back+=f"<i>En el banco marqué la {R[qid]}.</i><br><br><b>Paso a paso:</b><ol>"+''.join(f'<li>{s}</li>' for s in x['p'])+'</ol>'
  back+=f"{q['explicacion']}<br><br>🔑 <b>{x['k']}</b>"
  if x['s']: back+=f"<br><br><small><b>Conceptos de esta tarjeta:</b> {x['s']}</small>"
  back+="<br><small>Origen: banco mixto 1 (propia)</small>"
  cards.append(dict(qid=qid,tipo='fallada' if qid in R else 'dudosa',tema=q['tema'],clave=x['k'],front=front,back=back))
json.dump(cards,open('banco01_tarjetas.json','w'),ensure_ascii=False,indent=1)
print(len(cards))
