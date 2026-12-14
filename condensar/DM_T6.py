# -*- coding: utf-8 -*-
# DM T6 (Top 02) Infecciones · CONDENSADO 14 dic: 21 sin ver (solo B7 Onicomicosis y B8 Escabiosis/pediculosis) → formato actual.
# Fuentes: tarjetas viejas, manual AMIR (onicomicosis y escabiosis, marcas MIR) y Libro Gordo (MIR 2024 #169, 2024 #205, 2023 #188).
from conds import *
import lib2, siglas_dm
lib2.AUTO.update(siglas_dm.DM)
lib2.AUTO.update({"GABA": "ácido gamma-aminobutírico", "FDA": "agencia del medicamento de EE. UU.", "T. rubrum": "Trichophyton rubrum (dermatofito)"})
D = "MIR::Dermatologia::(Top 02) T6 Infecciones::Condensado"
T = "DM_T6 condensado_14dic"
TC = T + " caso"

# ───────────── ONICOMICOSIS ─────────────
k(D, T, "ONICOMICOSIS: agentes (dermatofitos, Candida, mohos), quién tiene la de Candida y cómo se confirma.",
  "DERMATOFITOS (Trichophyton rubrum): los más frecuentes, sobre todo PIES · CANDIDA (C. albicans, C. parapsilosis): casi solo UÑAS DE LAS MANOS, en NIÑOS y personas con HUMEDAD crónica (limpiadoras, amas de casa), con PARONIQUIA crónica y sobreinfección · MOHOS no dermatofitos (Aspergillus, Fusarium): oportunistas, manos y pies · Confirmar con CULTIVO (lámina + raspado subungueal) para elegir el antifúngico.",
  ["Fallo previo: limpiadora con pliegues ungueales inflamados que supuran y onicomicosis en las MANOS → CANDIDA (T. rubrum es de pies; Aspergillus es oportunista y raro; Malassezia da pitiriasis versicolor/seborreica)"],
  det="Manos siempre mojadas + paroniquia con pus + uñas de las manos = Candida.",
  conc=["Paroniquia: inflamación del pliegue de piel que rodea la uña"])

k(D, T, "ONICOMICOSIS: formas clínicas (la más frecuente, MIR) y qué sugiere cada una.",
  "SUBUNGUEAL DISTAL Y LATERAL (MIR): la MÁS FRECUENTE; onicólisis «en DIENTES DE SIERRA» + hiperqueratosis · SUBUNGUEAL PROXIMAL: empieza en el eponiquio → GRANDES INMUNODEPRIMIDOS (también DM, enfermedad vascular periférica) · BLANCA SUPERFICIAL: leuconiquia; niños e inmunodeprimidos · DERMATOFITOMA: agregado amarillo-anaranjado bajo la lámina; tiene BIOFILM → responde mal al sistémico (extracción mecánica o avulsión química).",
  ["Uña engrosada, opaca y amarilla (xantoniquia)", "«Dermatofitoma» es mal nombre: puede ser de otros hongos"],
  img=["T6_fig27_onicomicosis_distal_lateral.png"],
  conc=["Eponiquio: piel de la base proximal de la uña", "Biofilm: capa protectora de los microbios que los hace resistentes"])

k(D, T, "ONICOMICOSIS: tratamiento (MIR) — medidas para todos, duración del tópico (MIR 24, 205), cuándo sistémico y qué técnica está contraindicada.",
  "TODOS: medidas no farmacológicas (limar/recortar, secar bien los pies, calzado no oclusivo); la AVULSIÓN MECÁNICA está CONTRAINDICADA (obsoleta) · TÓPICO (amorolfina, ciclopirox): 6 MESES en manos y 9-12 MESES en pies (MIR 24, 205); amorolfina = la posología más cómoda · SISTÉMICO si hay afectación de la MATRIZ, MUCHAS UÑAS o RESISTENCIA al tópico: TERBINAFINA o ITRACONAZOL 3 MESES en pies.",
  ["Así lo preguntó el MIR 2024 #205: uña del dedo gordo con onicomicosis → CIERTO: en resistencia, itraconazol 200 mg/día 12 semanas. FALSO: amorolfina 3 meses (son 9-12), con matriz 6-9 meses de sistémico (son 3), griseofulvina (no se comercializa en España)",
   "Caso: ≥ 4 uñas de los pies con matriz y cultivo de T. rubrum → terbinafina 250 mg/día 3 meses + medidas",
   "Recidiva alta (20 %); el beneficio máximo se ve 6-9 meses tras terminar (crece uña sana)"])

k(D, T, "TERBINAFINA vs ITRACONAZOL en la onicomicosis (Tabla 10): efecto, espectro, dosis (MIR), duración (MIR), niños, embarazo y efectos adversos.",
  "TERBINAFINA: FUNGICIDA; dermatofitos sí, levaduras y mohos ESCASO; 250 mg/día; 6 semanas manos, 3 meses pies; embarazo B; no en ERC ni hepatopatía; EXACERBA la PSORIASIS y lupus medicamentoso · ITRACONAZOL: FUNGISTÁTICO; dermatofitos, levaduras y mohos; 200 mg/día (MIR); 3 meses pies (MIR); embarazo C; HEPATOTOXICIDAD e INTERACCIONES.",
  ["Ninguno recomendado en niños; analítica hepática basal y durante el tratamiento; se suelen combinar con tópicos",
   "Caso: psoriásico que hace un brote al tratar su onicomicosis → la TERBINAFINA (ciclopirox y amorolfina son tópicos)"],
  img=["T6_tabla10_sistemicos.png"],
  mnemo="Terbinafina = Tres meses, Tope en dermatofitos · Itraconazol = Incluye levaduras e Interacciones.",
  conc=["Fungicida: mata al hongo; fungistático: frena su crecimiento"])

# ───────────── ESCABIOSIS Y PEDICULOSIS ─────────────
k(D, T, "ESCABIOSIS: agente, reservorio, contagio, incubación, cuándo sospecharla (MIR 23, 188) y por qué el picor dura semanas.",
  "Sarcoptes scabiei var. hominis («picor de los 7 años») · ÚNICO reservorio: el HUMANO (10-15 ácaros por persona) · Contacto DIRECTO estrecho (≥ 15-20 min); fómites poco (salvo costrosa) · Brotes en hacinamiento, residencias, cárceles, hospitales · Incubación 2-6 SEMANAS (reinfestación 1-3 días) · Sospechar ante TODA erupción PRURIGINOSA con RESPETO DE LA CABEZA y picor NOCTURNO.",
  ["Picor = hipersensibilidad tipo IV al ácaro, huevos y escíbalos → dura 2-4 SEMANAS tras matarlo; NO es fracaso",
   "Así lo preguntó el MIR 2023 #188: la FALSA era «en los casos persistentes del adulto se generaliza a tronco y CARA» (respeta la cabeza)"],
  conc=["Escíbalos: heces del ácaro", "Fómite: objeto que transmite (toalla, ropa)"])

k(D, T, "ESCABIOSIS: lesiones elementales (surco, nódulos, eccema, vesículas), dónde salen y complicación más frecuente.",
  "SURCO ACARINO: curvilíneo «en S itálica», mm a 2 cm, en cara VOLAR de MUÑECAS, pliegues INTERDIGITALES, AREOLAS y pies = PATOGNOMÓNICO · NÓDULOS ESCABIÓTICOS: axilas, glúteos y GENITALES (escroto); todo nódulo genital que pica → sarna · PÁPULAS y placas eccematosas con costras (rascado) · VESÍCULAS DISHIDROSIFORMES en las caras laterales de los dedos.",
  ["Complicación más frecuente: SOBREINFECCIÓN bacteriana (impetiginización)",
   "Erupción POLIMORFA (MIR 2023 #188: correcto)"],
  img=["T6_fig28_surco_acarino.png", "T6_fig29_nodulos_escabioticos_escroto.png", "T6_fig30_escabiosis_mano.png"],
  det="Picor nocturno + respeta la cabeza + surcos en muñecas e interdigitales + nódulos en escroto + convivientes con picor = escabiosis.")

k(D, T, "ESCABIOSIS: diagnóstico (test de Müller, dermatoscopia y signo PATOGNOMÓNICO).",
  "TEST DE MÜLLER: raspado del extremo del surco al microscopio → ácaro, huevos y escíbalos · DERMATOSCOPIA: surco lleno de aire, huevos y escíbalos; en su extremo la hembra como un triángulo marrón = signo del «ALA DELTA» («tuneladora»), PATOGNOMÓNICO (MIR 2023 #188) · Microscopía confocal: poco usada.",
  [], img=["T6_fig31_ala_delta.png"])

k(D, T, "ESCABIOSIS: PERMETRINA vs IVERMECTINA (Tabla 11, MIR 24, 169): mecanismo, ovicida, cómo se aplica, cuándo repetir, indicaciones, niños, embarazo y efectos adversos.",
  "PERMETRINA 5 % crema: 1.ª línea TÓPICA; bloquea canales de SODIO → parálisis; ovicida (dudoso); de MANDÍBULA A PIES 8-14 h y ducha; desde 2 meses; embarazo B; dermatitis irritativa · IVERMECTINA oral: activa canales de CLORO (glutamato, GABA) de invertebrados; NO ovicida; 200 µg/kg dosis única (máx. 18 mg); BROTES, SARNA NODULAR, fracaso del tópico; > 15 kg o ≥ 2 años; embarazo C; efectos excepcionales.",
  ["Repetir: ficha técnica → a las 2 semanas si NO hay curación; guías española y europea → SIEMPRE 2.ª dosis a los 7-14 días (no es ovicida)",
   "En la práctica se usa también vaselina azufrada (fuera de ficha técnica)"],
  img=["T6_tabla11_escabicidas.png"],
  conc=["Escabicida / ovicida: mata el ácaro / mata los huevos"])

kc(D, TC, "Caso (MIR 2024 #169, reescrita) · Sarna en un paciente INMUNOCOMPETENTE: señala la INCORRECTA.",
   ["A) De elección: permetrina 5 % de la línea mandibular a los dedos de los pies, 8-14 h",
    "B) Lavar a ≥ 50 °C la ropa de las 48 h previas (o en seco, o en bolsa cerrada 15 días)",
    "C) El efecto del tratamiento se mide por la desaparición del picor en las primeras 48 h",
    "D) Si falla el tópico o es sarna nodular, ivermectina oral en dosis única"],
   "C) es la INCORRECTA.",
   ["El picor es hipersensibilidad tipo IV y persiste 2-4 SEMANAS aunque el ácaro esté muerto",
    "La curación se mide por AUSENCIA de LESIONES NUEVAS y de PARÁSITOS VIVOS en 2 controles separados 2 semanas, no por el picor",
    "D) se dio por buena, aunque es polémica: las guías repiten la ivermectina a los 7-14 días"])

k(D, T, "ESCABIOSIS: criterios de curación, causas de fracaso, manejo de CONTACTOS y de la ROPA (fómites), y declaración.",
  "CURACIÓN: sin lesiones nuevas ni parásitos vivos en 2 pruebas separadas 2 semanas; retratar solo si no se logra a las 4 semanas de la última dosis · FRACASO: resistencia, mala adherencia, mal control de contactos · CONTACTOS (piel con piel ≥ 20 min, parejas sexuales, convivientes desde 2 meses antes): TODOS el MISMO DÍA, con o sin síntomas (evita el «ping-pong») · ROPA de las 48 h previas: lavado ≥ 50 °C 10 min, secadora, congelar ≤ -10 °C 5 h o bolsa cerrada 4-15 días.",
  ["El ácaro sobrevive hasta 1 semana fuera del cuerpo; el preservativo NO protege",
   "No hace falta el mismo escabicida para todos",
   "Declaración obligatoria solo en BROTES institucionales"])

k(D, T, "SARNA COSTROSA (noruega) (MIR) y PEDICULOSIS: quién la tiene, en qué se diferencia de la sarna común, tratamiento; y las 2 pediculosis.",
  "COSTROSA: GRANDES INMUNODEPRIMIDOS (ancianos, desnutridos, VIH) (MIR); MILLONES de ácaros; SÍ afecta la CABEZA, apenas PICA, HIPERQUERATOSIS grisácea en orejas y manos; contagio extremo · IVERMECTINA oral + PERMETRINA a la vez, varios ciclos; tratar a TODOS los contactos primarios · PEDICULOSIS CAPITIS: la más frecuente · PEDICULOSIS PUBIS (ladillas): de transmisión SEXUAL, con MÁCULAS CERÚLEAS (azul-grisáceas).",
  [], pista="Inmunodeprimido con costras grises en orejas y manos que no pica = sarna costrosa (ivermectina + permetrina).")

faltan = check('17 Dermatologia::(Top 02) T6 Infecciones', 'cards_DM_T6.json')
