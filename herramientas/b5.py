# -*- coding: utf-8 -*-
from lib import *
D="MIR::Otorrinolaringologia::(Top 01) T1 Oído::B5 Oído medio I (otitis)"
O=[("OMA","otitis media aguda"),("OMC / OMCC","otitis media crónica / crónica colesteatomatosa")]
card(D,"B5","Hipoacusia de transmisión por patología del oído medio: ¿qué acumetría y audiometría da?",
"Rinne − en el oído enfermo, Weber al ENFERMO, Schwabach alargado; audiometría con VA peor que VO (gap).",
"Tratamiento: el de la causa o un audífono.",None,None,None,[],[],[("VA / VO","vía aérea / vía ósea")])
card(D,"B5","Ototubaritis: causa, 3 síntomas, otoscopia y tratamiento.",
"Obstrucción transitoria de la trompa tras un catarro → presión negativa en el oído medio. Hipoacusia de transmisión + TAPONAMIENTO + AUTOFONÍA. Tímpano RETRAÍDO. Valsalva + antiinflamatorios + descongestionantes nasales.",
"",None,"Taponamiento y autofonía tras un catarro = ototubaritis.",None,[],[("Autofonía","oír la propia voz retumbando dentro del oído.")],[])
card(D,"B5","Otitis serosa (secretora): ¿cuál es la causa principal y qué obstrucción mecánica buscas en el niño, en el adolescente y en el adulto?",
"Causa principal (OMS): trompa ANORMALMENTE PERMEABLE (niños, fisura palatina) → suben gérmenes → inflamación y obstrucción. Obstrucción mecánica: niño → VEGETACIONES; adolescente → ANGIOFIBROMA de cavum; adulto → CARCINOMA de cavum (sobre todo si es UNILATERAL).",
"",
"Adulto con otitis serosa unilateral sin catarro → explorar la nasofaringe (MIR 22, 67).",None,None,[],[("Cavum","rinofaringe: parte de la faringe detrás de la nariz, donde desemboca la trompa.")],[])
card(D,"B5","Otitis serosa: edad, clínica, estacionalidad, otoscopia (aguda y crónica) e impedanciometría.",
"Causa más frecuente de sordera infantil (2-6 años). SIN otalgia ni otorrea; a menudo asintomática; hipoacusia fluctuante y autofonía. Peor en INVIERNO, mejor en verano (MIR). Otoscopia aguda: NIVELES HIDROAÉREOS (burbujas), tímpano retraído y congestivo (MIR 12, 166); crónica: «BLUE DRUM» (tímpano azul) retraído. Impedanciometría PLANA (MIR).",
"Más frecuente en el síndrome de Down y las malformaciones del paladar. La parálisis facial es muy rara.",
None,"Niño con hipoacusia sin dolor + tímpano azul o con burbujas = otitis serosa.","«Serosa = Silenciosa» (no duele).",["OR_T1_fig20_blue_drum.jpg"],[],[])
card(D,"B5","Otitis serosa: evolución natural, tratamiento y secuelas.",
"El 75 % se CURA SOLA (MIR 26, 103). Si se repite o persiste con vegetaciones grandes → ADENOIDECTOMÍA + DRENAJES TRANSTIMPÁNICOS (cuadrantes inferiores). Antihistamínicos y AINE NO han demostrado utilidad. Secuelas: retraso del lenguaje, timpanoesclerosis, otitis adhesiva.",
"El manual menciona corticoides, descongestionantes y antibióticos, pero el Libro Gordo insiste en que la evolución natural es la curación espontánea en 2-3 meses.",
"Pregunta «CIERTA» sobre la serosa → se cura sola en la mayoría.",None,None,["OR_T1_fig21_drenaje.jpg"],[],[("AINE","antiinflamatorios no esteroideos")])
card(D,"B5","OMA: gérmenes en el niño y en el adulto. ¿Qué es la OMA necrosante?",
"Niño: S. PNEUMONIAE (el 1.º, MIR) > H. influenzae > M. catarrhalis. Adulto: S. pneumoniae y H. influenzae. Necrosante: muy agresiva (perforación amplia, destruye la cadena, laberintitis…), tras sarampión, escarlatina, varicela o gripe.",
"Es la infección localizada más frecuente de la infancia (6 meses-3 años).",None,None,None,[],[],O)
card(D,"B5","OMA: las 2 fases (clínica y otoscopia). ¿Por qué mejora el dolor al supurar y dónde suele perforarse?",
"PRECOZ: otalgia PULSÁTIL, fiebre, malestar, hipoacusia de transmisión; tímpano ABOMBADO y ROJO. SUPURATIVA: el tímpano se PERFORA → otorrea y el dolor MEJORA porque se libera la presión del pus; perforación en la pars tensa, cuadrante POSTEROINFERIOR.",
"",None,"Niño con fiebre + otalgia intensa + tímpano abombado = OMA.","«Aguda = dolor que se alivia al salir la otorrea».",[],[],O)
card(D,"B5","OMA: antibiótico de elección, cuándo usar amoxicilina-clavulánico, alternativa en alérgicos y qué hacer si se repite.",
"AMOXICILINA oral. Amoxicilina-clavulánico si la OMA es GRAVE o hubo antibiótico en el ÚLTIMO MES. Alérgicos a betalactámicos: MACRÓLIDO (claritromicina, azitromicina). Recurrente: DRENAJES TRANSTIMPÁNICOS ± adenoidectomía (sin profilaxis antibiótica).",
"En la fase supurativa se pueden añadir gotas.",None,None,None,["OR_T1_fig21_drenaje.jpg"],[],O)
card(D,"B5","OMC: ¿qué tienen en común sus dos formas?",
"Otorrea de repetición + hipoacusia de transmisión + SIN otalgia (MIR).",
"Formas: OMC simple (benigna o supurativa) y OMC colesteatomatosa.",None,None,None,[],[],O)
card(D,"B5","OMC simple: origen, cuándo da otorrea, otoscopia, osículo más afectado, TC y tratamiento.",
"Secuela de perforaciones + trompa que funciona mal. Otorrea al ENTRAR AGUA (MIR 25, 55) o con catarros. Perforación CENTRAL (annulus intacto); lo más dañado: apófisis larga del YUNQUE. TC: temporal poco neumatizado SIN osteólisis. Tratamiento: antibiótico (gotas o sistémico) en la fase de otorrea + TIMPANOPLASTIA tras 3-6 meses sin otorrea.",
"",
"Perforación central + otorrea al mojarse = OMC simple → ciprofloxacino en gotas.",None,"«Central = Calma (simple)».",["OR_T1_fig22_perforacion_central.jpg"],[("Annulus","anillo que rodea el borde del tímpano.")],O)
card(D,"B5","Colesteatoma (OMCC): qué es y sus 3 tipos (¿cuál tiene el tímpano íntegro?).",
"EPITELIO QUERATINIZADO (ectodérmico, piel) DENTRO DEL OÍDO MEDIO (MIR) que descama, migra y DESTRUYE HUESO (comportamiento pseudotumoral). Tipos: CONGÉNITO (raro, niños, TÍMPANO ÍNTEGRO, MIR); ADQUIRIDO PRIMARIO (el más frecuente: bolsa de retracción por presión negativa, típico en la pars fláccida); ADQUIRIDO SECUNDARIO (la piel del CAE entra por una perforación).",
"",
"Niño con masa blanca tras un tímpano íntegro = colesteatoma congénito.",None,None,[],[],O+[("CAE","conducto auditivo externo")])
card(D,"B5","Colesteatoma: clínica, otoscopia y otros hallazgos de la exploración.",
"Otorrea FÉTIDA crónica SIN dolor + hipoacusia de transmisión (puede volverse mixta) + VÉRTIGO si erosiona un conducto semicircular (sobre todo el horizontal). Otoscopia (lo más importante): perforación MARGINAL (pars fláccida, afecta al annulus) + ESCAMAS BLANQUECINAS; un PÓLIPO del ático obliga a descartar colesteatoma. Signo de la fístula positivo.",
"",None,"Otorrea fétida + perforación en el ático + escamas blancas = colesteatoma.","«Marginal = Maligno de comportamiento».",["OR_T1_fig23_colesteatoma.jpg"],[],O)
card(D,"B5","Colesteatoma: pruebas de imagen (TC y RM: ¿qué secuencia?) y tratamiento.",
"TC: ocupación de partes blandas + EROSIÓN ÓSEA. RM con secuencias de DIFUSIÓN (MIR 17, 114): la restricción de la difusión sugiere colesteatoma; útil para el diagnóstico diferencial y el seguimiento postquirúrgico. Tratamiento: SIEMPRE CIRUGÍA (MIR): timpanoplastia + MASTOIDECTOMÍA ± reconstrucción de la cadena.",
"",
"Duda entre colesteatoma y otra cosa → RM con DIFUSIÓN (no timpanotomía exploradora).",None,None,["OR_T1_fig24_RM_difusion_colesteatoma.jpg"],[],O+[("TC / RM","tomografía / resonancia")])
card(D,"B5","OMC simple vs colesteatoma: perforación, otorrea, hueso y tratamiento.",
"SIMPLE: perforación CENTRAL, otorrea con agua o catarros, SIN erosión ósea, antibiótico → timpanoplastia. COLESTEATOMA: perforación MARGINAL (ático), otorrea FÉTIDA, EROSIÓN ósea, CIRUGÍA siempre.",
"",None,None,"«Central = Calma; Marginal = Maligno».",["OR_T1_fig22_perforacion_central.jpg","OR_T1_fig23_colesteatoma.jpg"],[],O)
card("MIR::Otorrinolaringologia::(Top 01) T1 Oído::B2b Valores normales (por grupos)","B5 valores","Números clave · GRUPO 9 · OTITIS: edades típicas de la serosa y la OMA, % de curación de la serosa y cuándo se hace la timpanoplastia en la OMC simple.",
"Serosa: 2-6 años (10 % de los preescolares); el 75 % se cura sola. OMA: 6 meses-3 años (2/3 de los menores de 3 años). OMC simple: timpanoplastia tras 3-6 meses sin otorrea.",
"",None,None,None,[],[],O)
# casos
card(D,"B5 caso MIR","Sobre la otitis media secretora, ¿qué es CIERTO?<br>A) Más frecuente en verano<br>B) Tratamiento de elección quirúrgico<br>C) En la mayoría se cura sola<br>D) Los antihistamínicos son útiles",
"C) En la mayoría se cura sola.",
"A: es más frecuente en INVIERNO. B: la cirugía (drenajes ± adenoidectomía) se reserva para los casos persistentes. D: los antihistamínicos no han demostrado utilidad.",None,None,None,[],[],[])
card(D,"B5 caso MIR","Varón de 40 años con hipoacusia izquierda, burbujas y líquido ambarino tras el tímpano, Rinne − OI y Weber al OI, sin catarro ni rinorrea. ¿Diagnóstico y actitud?<br>A) OMA; antibiótico<br>B) Colesteatoma; cirugía<br>C) Otitis serosa; explorar la nasofaringe<br>D) Neurosensorial; audiometría",
"C) Otitis serosa: explorar la nasofaringe.",
"Adulto + serosa unilateral sin causa catarral → descartar una lesión del cavum (carcinoma) que obstruya la trompa.",
"Serosa unilateral en adulto = mirar el cavum.",None,None,[],[],[("OI","oído izquierdo")])
card(D,"B5 caso","Niña de 2 años con fiebre y otalgia derecha intensa desde ayer; tímpano abombado y rojo; no es alérgica ni ha tomado antibióticos este mes. ¿Tratamiento?<br>A) Amoxicilina oral<br>B) Amoxicilina-clavulánico intravenosa<br>C) Azitromicina<br>D) Drenaje urgente",
"A) Amoxicilina oral.",
"Amoxicilina-clavulánico solo si es grave o hubo antibiótico en el último mes; macrólido solo si hay alergia; los drenajes, si se repite.",None,None,None,[],[],[])
card(D,"B5 caso MIR","Varón de 26 años con otorrea derecha de una semana tras revolcarle una ola; drenajes en la infancia; sin dolor ni vértigo; perforación CENTRAL de bordes lisos con otorrea del oído medio. ¿Diagnóstico y tratamiento?<br>A) Reactivación de una OMC simple; ciprofloxacino en gotas y derivar a ORL<br>B) OMA; gentamicina en gotas<br>C) Colesteatoma; gentamicina en gotas<br>D) Otitis externa complicada; ciprofloxacino en gotas",
"A) Reactivación de una OMC simple: ciprofloxacino en gotas y derivar a ORL.",
"Perforación central + otorrea al mojarse + sin dolor = OMC simple. B: la OMA duele y da fiebre; además, la gentamicina es ototóxica y no se pone con el tímpano perforado. C: el colesteatoma tiene perforación marginal y otorrea fétida. D: la otorrea viene del oído medio, no del CAE.",
"Gotas con el tímpano perforado → ciprofloxacino (no aminoglucósidos, que son ototóxicos).",None,None,["OR_T1_fig22_perforacion_central.jpg"],[],[("ORL","otorrinolaringología")])
card(D,"B5 caso MIR","Varón de 45 años con otorrea fétida intermitente de 4 años, una perforación pequeña en el ático, hipoacusia de transmisión moderada y en la TC ocupación de partes blandas con un defecto óseo en el techo de la caja. ¿Qué es lo más adecuado?<br>A) RM con secuencias de difusión<br>B) Timpanotomía exploradora<br>C) Cultivo del exudado<br>D) Gammagrafía con tecnecio",
"A) RM con secuencias de difusión.",
"Sospecha de colesteatoma (fétida + ático + erosión). La RM con difusión confirma si es colesteatoma de forma no invasiva. B: abrir el oído para «mirar» es invasivo y no es el siguiente paso. C: el cultivo no diagnostica colesteatoma. D: la gammagrafía con tecnecio es la de la otitis externa MALIGNA.",
"Colesteatoma dudoso → RM DIFUSIÓN.",None,None,["OR_T1_fig24_RM_difusion_colesteatoma.jpg"],[],[("TC / RM","tomografía / resonancia")])
card(D,"B5 caso","Niño de 6 años con una masa blanquecina detrás de un tímpano ÍNTEGRO, sin otitis ni perforaciones previas. ¿Diagnóstico más probable?<br>A) Colesteatoma adquirido primario<br>B) Colesteatoma congénito<br>C) OMC simple<br>D) Serosa crónica",
"B) Colesteatoma congénito.",
"El congénito es el colesteatoma con tímpano íntegro (inclusión de ectodermo al cerrarse el surco neural).",None,None,None,[],[],[])
save('cards_b5.json'); print(len(cards))
