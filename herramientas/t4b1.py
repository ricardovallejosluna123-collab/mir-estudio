# -*- coding: utf-8 -*-
# OR T4 B1 (2 dic): faringe, hipertrofias, amigdalitis y complicaciones. Formato nuevo.
from lib2 import *
import lib2, siglas_auto
lib2.AUTO.update(siglas_auto.OR)
D = "MIR::Otorrinolaringologia::(Top 02) T4 Faringe::B1 Anatomía, hipertrofias y amigdalitis"
T = "OR_T4 B1"
SP = ("S. pyogenes", "Streptococcus pyogenes = estreptococo betahemolítico del grupo A")
SAOS = ("SAOS", "síndrome de apnea obstructiva del sueño")

c2(D, T, "Partes de la faringe: límites y contenido de cada una (¿dónde están la fosita de Rosenmüller y el seno piriforme?).",
   "NASOFARINGE (cavum): adenoides, trompa de Eustaquio, FOSITA DE ROSENMÜLLER. OROFARINGE: amígdalas palatinas, base de lengua, paladar blando (del paladar blando al borde libre de la epiglotis). HIPOFARINGE: de la epiglotis al borde inferior del CRICOIDES; SENO PIRIFORME, pared posterior y región retrocricoidea.",
   [], img=["OR_T4_fig1_anatomia_faringe.png"])
c2(D, T, "Hipertrofia de adenoides (vegetaciones): manifestaciones y pruebas diagnósticas.",
   "Insuficiencia respiratoria nasal con RINOLALIA CERRADA, RONQUIDO (MIR) / SAOS, OTITIS SEROSA, rinitis y sinusitis (trompa), FACIES ADENOIDEA (boca abierta, ojeras). Diagnóstico: Rx LATERAL DE CRÁNEO (cavum) + NASOFIBROSCOPIA.",
   [], recuerda="Otitis serosa unilateral en un ADULTO → descartar tumor de cavum (MIR 22, 67).", siglas=[SAOS, ("Rx", "radiografía")])
c2(D, T, "Hipertrofia de amígdalas palatinas: clínica. Contraindicaciones de amigdalectomía y adenoidectomía.",
   "Disfagia, VOZ GANGOSA, ronquidos → SAOS (MIR). Contraindicaciones: DISCRASIAS SANGUÍNEAS, ENFERMEDAD SISTÉMICA GRAVE, DURANTE LA INFECCIÓN, FISURA VELOPALATINA.",
   [], img=["OR_T4_fig2_hipertrofia_amigdalar.jpg"], mnemo="«Si Sangra, Si está grave, Si está Infectado o tiene Fisura → no se opera».", siglas=[SAOS])
c2(D, T, "Indicaciones de ADENOIDECTOMÍA (la más frecuente) y de AMIGDALECTOMÍA (absolutas y relativas, con las cifras).",
   "Adenoidectomía: la MÁS FRECUENTE = OTITIS MEDIA DE REPETICIÓN u OTITIS SEROSA persistente. Amigdalectomía ABSOLUTAS: obstrucción (SAOS, cor pulmonale), sospecha de tumor, ABSCESO PERIAMIGDALINO o adenitis supurada drenada, maloclusión con deformidad. RELATIVA: infecciones recurrentes 7-5-3.",
   ["7-5-3: 7 en 1 año; 5 al año durante 2 años; 3 al año durante 3 años.",
    "Otras de adenoidectomía: obstrucción nasal completa, sospecha de neoplasia, adenoiditis crónica, sinusitis maxilar crónica, maloclusión."],
   img=["OR_T4_tabla1_indicaciones_amigdalectomia.png"], mnemo="«7-5-3 = 1, 2 y 3 años».", siglas=[SAOS])
c2(D, T, "Rinofaringitis (adenoiditis): gérmenes, edad, factores de riesgo, clínica y tratamiento.",
   "Virus (adenovirus…) o bacterias (neumococo, H. influenzae, estreptococo); niños HASTA 6 AÑOS; motivo de consulta más frecuente del niño al ORL. Autolimitada en 5-6 días.",
   ["Riesgo: guarderías, nivel económico bajo, HUMO DE TABACO; el AIRE FRÍO NO ha demostrado influir (MIR).",
    "Clínica: rinorrea, obstrucción nasal, fiebre, adenopatías. Tratamiento: vasoconstrictores ± antibiótico si es bacteriana; adenoidectomía si recidiva."],
   siglas=[("ORL", "otorrinolaringólogo")])
c2(D, T, "Amigdalitis ERITEMATOSA (vírica) vs ERITEMATOPULTÁCEA (bacteriana): frecuencia, germen, edad, clínica y exploración.",
   "ERITEMATOSA (MIR 13, 139): la MÁS FRECUENTE, VÍRICA; dolor + CATARRO (estornudos, conjuntivitis, TOS, disfonía), sin leucocitosis. PULTÁCEA (MIR): S. PYOGENES, niños > 3 años; brusca, FIEBRE ALTA, otalgia refleja, adenopatías dolorosas (yugulodigástrico); PLACAS PULTÁCEAS + PETEQUIAS EN EL PALADAR.",
   ["Puede dar eritema nodoso o exantema escarlatiniforme."],
   img=["OR_T4_fig3_amigdalitis_pultacea.png"], det="Tos y catarro → vírica; fiebre alta sin tos + placas → estreptococo.", siglas=[SP])
c2(D, T, "Amigdalitis estreptocócica: diagnóstico (gold standard, test rápido) y criterios de Centor/McIsaac con su interpretación.",
   "Gold standard: CULTIVO (+ 70 %). TEST RÁPIDO: menos sensible pero ESPECIFICIDAD > 95 % → si es POSITIVO ya es diagnóstico. CENTOR (1 punto cada uno): FIEBRE > 38 °C, AUSENCIA DE TOS, EXUDADO/hipertrofia amigdalar, ADENOPATÍAS cervicales anteriores dolorosas.",
   ["0-1: sintomático. 2-3: TEST RÁPIDO y antibiótico SOLO si es + (MIR 26, 111). 4: empírico o confirmar.",
    "McIsaac (edad): 3-14 años +1; 15-44 años 0; ≥ 45 años −1."],
   mnemo="Centor = «FATA»: Fiebre, Ausencia de tos, Tumefacción/exudado, Adenopatías.", siglas=[SP])
c2(D, T, "Amigdalitis estreptocócica: tratamiento (fármaco, dosis, duración) y qué complicación NO supurativa previene y cuál no.",
   "PENICILINA G BENZATINA 1,2 millones UI DOSIS ÚNICA o AMOXICILINA 7 DÍAS (MIR 14, 116) + antiinflamatorios. Previene la FIEBRE REUMÁTICA, NO la GLOMERULONEFRITIS postestreptocócica (MIR 23, 168).",
   [], pista="«Antibiótico → corazón sí, riñón no».", siglas=[("UI", "unidades internacionales")])
c2(D, T, "Enfoque MIR de la faringe: cuándo sospechar MONONUCLEOSIS y cuándo una COMPLICACIÓN de la amigdalitis.",
   "MONONUCLEOSIS: amigdalitis que NO MEJORA con antibiótico, RASH tras AMPICILINA, linfocitosis atípica y transaminasas altas. COMPLICACIÓN: empeoramiento + ASIMETRÍA o ABOMBAMIENTO en la orofaringe.",
   ["Herpes oral (fig. 5) y herpangina (fig. 6): faringitis víricas con vesículas; se ven con la tabla 2 (bloque 2)."],
   img=["OR_T4_fig5_herpes_oral.png", "OR_T4_fig6_herpangina.png"])
c2(D, T, "Absceso PERIAMIGDALINO: frecuencia, edad, localización, clínica, exploración y tratamiento.",
   "Complicación MÁS FRECUENTE; ADULTOS JÓVENES. Entre la MUCOSA AMIGDALAR y el CONSTRICTOR SUPERIOR (MIR). Odinofagia, sialorrea, TRISMUS. PILAR ANTERIOR abombado; amígdala y ÚVULA desplazadas a la línea media / lado sano (MIR). PUNCIÓN-ASPIRACIÓN o INCISIÓN-DRENAJE (MIR) + PENICILINA G; luego AMIGDALECTOMÍA.",
   [], img=["OR_T4_fig4_absceso_periamigdalino.png"], det="Adulto joven tras amigdalitis + trismus + úvula desviada = absceso periamigdalino.")
c2(D, T, "Absceso PARAFARÍNGEO vs RETROFARÍNGEO: edad, origen, clínica, exploración y tratamiento.",
   "PARAFARÍNGEO: tras amigdalitis; ganglios parafaríngeos; + TORTÍCOLIS y tumefacción del ÁNGULO MANDIBULAR; abomba la pared LATERAL; TC; CIRUGÍA URGENTE CERVICAL + penicilina G. RETROFARÍNGEO: LACTANTES/niños pequeños tras ADENOIDITIS; ganglios de GILLETTE; tortícolis, ESTRIDOR, disnea (asfixia); abomba la pared POSTERIOR; espacio PREVERTEBRAL aumentado en Rx/TC; cirugía urgente + penicilina.",
   [], mnemo="Peri = pilar anterior (adulto, trismus) · Para = pared lateral (ángulo mandibular) · Retro = pared posterior (niño, estridor).",
   siglas=[("Rx / TC", "radiografía / tomografía computarizada")])
c2(D, T, "Síndrome de LEMIERRE («sepsis postangina»): edad, germen, lesión, émbolos, exploración y tratamiento.",
   "Adolescentes y adultos jóvenes tras amigdalitis con absceso parafaríngeo. FUSOBACTERIUM NECROPHORUM (anaerobio gram −). TROMBOFLEBITIS SÉPTICA de la YUGULAR INTERNA → émbolos sépticos (90 % PULMÓN).",
   ["Exploración: cordón indurado y doloroso bajo el ECM; dolor laterocervical y tortícolis.",
    "Tratamiento: PENICILINA G + ANAEROBIOS (clindamicina o metronidazol) + ANTICOAGULAR 3 MESES; LIGADURA de la yugular si émbolos sépticos o sigue trombosada a los 3 meses."],
   det="Joven tras angina + cordón bajo el ECM + nódulos pulmonares cavitados = Lemierre.",
   siglas=[("ECM", "músculo esternocleidomastoideo")])
case(D, "OR_T4 B1 caso", "Caso (MIR 2026 #111, reescrita) · 21 años: TOS y odinofagia de 48 h, exudado amigdalar, 38,3 °C y adenopatía laterocervical dolorosa; no alérgico. ¿Correcto?",
     ["A) 4 Centor: test rápido y amoxicilina", "B) 3 Centor: test rápido y, si es +, amoxicilina", "C) Faringitis típica: amoxicilina sin test", "D) 2 Centor: test rápido y, si es +, azitromicina 3 días"],
     "B) 3 criterios → test rápido; antibiótico solo si es positivo.",
     ["Fiebre (1) + exudado (1) + adenopatía dolorosa (1); la TOS quita el criterio «ausencia de tos» (0) → 3.",
      "D: la azitromicina es para alérgicos; él no lo es (la amoxicilina o la penicilina son de elección)."])
case(D, "OR_T4 B1 caso", "Caso (propia) · Niño de 2 años tras adenoiditis: fiebre, tortícolis, ESTRIDOR y disnea; pared POSTERIOR de la faringe abombada; Rx lateral de cuello con espacio PREVERTEBRAL ensanchado. ¿Diagnóstico?",
     ["A) Absceso periamigdalino", "B) Absceso parafaríngeo", "C) Absceso retrofaríngeo", "D) Síndrome de Lemierre"],
     "C) Absceso retrofaríngeo.",
     ["Paso a paso: niño PEQUEÑO + tras ADENOIDITIS + ESTRIDOR + pared POSTERIOR + espacio PREVERTEBRAL = retrofaríngeo.",
      "B (parafaríngeo): tras AMIGDALITIS, abomba la pared LATERAL y el ángulo mandibular. A: adulto joven con trismus. D: tromboflebitis yugular en jóvenes."],
     siglas=[("Rx", "radiografía")])

save('cards_t4b1.json')
print(len(cards))
