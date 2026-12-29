# -*- coding: utf-8 -*-
import sys,re,os; RAIZ='/home/claude/mir-estudio'; sys.path[:0]=[RAIZ+'/herramientas']
from lib2 import *
import lib2
lib2.AUTO.update({"GGT":"gamma-glutamil transpeptidasa, enzima del hígado","VCM":"volumen corpuscular medio (tamaño del glóbulo rojo)","CDT":"transferrina deficiente en carbohidratos","GOT/GPT":"transaminasas (AST/ALT)","ALDH":"acetaldehído deshidrogenasa","TC":"tomografía computarizada","MALT":"cuestionario de cribado del alcoholismo","CAGE":"cuestionario de cribado del alcoholismo","AUDIT":"cuestionario de cribado del alcoholismo"})
D="MIR::Psiquiatria::(Top 06) T10 Sustancias y adicciones::B03 Alcohol III tratamiento";T="PQ_T10 B3";RS=" reserva suspender_claude"
case(D,T+" caso duda repe","Caso (MIR 2024 #48, reescrita) · Hombre de 52 años, ya DESINTOXICADO de una dependencia al alcohol. Pide un fármaco para no recaer y MANTENERSE abstinente dentro de su programa. ¿Cuál está indicado?",
 ["A) Vareniclina","B) Nalmefeno","C) Tiamina","D) Acamprosato"],"D) ACAMPROSATO: frena el glutamato y mantiene la abstinencia.",
 ["El olor, ver beber o los bares activan el glutamato, que despierta las ganas: el acamprosato lo bloquea","B) se descarta: nalmefeno es para REDUCIR el consumo en quien aún bebe","A) se descarta: vareniclina es para el TABACO","C) se descarta: tiamina previene el Wernicke, no quita las ganas"],
 pista="MANTENER → acamprosato. REDUCIR → nalmefeno.")
case(D,T+" caso duda","Caso · Hombre de 60 años con CIRROSIS alcohólica descompensada, ingresado por una hemorragia. A las 30 horas tiene temblor, sudor, taquicardia y ansiedad. ¿Qué tratamiento eliges?",
 ["A) Diazepam oral a dosis altas","B) Lorazepam y tiamina","C) Haloperidol intramuscular","D) Clordiacepóxido y disulfiram"],"B) LORAZEPAM + TIAMINA: abstinencia en un hepatópata.",
 ["30 horas sin beber + hiperactividad vegetativa = ABSTINENCIA","Fármaco de elección: BENZODIACEPINAS (MIR). El lorazepam apenas depende del hígado (el manual: «no tiene metabolismo hepático»)","A) se descarta: el diazepam se ACUMULA en el cirrótico","C) se descarta: no trata la causa y facilita las convulsiones","D) se descarta: el clordiacepóxido se acumula y el disulfiram está prohibido en la hepatopatía","SIEMPRE con tiamina, para prevenir el Wernicke"],
 pista="Abstinencia + hígado malo → LORAZEPAM.")
case(D,T+" caso duda","Caso · Hombre de 45 años que, 24 horas después de dejar de beber, hace una crisis CONVULSIVA generalizada. Cede con diazepam intravenoso. TC craneal normal. ¿Qué haces con los antiepilépticos? (MIR)",
 ["A) Empezar valproato oral y mantenerlo durante 1 año","B) Empezar levetiracetam de por vida","C) No necesita antiepiléptico de mantenimiento","D) Empezar fenitoína hasta que deje de beber"],"C) NO necesita antiepiléptico de mantenimiento.",
 ["La crisis la causó la ABSTINENCIA, no una epilepsia","Se corta con DIAZEPAM intravenoso y se trata la abstinencia con benzodiacepinas","A), B) y D) se descartan: tratan una epilepsia que no tiene"],pista="Convulsión por abstinencia RESUELTA → nada más.")
c2(D,T,"MARCADORES del alcoholismo: ¿cuál es muy sensible, cuál bastante específico y cuál las dos cosas y detecta RECAÍDAS? (MIR)","GGT: muy SENSIBLE. VCM: bastante ESPECÍFICO. CDT: las DOS, y DETECTA recaídas.",
 ["Sensible: si está enfermo, casi siempre sale alto. Específico: si sale alto, casi seguro que es por eso","El alcohol es la 1.ª causa de VCM alto (normal 80-100 fl) (MIR)","Además: GOT/GPT > 2 y triglicéridos altos"],img=["PQ_T10_cuadro_marcadores.png"],
 mnemo="De Claude: GGT = Gran red. VCM = Verdadero. CDT = Campeón De Todo.")
c2(D,T,"DISULFIRAM: ¿cómo actúa, qué nota el paciente si bebe y en quién está CONTRAINDICADO? (MIR 2013 #171, MIR 2012 #234)","Bloquea la ALDH: se acumula ACETALDEHÍDO. Prohibido en CARDIOPATÍA, EMBARAZO y HEPATOPATÍA.",
 ["Si bebe: enrojecimiento, hipotensión, palpitaciones, náuseas, visión borrosa, ansiedad","Es un AVERSIVO: se empieza al menos 3 días después de la última copa","CIANAMIDA: igual, pero SÍ se puede dar si el hígado está mal"],
 mnemo="De Claude: el anillo maldito. Mientras lo llevas, beber te castiga.",trampa="Tras un infarto → ningún aversivo. Sirven naltrexona, acamprosato o nalmefeno.")
c2(D,T+" repe","Fármacos ANTI-CRAVING (quitan las ganas de beber): ¿cómo actúa y para qué sirve cada uno: NALTREXONA, ACAMPROSATO y NALMEFENO? (MIR)","NALTREXONA: antagonista opiáceo, quita el PLACER. ACAMPROSATO: glutamato, MANTENER. NALMEFENO: modulador opiáceo, REDUCIR.",
 ["Naltrexona: contraindicada en HEPATOPATÍA","Acamprosato: el que queda si el hígado está mal. Se evita si falla el riñón (dato extra)","Nalmefeno: bebedor de alto riesgo que aún no lo deja"],img=["PQ_T10_cuadro_deshabituacion.png"],
 det="Hígado mal → ni disulfiram ni naltrexona. Corazón mal → ni disulfiram ni cianamida.")
c2(D,T+" repe","ABSTINENCIA alcohólica: ¿cuándo empieza, cuándo es máxima, cuándo mejora y en qué 4 casos se INGRESA? (MIR)","Empieza a las 4-12 HORAS, pico a las 48 HORAS, mejora al 4.º-5.º DÍA.",
 ["Ingreso: DELIRIUM TREMENS","Ingreso: otra enfermedad médica o psiquiátrica","Ingreso: delirium PREVIO","Ingreso: SIN apoyo familiar ni social","Las leves, en casa","Clínica: temblor de manos, insomnio, náuseas, MIDRIASIS, sudor, ansiedad, alucinaciones pasajeras, convulsiones (MIR), hipoglucemia"],
 det="Temblor + sudor + midriasis a las 12-48 horas de dejar de beber → benzodiacepinas + tiamina.")
# RESERVA
c2(D,T+RS,"DIAGNÓSTICO del alcoholismo: ¿cómo se hace, qué cuestionarios hay y qué separa al bebedor moderado del que abusa? (MIR)","Es CLÍNICO. Lo que los separa: la proporción de CALORÍAS de la dieta que vienen del alcohol (MIR).",
 ["Cribado: CAGE, AUDIT, Múnich (MALT)","Prevención: entrevista para cuantificar, cuestionario, GGT, VCM y GOT/GPT, grupos de autoayuda"])
c2(D,T+RS,"DESHABITUACIÓN del alcohol: ¿cuánto dura, en qué se basa y qué porcentaje sigue sin beber más de un año? (MIR)","De 6 MESES a 1 AÑO como mínimo. Base PSICOSOCIAL. El 50 % sigue abstinente más de un año (MIR).",
 ["Grupos de autoayuda y seguimiento médico y psiquiátrico frecuente","Muchos la mantienen de por vida","Los fármacos solo ayudan: aversivos y anti-craving"])
save(RAIZ+'/bloques/2026-12-28/cards_PQ_T10_B3.json')
print(len(cards),'activas',len([c for c in cards if 'reserva' not in c[2]]))
for f,b,t,d in cards:
    for i in re.findall('src="([^"]+)"',f+b): assert os.path.exists(RAIZ+'/media/'+i),i
