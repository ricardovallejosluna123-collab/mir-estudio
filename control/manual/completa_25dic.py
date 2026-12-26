# Añade a cada bloque preparado lo que faltaba del manual (25 dic, pedido por Ricardo).
import glob,re
F={f.split('/')[-1][:-3]:f for f in glob.glob('bloques/202[67]-*/*.md')}
A={
'PQ_T11_B1':'''- **DELIRIUM no es DELIRIO** 🎯. **Delirium** = el **cerebro falla de golpe**: conciencia y atención caídas. **Delirio** = una **idea falsa** que nadie le quita (psicosis). En el delirium **puede** haber delirios, pero no son lo que lo define.
- **Ilusión** = ve algo real y lo confunde (el perchero es un hombre). **Alucinación** = ve algo que **no está**.
- Se sobresalta mucho con **estímulos bruscos** (MIR). La afectividad es de miedo; en la demencia es **lábil** (cambia de llanto a risa).
- **Memoria**: en la pseudodemencia falla la **reciente y la antigua** por igual; en la demencia, al principio, solo la **reciente**.
- **Privación de sueño**: la depresión **mejora**; la demencia **empeora** (MIR).
- Hay demencias que **empiezan con depresión**: mejoran algo con el antidepresivo, pero **siguen avanzando**.

> 💊 **Fármacos de las preguntas**
> - **Sulpirida**: un **antipsicótico** que se receta para el mareo. En un anciano, **confunde y adormece**.
> - **Escitalopram**: **ISRS** (inhibidor de la recaptación de serotonina), para la depresión.
> - **Trazodona**: antidepresivo que da **sueño**.
> - **-AZEPAM** (loraz**epam**): benzodiacepina. **-IDONA** (risper**idona**): antipsicótico.
> - **Oxibutinina**: para la incontinencia. **Biperideno**: para el párkinson. Los dos, **anticolinérgicos**.''',
'PQ_T9_B1':'''- **Estómago**: hinchazón y **vaciado lento** (MIR): se llena con dos bocados.
- **Sangre**: anemia, neutrófilos y plaquetas bajos, **linfocitos altos** y **velocidad de sedimentación baja**.
- **Iones**: bajan también **magnesio, zinc y fósforo**. En el hombre baja la **testosterona**.
- **Suben también** las **transaminasas** y la **urea**. La regla de los «3 que suben» es la de hormonas y colesterol.
- **Descarta lo orgánico** (MIR 11, 148): hipertiroidismo, digestivo, tumor cerebral, cáncer oculto, sida, tóxicos.
- **Curso**: tras unos 5 años es frecuente pasar a atracones y purgas → el diagnóstico cambia a **bulimia**.
- **Tratamiento**: no se usa el **psicoanálisis**. **Ciproheptadina** = abre el apetito, ayuda poco.
- **Bulimia**: con las purgas bajan también **sodio y magnesio**. Pronóstico **mejor** que la anorexia, sobre todo tras **1 año** sin síntomas.
- **Trastorno por atracón**: come muy rápido, hasta sentirse mal, sin hambre, a solas por vergüenza y con culpa después (≥ 3 de estas). Mismo ritmo: **1 por semana, 3 meses**.''',
'CD_T14T17_express':'''- **Venas superficiales** (MIR): **safena interna** (sube por dentro hasta la ingle) y **externa** (por detrás hasta la rodilla). Las **profundas** llevan el **80 %** de la sangre.
- **VARICES**: más en mujeres, por estar de pie, embarazo u obesidad. En las **pequeñas**, la **escleroterapia** es tan eficaz como operar (MIR). Complicaciones: sangrado (**varicorragia**) y trombo (**varicoflebitis**).
- **Trombosis venosa masiva**: pierna **AZUL** = **flegmasia cerulea dolens** · pierna **BLANCA** = **flegmasia alba dolens**.
- **La imita**: la rotura de un **quiste de Baker** (quiste detrás de la rodilla).
- **Prevención**: caminar pronto, medias y anticoagulante.
- **Úlcera venosa**: **indolora** (MIR). La piel se pone ocre por el hierro (**hemosiderina**) de los glóbulos rojos que salen.
- **Tromboflebitis superficial**: en el **brazo**, por medicación intravenosa; en la **pierna**, por una variz.
- **LINFEDEMA de nacimiento** = **MILROY**; en la pubertad = **Meige**.
- **LINFANGITIS**: **líneas rojas** que suben desde una herida → **estreptococo pyogenes** → antibiótico.''',
'PQ_T10_B2':'''- **Alucinosis alcohólica**: a veces el paciente **se cree** lo que oye y acaba en una interpretación **delirante** (MIR). Se distingue del delirium tremens porque la **conciencia está normal**.
- **Celotipia** (delirio de celos): frecuente en alcohólicos, pero **no** se considera causada por el alcohol.''',
'PQ_T10_B3':'''- **Abstinencia, el reloj**: empieza a las **4-12 horas**, es máxima a las **48 horas** y mejora al **4.º-5.º día**.
- **Benzodiacepinas** que se usan (MIR): diazepam, **clordiacepóxido** y, si el hígado está mal, **lorazepam**. Siempre con **tiamina** (vitamina B1).
- El alcohol es la **primera causa** de que suba el tamaño de los glóbulos rojos (VCM, volumen corpuscular medio) (MIR).
- **Deshabituación**: larga, de **6 meses a 1 año**, con grupos de autoayuda. Después, el **50 %** sigue sin beber más de un año (MIR).
- **Disulfiram** y **cianamida**: empezar tras **3 días** sin beber. Prohibidos en **cardiopatía** y **embarazo**; el disulfiram, también en **hepatopatía**.''',
'DG_T50_B1':'''- **Hemorroides**: todos tenemos **almohadillas** de vasos en el ano que ayudan a cerrar. Son enfermedad solo cuando **se salen, sangran o duelen**. Las favorecen el estreñimiento, la edad y el embarazo.''',
'DG_T50_B2':'''- **El recto es un almacén**: se distiende y avisa. Si falla el aviso, el músculo o el nervio → **incontinencia** (MIR 15, 45).
- **Fístula en la enfermedad de Crohn**: **varios trayectos**, vuelve a menudo y es difícil de tratar.''',
'DG_T19_B1':'''- **Por qué se toman ANTES del desayuno** los inhibidores de la bomba de protones: son **profármacos** que se activan con el ácido (MIR 22, 54). Van en cápsula con **cubierta entérica** porque el ácido del estómago los rompe (MIR 14, 46). Dosis única, en ayunas, unos **15 minutos antes**.
- **Efectos adversos**: pocos (dolor de cabeza, diarrea). A largo plazo, lo único demostrado es **más infecciones intestinales**. **No** está demostrado que den osteoporosis, demencia ni insuficiencia renal.
- **Anti-H2** (**-TIDINA**: rani**tidina**, famo**tidina**): menos potentes, no son de primera línea.
- **Antiinflamatorios**: dañan sobre todo por efecto **sistémico**, no por el roce. Son la causa más frecuente de **muchas úlceras en el intestino delgado** (MIR).
- **Alternativa** si necesita antiinflamatorio: un inhibidor de la **COX-2** (**-COXIB**: cele**coxib**), que daña menos el estómago.
- La **úlcera gástrica no es premaligna**, pero se puede **confundir con un cáncer**: por eso se biopsia y se comprueba que ha cerrado (MIR 17, 75).''',
'DG_T19_B2':'''- **Perforación**: el aire se ve en el **70 %** de las radiografías (MIR 26, 23). Otro signo: se dibuja el **ligamento falciforme**. Si es normal y sigues sospechando → **TC**.
- **Penetración**: el dolor **cambia**: se hace continuo, ya no calma al comer, despierta de noche y va a la **espalda** (páncreas).
- **Obstrucción pilórica**: primero **dieta absoluta y antisecretores** (MIR), por si es solo inflamación. Luego balón y, si falla, cirugía.
- **Diarrea postvagotomía** (MIR): causa desconocida → **loperamida** e hidratación.
- Tras la gastrectomía faltan **hierro, calcio, ácido fólico y vitamina B12**.''',
'DG_T33_express':'''- **Prueba de oro** de la grasa en heces: **Van de Kamer**. Casi no se usa: hoy, **elastasa fecal** (MIR 26, 144).
- **Pancreatitis autoinmune**: al microscopio, linfocitos y células plasmáticas que **comprimen los conductos**, con imagen «en **herradura**».''',
'DG_T24T22T23_express':'''- **Quitar por endoscopia** un cáncer precoz: **mucosectomía** si mide **< 1 cm** y no llega a la submucosa; **disección submucosa** en los demás seleccionados.
- **Vigilancia**: endoscopia con **cromoendoscopia** (tiñe la mucosa para ver mejor) cada 1-3 años en los de alto riesgo, como la gastritis **autoinmune**.
- **Estadio IV**: quimioterapia (fluoropirimidina + **cisplatino**). Si es **HER2 positivo**, **trastuzumab**. Si expresa **PD-L1 > 5 %**, inmunoterapia (**nivolumab**).''',
'DG_T37_express':'''- **Disfagia orofaríngea**: la causa más frecuente es el **ICTUS** (accidente cerebrovascular) (MIR 23, 67). También párkinson, miastenia y divertículo de Zenker.
- **Fármacos en la acalasia**: nitratos, calcioantagonistas, **sildenafilo** y trazodona. Son lo que **menos** funciona: solo en muy ancianos o de puente.''',
'DG_T27T26_express':'''- **4 mecanismos de la diarrea** (MIR 19, 84): **osmótica** (algo atrae agua) · **secretora** (el intestino la suelta) · **motora** (va muy rápido) · **exudativa** (sale sangre, moco y pus).
- **Whipple avanzado**: además de articulaciones, **cerebro** (demencia, no mueve bien los ojos), **corazón** y **pleura**.
- **Lactosa**: reintroducir los lácteos **poco a poco** hasta encontrar su límite. Mejor yogur, queso y leche sin lactosa.
- **Colitis microscópica** que no responde a la budesonida: azatioprina o anti-TNF (anticuerpos contra el factor de necrosis tumoral).
- **Diarrea aguda, ingresar si**: sangre, no tolera líquidos, deshidratado, sepsis, **> 70 años**, fiebre alta que no cede o enfermedad de base.''',
'DG_T32_P1_express':'''- **La amilasa NO dice la gravedad** (MIR 13, 43), y una amilasa normal **no descarta** la pancreatitis.
- **Triglicéridos > 1.000** dan pancreatitis; el **colesterol alto, no** (MIR 12, 40).''',
'DG_T32_P2_express':'''- **RANSOM** (MIR 12, 39): **≥ 3 criterios a las 48 h** = grave. Hoy casi en desuso, lo sustituye el **BISAP**.
  - 🧠 Del manual: «**LLEGA** Herminio con **CREA**ciones **ALOCAD**as».
  - **Al ingreso, LLEGA**: **L**eucocitos > 16.000 · **L**DH > 350 · **E**dad > 55 · **G**lucosa > 200 · **A**ST > 250.
  - **A las 48 h**: baja el **H**ematocrito > 10 % · sube la **CREA**tinina (urea) · **A**lbúmina < 3,2 · **L**íquidos perdidos > 4 litros · **O**xígeno < 60 · **CA**lcio < 8 · **D**éficit de bases > 4.
- Otras escalas: **APACHE II ≥ 8** y **Balthazar** (por TC).''',
'DG_T18T17_express':'''- **Causa más importante de muerte** en la hemorragia alta: la **enfermedad del corazón** que ya tenía, que se descompensa.
- **Peor pronóstico**: Forrest de alto riesgo, **> 60 años**, otras enfermedades, sigue sangrando o vuelve a sangrar, muchas transfusiones.
- **Inhibidor de la bomba de protones**: dosis altas (80 mg) (MIR 15, 4), **ya antes de la endoscopia**; después, en vena **72 horas** si es de alto riesgo.
- **Si vuelve a sangrar**: **segunda endoscopia**. Si falla, embolización o cirugía.
- **Dieta**: no aumenta el resangrado; si es de alto riesgo, líquida 24 h por si hay que repetir la endoscopia.
- **Fases del ácido**: **cefálica** (ver y oler la comida → nervio **vago**), **gástrica** (**gastrina**) e **intestinal**.
- **Lo que más protege** la mucosa: el **FLUJO DE SANGRE**. Luego, moco, bicarbonato y prostaglandinas.''',
'DG_T5T7_express':'''**Hepatitis B y C**
- **Lamivudina**: ya no es de elección en la B, por las **resistencias**. Primera línea: **entecavir** o **tenofovir**.
- **Contagio al nacer** (perinatal) → fase larga con muchísimo virus y poca inflamación.
- **Reactivación**: quimioterapia, **rituximab** o anti-TNF pueden despertar la B → pedir **HBsAg y anti-HBc antes** de inmunosuprimir.
- **Hepatitis C curada con cirrosis o fibrosis avanzada**: sigue con **ecografías** para buscar hepatocarcinoma. Antes de tratar, **elastografía** (mide la rigidez del hígado).
- **Hepatitis B**: pedir serología de la **D** al diagnóstico y **cada año**.

**Fallo hepático fulminante**
- **Causa según el país**: Reino Unido, **paracetamol**; India, **hepatitis E**; en España, la que más acaba hoy en trasplante es la **autoinmune**.
- **Criterios del King’s College** = decidir el **trasplante urgente**.
- La **transaminasa no marca el pronóstico**. Gravedad: encefalopatía, **hipoglucemia** y sangrado.
- **Setas**: la mortal es la **Amanita phalloides** (alfa-amatoxina: para la fabricación de proteínas en el hígado). La **Amanita muscaria**, roja con manchas blancas, da **alucinaciones**, no fallo hepático.''',
}
H={'PQ_T11_B1':('Hoy: 2/4','Hoy: 1/2'),'PQ_T9_B1':('Hoy: 4/4','Hoy: 2/2')}
for k,t in A.items():
    f=F[k];s=open(f,encoding='utf8').read()
    if '➕' in s: continue
    s=re.sub(r'\n+📊 Recuerda mirar Ajustes > Uso\s*$','\n',s)
    i=s.find('> 🔎 **Detección rápida')
    if i<0: i=s.index('## Preguntas')
    s=s[:i]+'## ➕ Lo que completa el manual\n'+t+'\n\n'+s[i:]
    if k in H: assert H[k][0] in s; s=s.replace(*H[k],1)
    if k=='PQ_T9_B1':
        a='- B) Ingreso en psiquiatría para recuperar primero el estado nutricional, y después psicoterapia.';assert a in s
        s=s.replace(a,'- B) Ingreso para recuperar peso y, después, psicoterapia.')
    open(f,'w',encoding='utf8').write(s);print('ok',k)
