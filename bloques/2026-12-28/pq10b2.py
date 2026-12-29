# -*- coding: utf-8 -*-
import sys,re,os; RAIZ='/home/claude/mir-estudio'; sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"GABA":"ácido gamma-aminobutírico, el freno del cerebro","VCM":"volumen corpuscular medio (tamaño del glóbulo rojo)","GOT/GPT":"transaminasas (AST/ALT)","CK":"creatina quinasa, enzima del músculo","LDH":"lactato deshidrogenasa","ECG":"electrocardiograma"})
D="MIR::Psiquiatria::(Top 06) T10 Sustancias y adicciones::B02 Alcohol II complicaciones";T="PQ_T10 B2";RS=" reserva suspender_claude"
case(D,T+" caso fallo","Caso · Hombre de 58 años, alcohólico, ingresado por una neumonía. Le preguntan qué hizo ayer y cuenta con detalle una visita al puerto que nunca ocurrió. No recuerda el nombre del médico 5 minutos después de oírlo y no cree tener ningún problema. ¿Qué es lo más adecuado?",
 ["A) Tiamina a dosis altas","B) Haloperidol intramuscular","C) Donepezilo","D) Benzodiacepinas de vida media larga"],"A) TIAMINA (vitamina B1) a dosis altas: es un síndrome de KORSAKOFF.",
 ["Paso 1: no graba lo nuevo (olvida el nombre a los 5 minutos) = amnesia ANTERÓGRADA","Paso 2: rellena el hueco inventando = CONFABULACIÓN","Paso 3: no cree tener nada = ANOSOGNOSIA. Alcohólico + las 3 = Korsakoff","B) fue tu respuesta: inventar NO es delirar ni alucinar. No hay voces ni agitación, así que el antipsicótico no arregla nada","C) se descarta: es para el Alzheimer","D) se descarta: es para la abstinencia; aquí no hay temblor, sudor ni taquicardia"],
 pista="Alcohólico que INVENTA lo que no recuerda → Korsakoff → tiamina.")
c2(D,T+" duda","WERNICKE y KORSAKOFF: ¿qué les falta a los dos y cómo los distingues?","A los dos les falta TIAMINA (B1). WERNICKE: agudo; confusión + OJOS + ATAXIA. KORSAKOFF: crónico; amnesia + CONFABULA + no se da cuenta.",
 ["Los dos dañan los TUBÉRCULOS MAMILARES (diencéfalo)","Wernicke = problema de CUERPO (ojos y marcha). Korsakoff = problema de MEMORIA","Mismo tratamiento: tiamina a dosis altas. Korsakoff: irreversible en el 50 %","Dato extra: en el alcohólico, tiamina ANTES (o a la vez) que la glucosa, porque quemar glucosa gasta la poca B1 que queda"],img=["PQ_T10_cuadro_wernicke_korsakoff.png"],
 mnemo="De Claude: Korsakoff es el protagonista de «Memento», que además se INVENTA los recuerdos.",trampa="La tríada confusión + ojos + ataxia es la de WERNICKE, no la de Korsakoff.")
c2(D,T+" duda","Signos neurológicos: ¿qué es la ATAXIA? ¿Y la OFTALMOPLEJÍA, el NISTAGMO y la DISARTRIA?","ATAXIA: falta de COORDINACIÓN, sin perder fuerza. Anda con las piernas abiertas y tambaleándose, como un borracho.",
 ["Suele fallar el CEREBELO, que afina los movimientos","Oftalmoplejía: el ojo no se mueve bien (músculos paralizados)","Nistagmo: los ojos dan sacudidas rítmicas solos","Disartria: habla mal ARTICULADA, «pastosa»"],
 trampa="Ataxia no es parálisis: tiene fuerza, pero no la dirige.")
case(D,T+" caso duda","Caso · Hombre de 25 años con una intoxicación alcohólica, muy AGITADO, que intenta agredir al personal. Respira bien y la glucemia es normal (70-100 mg/dl). ¿Qué fármaco es el más adecuado para sedarlo?",
 ["A) Diazepam intravenoso","B) Clometiazol oral","C) Haloperidol intramuscular","D) Naloxona intravenosa"],"C) HALOPERIDOL intramuscular.",
 ["Es un antipsicótico: bloquea la dopamina y calma con menos riesgo de frenar la respiración","A) se descarta: la benzodiacepina se SUMA al alcohol y deprime la respiración","B) se descarta: es para la abstinencia grave","D) se descarta: bloquea opiáceos; puede ayudar en el COMA alcohólico, igual que la hemodiálisis","El resto es SINTOMÁTICO (MIR): hidratar, vigilar respiración y conciencia, suero glucosado"],
 pista="BORRACHO agitado → haloperidol. En ABSTINENCIA → benzodiacepina.")
c2(D,T+" duda repe","ALUCINOSIS alcohólica y DELIRIUM TREMENS: di las diferencias en alucinaciones, conciencia, sudor y taquicardia, cuándo aparece, mortalidad y tratamiento.","ALUCINOSIS: OYE voces, conciencia CLARA, SIN sudor ni taquicardia, BEBIENDO, no mata, antipsicóticos. DELIRIUM TREMENS: VE bichos, conciencia ALTERADA, CON sudor y taquicardia, SIN beber, 5 %, benzodiacepinas.",
 ["Alucinosis: SÍ se asocia a consumo elevado; voces que INSULTAN o de contenido sexual (MIR); puede acabar en delirio (MIR)","Delirium tremens: desde el 3.er-4.º día sin beber; fiebre, microzoopsias, riesgo de convulsiones (MIR)"],img=["PQ_T10_tabla3_delirium_alucinosis.png"],
 mnemo="De Claude: alucinosis = la RADIO puesta. Delirium tremens = «Bichos» de Pixar, sudando y sin saber qué día es.")
case(D,T+" caso repe","Caso (MIR 2022 #93, reescrita) · Hombre de 35 años ingresado por una fractura. Al 2.º día está nervioso y tiembla. Dice que apenas bebe, pero su esposa cuenta que toma mucha cerveza a diario desde hace 3 años. Al día siguiente está muy ansioso, dice incoherencias y está desorientado. ¿Tratamiento más adecuado?",
 ["A) Benzodiacepinas de vida media corta y betabloqueantes","B) Benzodiacepinas de vida media larga y carbamacepina","C) Benzodiacepinas de vida media corta y clozapina","D) Benzodiacepinas de vida media larga y clometiazol"],"D) Benzodiacepinas de vida LARGA + CLOMETIAZOL: es un DELIRIUM TREMENS.",
 ["3.er día sin beber + temblor + desorientado = delirium tremens","Las dos aumentan el GABA y sustituyen al alcohol que falta","Vida larga: diazepam, clordiacepóxido. Bajan poco a poco","Clometiazol: derivado de la tiamina, sedante y anticonvulsivante","Además: rehidratar y vitaminas. Anticonvulsivantes solo si ya tenía antecedentes","C) la clozapina FACILITA las convulsiones · A) el betabloqueante solo tapa el pulso · B) la carbamacepina es un antiepiléptico"],
 pista="Ingresado que se desorienta al 3.er día → pregunta a la familia si BEBE.")
c2(D,T+" duda","ALCOHOL y CORAZÓN: joven sin cardiopatía con palpitaciones la mañana después de una borrachera y fibrilación auricular en el ECG. ¿Cómo se llama? ¿Qué otras 2 lesiones da el alcohol?","CORAZÓN DE DÍA DE FIESTA. Además: miocardiopatía DILATADA e HIPERTENSIÓN.",
 ["Miocardiopatía dilatada: por años de consumo, no por una noche","Beriberi: falta CRÓNICA de tiamina, no una borrachera"])
# RESERVA
case(D,T+RS+" caso","Caso · En un hombre de 55 años bebedor importante, ¿cuál de estos hallazgos es MENOS esperable?",
 ["A) Volumen corpuscular medio de 106 fl (normal 80-100)","B) Cociente GOT/GPT de 2,5","C) Osteoporosis","D) Hipertiroidismo"],"D) HIPERtiroidismo: el alcohol da HIPOtiroidismo (MIR).",
 ["Sangre: anemia con VCM alto (MIR), neutropenia, trombopenia","Hueso: 1.ª causa de osteoporosis en VARONES","Hormonas: hipotiroidismo, cortisol alto, atrofia testicular y amenorrea (MIR)","Músculo: miopatía con CK y LDH altas; la aguda es proximal"],pista="MENOS esperable → V o F en cada opción.")
c2(D,T+RS,"ALCOHOL y aparato DIGESTIVO: ¿qué cociente de transaminasas es típico y de qué 3 cosas es la 1.ª causa?","GOT/GPT > 2 (MIR). 1.ª causa de CIRROSIS, de PANCREATITIS CRÓNICA y, por gastritis erosiva, de HEMORRAGIA digestiva en alcohólicos.",
 ["También: reflujo, Mallory-Weiss (desgarro del esófago por vomitar), varices, gastritis crónica atrófica","Malabsorción: B12, fólico y grasas","Encefalopatía por el hígado: otra causa de confusión","Pulmón: neumonía por aspiración","Cáncer: boca, faringe, esófago, estómago, hígado, colon, recto y mama"])
c2(D,T+RS,"Alcohólico convencido de que su mujer le es INFIEL, sin pruebas. ¿Qué es y se atribuye al alcohol? ¿Qué otros trastornos psiquiátricos da el alcohol?","CELOTIPIA: muy frecuente en alcohólicos, pero NO se considera causada por el alcohol.",
 ["Depresión inducida: mejora tras unas semanas SIN beber; se pueden dar antidepresivos","Ansiedad y FOBIA SOCIAL (MIR)","Empeora las psicosis y las psicosis afectivas"])
c2(D,T+RS,"ALCOHOL y sistema NERVIOSO: además de Wernicke-Korsakoff, ¿qué 5 complicaciones da?","Hematoma SUBDURAL (caídas), POLINEUROPATÍA, temblor, degeneración CEREBELOSA y DEMENCIA.",
 ["Polineuropatía mixta y distal: la más frecuente en varones; 5-15 % de los alcohólicos","Demencia alcohólica: la tóxica más frecuente","Temblor fino de manos y lengua","Raras: mielinólisis pontina (protuberancia) y Marchiafava-Bignami (cuerpo calloso)"])
save(RAIZ+'/bloques/2026-12-28/cards_PQ_T10_B2.json')
print(len(cards),'activas',len([c for c in cards if 'reserva' not in c[2]]))
for f,b,t,d in cards:
    for i in re.findall('src="([^"]+)"',f+b): assert os.path.exists(RAIZ+'/media/'+i),i
