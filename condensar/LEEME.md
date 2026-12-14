# Condensado DM + OR (14 dic 2026)

**Resultado: 563 tarjetas sin ver → 241 nuevas (43 %)** · DM 323 → 135 (42 %) · OR 240 → 106 (44 %).

| Tema | Viejas | Nuevas | % |
|---|---|---|---|
| DM T2 Manif. sistémicas (Top 03) | 113 | 53 | 47 % |
| DM T3 Eritematoescamosas (Top 04) | 60 | 25 | 42 % |
| DM T4 Ampollares (Top 07) | 67 | 22 | 33 % |
| DM T16 Toxicodermias (Top 06) | 33 | 13 | 39 % |
| DM T6 Infecciones: onicomicosis y sarna (Top 02) | 21 | 11 | 52 % |
| DM T5 Paniculitis (Top 09) | 17 | 5 | 29 % |
| DM T11 Eccemas: contacto y foto (Top 05) | 6 | 3 | 50 % |
| DM T1 Generalidades (Top 08) | 4 | 2 | 50 % |
| DM T10 Alopecias (Top 10) | 2 | 1 | 50 % |
| OR T1 Oído (Top 01) | 107 | 49 | 46 % |
| OR T4 Faringe (Top 02) | 47 | 21 | 45 % |
| OR T6 Maxilofacial (Top 03) | 41 | 16 | 39 % |
| OR T2 Nariz y senos (Top 04) | 16 | 7 | 44 % |
| OR T3 Laringe (Top 05) | 15 | 7 | 47 % |
| OR T5 Salivales y cuello (Top 06) | 14 | 6 | 43 % |

## Archivos
- `anki_CONDENSADO_DM.txt` y `anki_CONDENSADO_OR.txt`: para importar (mazos `…::Condensado`, etiqueta `condensado_14dic`, formato lib2 con «Conceptos de esta tarjeta» y siglas).
- `<ASIG>_<Tn>_cobertura.md`: cada pregunta del Libro Gordo y cada marca (MIR) → su tarjeta nueva (ninguna falta).
- `<ASIG>_<Tn>_suspender.txt` (+ `*_suspender_TODAS.txt`): nid de las viejas sin ver. `suspender_en_anki.py`: código para la consola de depuración de Anki que las SUSPENDE (no borra), solo las que siguen nuevas.
- Scripts: `DM_*.py`, `OR_*.py` (generan `cards_*.json`), `conds.py` (c2/case + conceptos + revisión), `siglas_dm.py`, `cobertura.py`, `build_import.py`.

## Imágenes
- Las 136 imágenes de las viejas están en alguna nueva (`faltan: []` en cada tema).
- DM: las 58 imágenes `T*_…` vienen de su colección (no están en `media/` del repo); ya están en la carpeta de medios de Anki, no hay que copiarlas.
- OR: las 78 están en `media/` del repo (y ya en su Anki).
- OR T6 B3 (repaso de ototóxicos y escotomas) se fusionó con las tarjetas de OR T1: sus 2 imágenes van allí.

## Correcciones respecto a las viejas
- DM T3: sigla AP = artritis psoriásica (estaba como «anatomía patológica»); caso MIR 2018 #26 con sus opciones reales (ustekinumab).
- DM T16: corte SSJ/NET restaurado (< 10 % / ≥ 10 % manual; > 30 % Libro Gordo).
- DM T2: añadidos LECS (MIR 2017 #69), Ehlers-Danlos/pseudoxantoma/Marfan y dermatomiositis (marcas MIR sin tarjeta).
- DM T4: añadido MIR 2017 #10 (penfigoide). OR T1: añadidos MIR 2026 #8, 2018 #125, 2022 #66; casos 2024 #7 y 2019 #31 con opciones reales.
- OR T6: símbolos de vía ósea (< derecho, > izquierdo) y lectura de las audiometrías A/B restaurados.

## Pendiente (Ricardo, en su PC)
1. Importar los 2 archivos (Herramientas → «Importar archivos de Claude»).
2. Verificar que entraron (241) con imágenes.
3. Pegar `suspender_en_anki.py` en la consola de depuración → suspende las 563 viejas sin ver.
4. Volver a poner límites de nuevas a OR y DM (están en 0 desde el 14 dic «hasta condensarlas»).
