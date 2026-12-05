import json
Q={}
def q(k,tema,enun,ops,cor,exp): Q[k]=dict(tema=tema,origen="propia",enunciado=enun,opciones=ops,correcta=cor,explicacion=exp)
q('c1','Cardiología · Pericardio','Varón de 28 años con dolor torácico pleurítico desde hace 2 días, tras un catarro, que mejora al sentarse inclinado hacia delante. Roce pericárdico. ECG: ascenso del ST cóncavo en casi todas las derivaciones con descenso del PR. Troponina normal y ecocardiograma sin derrame. ¿Cuál es el tratamiento?',
 ['Ingreso y corticoides a dosis altas','AAS o AINE a dosis altas + colchicina','Anticoagulación con heparina','Pericardiocentesis diagnóstica'],'B',
 'Pericarditis aguda (probablemente viral) sin datos de mal pronóstico → tratamiento ambulatorio con AAS o ibuprofeno a dosis altas + colchicina (la colchicina reduce las recurrencias). Los corticoides son de 2.ª línea porque aumentan las recurrencias. No se anticoagula (riesgo de hemopericardio) y sin derrame no hay nada que drenar.')
q('c2','Cardiología · Pericardio','Mujer de 60 años con cáncer de pulmón y disnea progresiva. TA 85/60 mmHg, FC 120 lpm, ingurgitación yugular y tonos cardiacos apagados. ¿Qué signo esperas encontrar?',
 ['Pulso paradójico: caída de la PAS >10 mmHg en la inspiración','Signo de Kussmaul con «knock» pericárdico','Pulso bisferiens','Soplo diastólico en foco aórtico'],'A',
 'Taponamiento cardiaco: tríada de Beck (hipotensión + ingurgitación yugular + tonos apagados) + PULSO PARADÓJICO. El signo de Kussmaul y el «knock» pericárdico son de la pericarditis CONSTRICTIVA. Tratamiento del taponamiento: pericardiocentesis urgente.')
q('c3','Cardiología · Valvulopatías','Mujer de 86 años, frágil, con síncopes de esfuerzo. Soplo sistólico eyectivo en foco aórtico irradiado a carótidas y segundo ruido muy débil. Ecocardiograma: área valvular 0,7 cm², gradiente medio 50 mmHg y FEVI conservada. ¿Cuál es la actitud?',
 ['Seguimiento con ecocardiograma anual, porque la FEVI está conservada','Valvuloplastia aórtica con balón como tratamiento definitivo','Recambio valvular quirúrgico','Implante percutáneo de prótesis aórtica (TAVI)'],'D',
 'Estenosis aórtica SEVERA (área <1 cm², gradiente medio >40) y SINTOMÁTICA (síncope) → hay que cambiar la válvula, aunque la FEVI sea normal. En una anciana frágil o de alto riesgo quirúrgico → TAVI. La valvuloplastia con balón solo sirve como puente, porque la válvula se reestenosa.')
q('c4','Cardiología · Valvulopatías','Varón de 45 años con pulsos «saltones», TA 160/45 mmHg, balanceo de la cabeza con cada latido y soplo diastólico decreciente en el borde esternal izquierdo. ¿Cuál es el diagnóstico?',
 ['Estenosis aórtica','Miocardiopatía hipertrófica obstructiva','Insuficiencia aórtica crónica severa','Estenosis mitral'],'C',
 'Presión diferencial muy amplia (PAS alta y PAD baja) + pulso céler (de Corrigan) + signo de Musset (balanceo de la cabeza) + soplo DIASTÓLICO decreciente = insuficiencia aórtica crónica severa. La estenosis aórtica da pulso débil y tardío y soplo sistólico; la estenosis mitral, retumbo diastólico en el ápex.')
q('c5','Cardiología · Valvulopatías','Mujer de 50 años con estenosis mitral reumática moderada-severa y fibrilación auricular. ¿Qué tratamiento anticoagulante indicas?',
 ['Acenocumarol (antivitamina K) con INR 2-3','Apixabán','AAS','Dabigatrán'],'A',
 'En la estenosis mitral moderada-severa (y en las prótesis mecánicas) SOLO sirven los antivitamina K (acenocumarol o warfarina). Los ACOD (apixabán, dabigatrán, rivaroxabán, edoxabán) no están indicados en esos casos. El AAS no previene el ictus de la FA.')
q('c6','Cardiología · Taquiarritmias','Varón de 72 años, hipertenso y diabético, con fibrilación auricular paroxística no valvular y función renal normal. ¿Qué haces para prevenir el ictus?',
 ['Nada: la FA paroxística tiene menos riesgo embólico','Anticoagular con un ACOD','Antiagregar con AAS','Anticoagular solo si los episodios duran más de 48 horas'],'B',
 'CHA2DS2-VA: edad 65-74 (1) + HTA (1) + diabetes (1) = 3 → anticoagular. El tipo de FA (paroxística, persistente o permanente) NO cambia la indicación: el riesgo embólico es similar. En la FA no valvular se prefieren los ACOD a los antivitamina K. El AAS no se usa para prevenir el ictus en la FA.')
q('c7','Cardiología · Taquiarritmias','Mujer de 30 años con palpitaciones de inicio y fin bruscos. TA 120/75 mmHg. ECG: taquicardia regular de QRS estrecho a 180 lpm sin ondas P visibles. Las maniobras vagales no funcionan. ¿Cuál es el siguiente paso?',
 ['Cardioversión eléctrica','Amiodarona intravenosa','Adenosina intravenosa en bolo rápido','Digoxina intravenosa'],'C',
 'Taquicardia regular de QRS estrecho en paciente ESTABLE = probable taquicardia por reentrada intranodal → 1.º maniobras vagales, 2.º ADENOSINA en bolo rápido (o verapamilo). La cardioversión eléctrica se reserva para el paciente inestable.')
q('c8','Cardiología · Insuficiencia cardiaca','Paciente con insuficiencia cardiaca y FEVI del 30 %. ¿Qué fármaco mejora los síntomas pero NO ha demostrado reducir la mortalidad?',
 ['Sacubitrilo-valsartán','Bisoprolol','Dapagliflozina','Furosemida'],'D',
 'Los 4 pilares que reducen la mortalidad en la IC con FEVI deprimida: ARNI (sacubitrilo-valsartán) o IECA/ARA II, betabloqueante, antagonista mineralocorticoide (espironolactona/eplerenona) e iSGLT2 (dapagliflozina/empagliflozina). Los diuréticos de asa (furosemida) alivian la congestión pero no cambian el pronóstico.')
q('n1','Neumología · Fisiología (T1)','Varón de 50 años con neumonía bilateral extensa. PaO2 de 55 mmHg que apenas mejora con oxígeno al 100 %. ¿Cuál es el mecanismo de la hipoxemia?',
 ['Hipoventilación alveolar','Cortocircuito (shunt)','Alteración de la difusión','Disminución de la FiO2'],'B',
 'La hipoxemia que NO se corrige con O2 al 100 % es la del SHUNT: la sangre pasa por alvéolos llenos de exudado y no ventilados, así que más oxígeno no llega a ella. El desequilibrio V/Q, la difusión y la hipoventilación sí mejoran con O2.')
q('n2','Neumología · Fisiología (T1)','Mujer de 25 años encontrada somnolienta tras tomar opioides. Gasometría arterial basal: PaO2 55 mmHg, PaCO2 70 mmHg y gradiente alveoloarterial de O2 normal. ¿Cuál es el mecanismo?',
 ['Shunt','Desequilibrio ventilación/perfusión','Alteración de la difusión','Hipoventilación alveolar'],'D',
 'HIPERCAPNIA + gradiente A-a NORMAL = HIPOVENTILACIÓN: el pulmón está sano y lo que falla es el centro respiratorio (opioides). En el shunt, el V/Q y la difusión el gradiente A-a está AUMENTADO.')
q('n3','Neumología · Pleura','Derrame pleural con cociente de proteínas líquido/suero de 0,7 y cociente de LDH líquido/suero de 0,8. ¿Cómo se clasifica?',
 ['Trasudado por insuficiencia cardiaca','Trasudado por cirrosis','Exudado','No se puede clasificar sin la glucosa del líquido'],'C',
 'Criterios de Light: es EXUDADO si cumple al menos uno: proteínas líquido/suero >0,5; LDH líquido/suero >0,6; o LDH del líquido >2/3 del límite superior normal en suero. Aquí cumple dos. La IC y la cirrosis dan trasudados.')
q('n4','Neumología · TEP (T6)','Varón de 60 años, hemodinámicamente estable, con sospecha clínica ALTA de TEP (escala de Wells alta). ¿Qué haces?',
 ['Pedir dímero D y, si es negativo, descartar el TEP','Administrar HBPM y hacer una angioTC, sin pedir dímero D','Gammagrafía de ventilación/perfusión como primera prueba','Angiografía pulmonar directamente'],'B',
 'Lo de hoy: paciente ESTABLE con sospecha ALTA → HBPM ya + angioTC, SIN dímero D (con sospecha alta un dímero D negativo no descarta). El dímero D es para la sospecha baja-media. La gammagrafía, solo si la angioTC está contraindicada; la angiografía casi no se usa.')
q('n5','Neumología · EPOC','Varón de 68 años con EPOC grave estable, exfumador. PaO2 basal de 53 mmHg en dos gasometrías separadas 3 semanas. ¿Qué tratamiento aumenta su supervivencia?',
 ['Corticoides orales crónicos','Teofilina','Oxigenoterapia crónica domiciliaria al menos 15-16 h al día','Mucolíticos'],'C',
 'En la EPOC solo aumentan la supervivencia dejar de fumar y la OXIGENOTERAPIA CRÓNICA DOMICILIARIA cuando PaO2 ≤55 mmHg (o 56-59 con cor pulmonale, poliglobulia o arritmias), en fase estable, al menos 15-16 h al día. Los corticoides orales crónicos están contraindicados por sus efectos adversos.')
q('n6','Neumología · Asma','Paciente con asma leve, con síntomas una vez por semana. Según las guías actuales (GINA/GEMA), ¿cuál es el tratamiento preferente?',
 ['Salbutamol a demanda como único tratamiento','Montelukast diario','Tiotropio','Budesonida-formoterol a demanda'],'D',
 'Ya no se recomienda el salbutamol (SABA) solo, porque se asocia a más exacerbaciones graves y muertes. Lo preferente en el asma leve es un corticoide inhalado con formoterol a demanda (budesonida-formoterol), que trata a la vez la inflamación y el broncoespasmo.')
q('n7','Neumología · Fisiología / intersticiales','Varón de 66 años con disnea progresiva, crepitantes «en velcro» en las bases y acropaquias. ¿Qué espirometría y DLCO esperas?',
 ['FEV1/FVC <0,7 con DLCO normal','FEV1/FVC <0,7 con DLCO baja','FVC baja, FEV1/FVC normal o alto y DLCO baja','FVC normal y DLCO alta'],'C',
 'Clínica de fibrosis pulmonar → patrón RESTRICTIVO: la FVC baja y el cociente FEV1/FVC es normal o alto (el pulmón rígido vacía rápido) + DLCO BAJA por el engrosamiento de la membrana. El FEV1/FVC <0,7 es la obstrucción (EPOC, asma). Con enfisema la DLCO baja; con asma es normal.')
q('n8','Neumología · Fisiología (T1)','¿Qué mecanismo explica la mayoría de las hipoxemias del EPOC y del asma, y sí mejora con oxígeno?',
 ['Desequilibrio ventilación/perfusión','Shunt','Hipoventilación alveolar pura','Alteración de la difusión'],'A',
 'El desequilibrio V/Q es la causa MÁS FRECUENTE de hipoxemia (EPOC, asma, TEP) y corrige con O2. Cursa con gradiente A-a aumentado. El shunt no corrige con O2; la hipoventilación pura tiene el gradiente normal.')
q('d1','Dermatología · Melanoma','Melanoma de extensión superficial en la espalda, extirpado y sin metástasis. ¿Cuál es el factor pronóstico más importante?',
 ['Nivel de Clark','Espesor de Breslow','Diámetro de la lesión','Color de la lesión'],'B',
 'En el melanoma localizado, el factor pronóstico más importante es el ESPESOR DE BRESLOW (en milímetros, desde la granulosa hasta la célula tumoral más profunda). También decide los márgenes de la cirugía y si se hace biopsia del ganglio centinela. El nivel de Clark ya no se usa.')
q('d2','Dermatología · Ampollosas','Mujer de 50 años con erosiones orales dolorosas desde hace 2 meses y después ampollas flácidas en el tronco que se rompen con facilidad. Signo de Nikolsky positivo. ¿Cuál es el diagnóstico y su anticuerpo?',
 ['Penfigoide ampolloso; anti-BP180','Dermatitis herpetiforme; antitransglutaminasa','Epidermólisis ampollosa adquirida; anticolágeno VII','Pénfigo vulgar; antidesmogleína 3'],'D',
 'Ampollas FLÁCIDAS (intraepidérmicas) + empieza en la BOCA + Nikolsky positivo = PÉNFIGO VULGAR, con anticuerpos contra la desmogleína 3. El penfigoide da ampollas TENSAS en ancianos, sin mucosas y con Nikolsky negativo.')
q('d3','Dermatología · Tumores','Varón de 70 años, agricultor, con una pápula perlada de bordes con telangiectasias en el ala nasal, de crecimiento lento y que a veces sangra. ¿Cuál es el diagnóstico?',
 ['Carcinoma basocelular','Carcinoma epidermoide','Queratosis seborreica','Melanoma nodular'],'A',
 'Pápula PERLADA con TELANGIECTASIAS, de crecimiento lento, en la cara = CARCINOMA BASOCELULAR, el cáncer de piel más frecuente. Casi nunca metastatiza, pero invade localmente. En zonas faciales delicadas o recidivas se usa la cirugía de Mohs.')
q('d4','Dermatología · Paniculitis','Mujer de 25 años con nódulos rojos y dolorosos en la cara anterior de las piernas, que no se ulceran, tras una faringitis. ¿Qué mostrará la biopsia?',
 ['Vasculitis leucocitoclástica','Paniculitis lobulillar con vasculitis','Paniculitis septal sin vasculitis','Dermatitis de interfase'],'C',
 'Eritema nodoso: nódulos dolorosos PRETIBIALES que no se ulceran ni dejan cicatriz. Es la paniculitis más frecuente: SEPTAL SIN vasculitis. Causas: infección estreptocócica (la más frecuente), sarcoidosis, fármacos, embarazo y enfermedad inflamatoria intestinal. La paniculitis lobulillar con vasculitis es el eritema indurado de Bazin (que sí se ulcera).')
q('p1','Psiquiatría · Litio','Varón de 55 años con trastorno bipolar estable con litio. Su médico le añade hidroclorotiazida para la HTA. A las 2 semanas presenta temblor grueso, ataxia, diarrea y confusión. ¿Cuál es la causa más probable?',
 ['Hiponatremia aislada por la tiazida','Síndrome serotoninérgico','Intoxicación por litio por menor eliminación renal','Recaída maníaca'],'C',
 'Las TIAZIDAS, los IECA/ARA II y los AINE disminuyen la eliminación renal del litio y SUBEN la litemia. El temblor GRUESO, la ataxia, la clínica digestiva y la confusión son de intoxicación (el temblor fino es un efecto adverso habitual). Enlace con HTA: a un paciente con litio, evita las tiazidas.')
q('p2','Psiquiatría · Antipsicóticos','Varón de 30 años con esquizofrenia que empieza haloperidol. A los 4 días: fiebre de 40 °C, rigidez «en tubo de plomo», confusión, sudoración y CK de 15.000. ¿Cuál es la actitud?',
 ['Suspender el antipsicótico, soporte y dantroleno o bromocriptina','Subir la dosis de haloperidol','Ciproheptadina','Biperideno como único tratamiento'],'A',
 'Síndrome neuroléptico maligno: fiebre + rigidez + alteración de la conciencia + disautonomía + CK muy alta, al iniciar o subir un antipsicótico. Se suspende el fármaco y se da soporte, más dantroleno (relaja el músculo) o bromocriptina (agonista dopaminérgico). La ciproheptadina es para el síndrome serotoninérgico; el biperideno, para la distonía aguda.')
q('p3','Psiquiatría · Depresión','Mujer de 35 años con un episodio depresivo mayor moderado y sin otras enfermedades. ¿Cuál es el tratamiento farmacológico de elección?',
 ['Antidepresivo tricíclico','ISRS (por ejemplo, sertralina)','Benzodiacepina','IMAO'],'B',
 'Los ISRS son de primera elección por su eficacia y buena tolerancia. Los tricíclicos son igual de eficaces pero tienen más efectos adversos (anticolinérgicos, cardiotoxicidad, letales en sobredosis). Las benzodiacepinas no son antidepresivas. Los IMAO son de última línea por sus interacciones (crisis hipertensiva con la tiramina).')
q('p4','Psiquiatría · Alcohol','Varón de 50 años, gran bebedor, ingresado hace 3 días por una fractura. Presenta agitación, desorientación, alucinaciones visuales de insectos, temblor, fiebre y taquicardia. ¿Cuál es el tratamiento?',
 ['Haloperidol en monoterapia','Disulfiram','Naltrexona','Benzodiacepinas + tiamina'],'D',
 'Delirium tremens: aparece a las 48-72 h de dejar el alcohol, con alucinaciones visuales (zoopsias), agitación e hiperactividad autonómica (fiebre, taquicardia). Se trata con BENZODIACEPINAS (diazepam, o lorazepam si hay hepatopatía) + TIAMINA, que se da antes de la glucosa para prevenir el Wernicke. El haloperidol solo baja el umbral convulsivo. El disulfiram y la naltrexona son para la deshabituación.')
q('r1','Nefrología · Glomerulonefritis','Niño de 4 años con edemas palpebrales, proteinuria de 5 g/día y albúmina de 1,8 g/dL. Función renal y complemento normales, sin hematuria. ¿Cuál es la actitud?',
 ['Biopsia renal antes de tratar','Corticoides sin biopsia previa','Ciclofosfamida','Solo IECA'],'B',
 'Síndrome nefrótico en un NIÑO sin datos atípicos (sin hematuria, ni HTA, ni insuficiencia renal, con complemento normal) = enfermedad de CAMBIOS MÍNIMOS → corticoides de entrada, SIN biopsia. Solo se biopsia si es corticorresistente o tiene datos atípicos.')
q('r2','Nefrología · Glomerulonefritis','Varón de 55 años con síndrome nefrótico. En la biopsia: engrosamiento difuso de la membrana basal con «espículas» en la tinción de plata y depósitos subepiteliales. ¿Cuál es el diagnóstico y el anticuerpo característico?',
 ['Nefropatía IgA; depósitos de IgA en el mesangio','Enfermedad de cambios mínimos; fusión de los podocitos','Nefropatía membranosa; anticuerpos anti-PLA2R','Glomerulonefritis membranoproliferativa; C3 bajo'],'C',
 'La causa más frecuente de síndrome nefrótico en el adulto es la NEFROPATÍA MEMBRANOSA: espículas en la plata + depósitos subepiteliales + anti-PLA2R (forma primaria). Pista: «espículas / plata / anti-PLA2R → membranosa». Busca siempre un tumor en mayores de 50-60 años.')
q('r3','Nefrología · Potasio','Paciente con insuficiencia renal crónica, K de 7,8 mEq/L y en el ECG ondas T picudas con QRS ancho. ¿Cuál es la primera medida?',
 ['Gluconato cálcico intravenoso','Resinas de intercambio iónico','Furosemida','Hemodiálisis'],'A',
 'Con cambios en el ECG lo PRIMERO es el GLUCONATO CÁLCICO: estabiliza la membrana del miocardio en minutos, aunque no baja el K. Después se mete el K en la célula (insulina + glucosa, salbutamol, bicarbonato si hay acidosis) y por último se elimina (resinas, diuréticos, diálisis).')
q('r4','Nefrología · Ácido-base','Varón de 40 años con diarrea profusa desde hace 5 días. pH 7,28, HCO3 14 mEq/L, PaCO2 29 mmHg, Na 140 y Cl 115 mEq/L. ¿Qué trastorno tiene?',
 ['Acidosis metabólica con anión gap aumentado','Alcalosis metabólica','Acidosis respiratoria','Acidosis metabólica con anión gap normal (hiperclorémica)'],'D',
 'pH bajo con HCO3 bajo = acidosis metabólica (la PaCO2 baja es la compensación). Anión gap = Na − (Cl + HCO3) = 140 − (115 + 14) = 11 → NORMAL. Acidosis con anión gap normal e hipercloremia = pérdida de bicarbonato por DIARREA (o acidosis tubular renal). El anión gap aumentado es de la cetoacidosis, la acidosis láctica, la insuficiencia renal y los tóxicos.')
order='c1 n1 d1 p1 c2 n2 r1 c3 n3 d2 c4 n4 p2 c5 n5 r2 c6 n6 d3 p3 c7 n7 r3 c8 n8 d4 p4 r4'.split()
pre=[]
for i,k in enumerate(order,1):
  x=dict(Q[k]); x['id']='q%02d'%i; pre.append(x)
from collections import Counter
print(len(pre),Counter(x['correcta'] for x in pre))
doc=dict(titulo='Banco mixto 1 · Cardio, Neumo, Derma, Psiquiatría y Nefro',fecha='Mar 24 nov',orden=2,minutos=42,
 asignaturas='Cardiología 8 · Neumología 8 · Dermatología 4 · Psiquiatría 4 · Nefrología 4 (todas propias, en modo examen)',preguntas=pre)
json.dump(doc,open('mixto-01.json','w'),ensure_ascii=False,indent=1)
