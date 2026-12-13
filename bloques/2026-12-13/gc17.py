# -*- coding: utf-8 -*-
# GC T17 express (corregido 13 dic): 11/13; teóricas incompletas 1 (estatinas) y 6 (O'Sullivan, SGB = cultivo); dudosas 8 y 12 (acertadas).
import sys,glob; sys.path.insert(0,glob.glob('/root/.claude/skills/synced/*/bloque-mir/scripts')[0])
from lib2 import *
import lib2
lib2.AUTO.update({"CIR":"crecimiento intrauterino restringido","IECA":"inhibidores de la enzima convertidora de angiotensina","ARA-II":"antagonistas del receptor de angiotensina II",
 "ACOD":"anticoagulantes orales de acción directa","HBPM":"heparina de bajo peso molecular","AINE":"antiinflamatorios no esteroideos","IVE":"interrupción voluntaria del embarazo",
 "SGB":"estreptococo del grupo B","TSH":"tirotropina","VHB":"virus de la hepatitis B","VIH":"virus de la inmunodeficiencia humana","DES":"dietilestilbestrol","RPM":"rotura prematura de membranas",
 "LDL":"lipoproteínas de baja densidad","IgG":"inmunoglobulina G","IgM":"inmunoglobulina M","Hb":"hemoglobina","Hto":"hematocrito","FR":"factores de riesgo"})
D="MIR::Ginecologia::(Top 25) T17 Farmacos y embarazo::Express"; T="GC_T17 express"
c2(D,T,"Fármacos en el embarazo: qué significa CATEGORÍA X, cuáles son los 4 de la regla MIRA y qué hipolipemiante es también X.",
 "X = contraindicado SIEMPRE (ningún beneficio lo justifica) · MIRA: Metotrexato, Isotretinoína (y derivados de la vitamina A), Ribavirina, Andrógenos · También X: ESTATINAS.",
 ["Isotretinoína: no buscar embarazo hasta ≥ 1 mes después de suspenderla (Libro Gordo, MIR 2018 #41)",
  "Metotrexato en el ectópico: no quedarse embarazada en los 4 meses siguientes (profesora)",
  "Estatinas → si hace falta tratar: colestiramina, gemfibrozilo o ácido nicotínico (MIR 2020 #38)",
  "El 13 dic no recordaste el hipolipemiante: son las ESTATINAS"],
 img=["GC_T17_mnemo_MIRA.png"], mnemo="«Antes de dar estos datos, MIRA si está embarazada» (manual AMIR).")
c2(D,T,"Categorías de riesgo de fármacos en el embarazo (FDA): qué define la A, B, C, D y X.",
 "A: SIN riesgo demostrado en ensayos controlados en HUMANOS · B: bien en animales, SIN estudios en humanos · C: no se puede descartar el riesgo · D: riesgo fetal DEMOSTRADO (se usa si el beneficio lo justifica) · X: contraindicado siempre.",
 ["Así lo preguntó el MIR 2011 #199: la A exige ensayos en humanos",
  "D frente a X: en la D el beneficio materno PUEDE compensar; en la X nunca",
  "Enfoque MIR (manual): más que memorizar efectos, saber QUÉ USAR en su lugar y QUÉ VACUNAS están prohibidas"])
c2(D,T,"Vacunas en el embarazo: cuáles se ponen a TODA gestante (y la tos ferina, cuándo y por qué), cuáles están PROHIBIDAS y qué hacer si se pone una viva por accidente.",
 "Indicadas: GRIPE y COVID (en época) + TOS FERINA sem 28-32 · Prohibidas = VIVAS ATENUADAS: sarampión, rubéola, parotiditis (triple vírica), varicela, polio oral SABIN, fiebre amarilla · Accidental: NO es motivo de IVE.",
 ["Tos ferina en el 3.er T: la madre fabrica IgG, que CRUZA la placenta → inmunidad PASIVA del recién nacido (MIR 2020 #47)",
  "Semana: manual 28-32; el Libro Gordo dice 27-36",
  "Permitidas si hay indicación: inactivadas (polio SALK, neumococo, meningococo, hepatitis A, rabia…), recombinante (hepatitis B) y toxoide (tétanos)",
  "Vacuna accidental viva → tranquilizar y control normal (MIR 2015 #192)"],
 img=["GC_T17_mnemo_SARA_vacunas.png"], mnemo="SARA que es RUBIA SABE que PARA ir a VENEZUELA se pone falda AMARILLA. SaBin por Boca.")
c2(D,T,"Gestante hipertensa: 4 antihipertensivos PROHIBIDOS, 4 PERMITIDOS y por qué el bloqueo renina-angiotensina da oligoamnios.",
 "Prohibidos: IECA, ARA-II, DIURÉTICOS, ATENOLOL (malformaciones, oligoamnios, CIR) · Permitidos: LABETALOL, ALFA-METILDOPA, HIDRALAZINA, NIFEDIPINO.",
 ["Por qué: el feto necesita el sistema renina-angiotensina para formar el riñón y orinar → bloqueado no orina → OLIGOAMNIOS",
  "Alfa-metildopa aparece como distractor «peligroso» en el MIR 2018 #41: es SEGURA"],
 img=["GC_T17_semaforo_farmacos.png"])
c2(D,T,"Embarazo: anticoagulante y antidiabético de elección, y por qué el dicumarínico está prohibido.",
 "Anticoagular → HEPARINA (HBPM), segura porque NO cruza la placenta · NUNCA dicumarínicos (Sintrom) ni ACOD · Diabetes → INSULINA (la metformina tampoco es teratógena).",
 ["Dicumarínicos: CRUZAN la placenta → CONDRODISPLASIA PUNCTATA, anomalías faciales, abortos, CIR",
  "Antidiabéticos orales contraindicados, SALVO la metformina (MIR)",
  "Corticoide para madurar el pulmón (< 35 sem): dexametasona o betametasona, porque SÍ cruzan (profesora)",
  "Ojo: en la clase la profesora dice que la heparina «atraviesa» la placenta; el manual dice lo correcto: NO la cruza"])
c2(D,T,"Embarazo: antiepilépticos (si se suspenden, los 2 más seguros, los 2 que dan defectos del tubo neural) y estabilizadores en la bipolar.",
 "NO suspender · Más seguros: LEVETIRACETAM y LAMOTRIGINA · Tubo neural: VALPROICO y CARBAMAZEPINA · Bipolar: LAMOTRIGINA (único estabilizador sin riesgo teratógeno) u OLANZAPINA; LITIO → anomalía de EBSTEIN.",
 ["Fenitoína → malformaciones craneofaciales y de los dedos",
  "Así lo preguntó el MIR 2020 #119: mujer en EDAD FÉRTIL con epilepsia mioclónica juvenil bien controlada con valproico → CAMBIARLO (teratógeno y daña el neurodesarrollo: autismo, discapacidad intelectual)",
  "Así lo preguntó el MIR 2023 #53: bipolar en el embarazo → olanzapina; MIR 2025 #76 → lamotrigina",
  "Litio también: bocio y fisura palatina"],
 siglas=[("Ebstein","válvula tricúspide desplazada hacia el ventrículo derecho")])
c2(D,T,"Antibióticos en el embarazo: cuáles son SEGUROS y cuáles están CONTRAINDICADOS.",
 "Seguros: PENICILINAS, CEFALOSPORINAS, MACRÓLIDOS (salvo eritromicina-estolato), fosfomicina, clindamicina, metronidazol (pautas fraccionadas), isoniacida, etambutol · Contraindicados: QUINOLONAS, TETRACICLINAS, SULFAMIDAS, ESTREPTOMICINA, rifampicina, ác. nalidíxico, griseofulvina, primaquina, eritromicina-estolato.",
 ["Tetraciclinas → hueso y dientes manchados · Sulfamidas → hemólisis, kernícterus · Estreptomicina → ototoxicidad · Eritromicina-estolato → hepatotóxica para la MADRE",
  "Valorar riesgo/beneficio: aminoglucósidos (salvo estreptomicina), cloranfenicol (síndrome gris), vancomicina",
  "Gentamicina sale como distractor «peligroso» en el MIR 2018 #41: no es la contraindicada"])
c2(D,T,"Embarazo: analgésico de elección y riesgos de los AINE; asma; y qué dan el DES, el misoprostol, el ondansetrón y el alcohol.",
 "PARACETAMOL (AINE: 1.er T abortos; desde la SEM 32 cierre del DUCTUS, oligoamnios, hemorragia) · Asma: NO dejarla sin tratar → budesonida + salbutamol inhalados · DES → adenocarcinoma de células claras de vagina/cérvix en la HIJA · Misoprostol → aborto · Ondansetrón 1.er T → labio leporino · Alcohol → síndrome alcohólico fetal.",
 ["Asma en el embarazo: MIR 2014 #186",
  "Seguros además: metoclopramida, antiácidos, bromocriptina, digoxina, flecainida",
  "Síndrome alcohólico fetal: micrognatia, blefarofimosis, epicanto, retraso mental, cardiopatías"])
c2(D,T,"DETECCIÓN RÁPIDA · Fármaco en el embarazo → malformación o efecto típico (8 parejas que el MIR repite).",
 "LITIO → Ebstein · DICUMARÍNICOS → condrodisplasia punctata · VALPROICO/CARBAMAZEPINA → tubo neural · FENITOÍNA → craneofacial y dedos · IECA/ARA-II → oligoamnios · TETRACICLINAS → dientes y hueso · AINE ≥ sem 32 → cierre del ductus · DES → adenocarcinoma de células claras (hija).",
 [], img=["GC_T17_semaforo_farmacos.png"], pista="Ve la malformación en el enunciado → busca el fármaco de su pareja.")
c2(D,T,"Control del embarazo: qué se hace en la semana 24-28, en la 28 si la madre es Rh negativo, en la 28-32 y en la 36.",
 "Sem 24-28: O'SULLIVAN (cribado de diabetes gestacional) · Sem 28: ANTI-D si Rh − · Sem 28-32: vacuna de TOS FERINA · Sem 36: CULTIVO (cribado) de SGB.",
 ["1.er T: serologías de rubéola, sífilis, VHB y VIH; urocultivo; TSH antes de la sem 10",
  "2.º T: VIH solo si hay FR · 3.er T: serologías de VHB y VIH",
  "O'Sullivan: 50 g sin ayunas, glucemia a la hora ≥ 140 mg/dL → curva de 100 g (2 o más valores alterados = diabetes gestacional)",
  "El 13 dic olvidaste el O'Sullivan y escribiste «dar SGB»: en la 36 se hace un CULTIVO vaginorrectal; si es positivo, antibiótico en el parto"],
 img=["GC_T17_control_embarazo.png"])
c2(D,T,"Suplementos y valores en el embarazo: ácido fólico, yodo, hierro, TSH objetivo y radiación segura.",
 "Ácido fólico 400 µg/día, de 1 mes ANTES hasta el final del 1.er T (defectos del tubo neural) · Yodo 200 µg/día en zonas pobres · Hierro solo si Hb < 11 g/dL o Hto < 33 % · TSH < 2,5 (1.er T) y < 3 (2.º-3.er T), cribado antes de la sem 10 · Radiación < 10 rad: no daña (Rx de tórax posible desde el 1.er T).",
 ["El manual pone yodo «200 mg»: errata, son MICROgramos",
  "Hipotiroidismo: levotiroxina si es clínico, o subclínico con anticuerpos positivos",
  "10 rad = 100 mGy"])
case(D,T+" caso","Caso (MIR 2020 #38, reescrita) · Mujer de 33 años con hipercolesterolemia familiar heterocigota (LDL 235 mg/dL; normal < 116), embarazada de 6 semanas. Trae varios hipolipemiantes propuestos. ¿Cuál está CONTRAINDICADO porque su riesgo fetal demostrado supera cualquier beneficio? (Acertaste dudando el 13 dic)",
 ["A) Ácido nicotínico","B) Gemfibrozilo","C) Simvastatina","D) Colestiramina"],
 "C) SIMVASTATINA: las estatinas son categoría X.",
 ["Paso a paso: «riesgo demostrado que supera cualquier beneficio» = definición de categoría X → de la lista, la única X es la estatina.",
  "❌ A) Ácido nicotínico: se puede usar si hace falta tratar (no es X).",
  "❌ B) Gemfibrozilo: también es una alternativa en el embarazo.",
  "❌ D) Colestiramina: resina que NO se absorbe → la más segura de todas.",
  "En la práctica, en la hipercolesterolemia se suelen SUSPENDER los hipolipemiantes durante el embarazo y la lactancia."],
 pista="Categoría X en hipolipemiantes = estatinas.")
case(D,T+" caso","Caso (MIR 2025 #76, reescrita) · Mujer de 29 años con trastorno bipolar tipo I (episodios maníacos y depresivos previos), estable desde hace un año, embarazada de 10 semanas. ¿Qué tratamiento es más seguro durante el embarazo, junto con la psicoterapia?",
 ["A) Ácido valproico y terapia interpersonal","B) Lamotrigina y terapia cognitivo-conductual","C) Litio y terapia cognitivo-conductual","D) Carbamazepina y terapia interpersonal"],
 "B) LAMOTRIGINA: el único estabilizador sin riesgo teratógeno.",
 ["❌ A) Valproico: defectos del tubo neural y daño del neurodesarrollo; el más teratógeno.",
  "❌ C) Litio: anomalía de Ebstein (también bocio y fisura palatina).",
  "❌ D) Carbamazepina: defectos del tubo neural.",
  "Alternativa en el Libro Gordo (MIR 2023 #53): olanzapina."],
 pista="Bipolar + embarazo → lamotrigina (u olanzapina).")
save('cards_GC_T17.json'); print(len(cards))
