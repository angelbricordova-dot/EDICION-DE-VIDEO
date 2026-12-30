# Marryto Show (Fernando García): shorts de reacción en serie

Contrato firmado el 5-nov-2026 (renovación mensual): **10–15 videos al día** mientras haya brutos,
**1 $ por video**, pago mensual por PayPal/Wise, entrega en 24–48 h. **Penalización: −2 $ por cada
día de retraso; hora límite de entrega 5:00 a. m. (Venezuela).** Avisar cuando estén subidos.
Confidencialidad 2 años; no editar para nichos que compitan con él.

## ⚠️ LISTA DE CONTROL ANTES DE ENTREGAR (3-dic, advertencia de Fernando: "si siguen estos errores, el mes que viene no trabajamos")
Revisar CADA video contra esta lista, uno por uno; si falla un punto, no se entrega:
1. **Nombre del archivo: `N-diciembre.mp4`** (`1-diciembre`, `2-diciembre`… con el mes en curso), nada de `marryto-…-01`.
2. **Audio:** nunca el audio del Short con voces, gritos o efectos de los de las instrucciones. Buscar la canción limpia
   (`buscar_cancion.py` contra `audio/canciones/`) o pedirla. Transcribir el audio final con whisper: si sale una voz
   que no es la letra de la canción, está mal.
3. **Conteos: el título dice UNO MÁS de lo que hay.** "Encuentra las 4 diferencias" → la imagen tiene 3 (comprobar con el
   diff píxel a píxel de A y B). "Yo veo 16" → hay 15. Desde el día 1.
4. **La imagen nunca cortada** (aunque venga cortada en el ejemplo o en la foto que manda: rehacerla entera en HD) y
   **grande** (≈ 800–1000 px de ancho); si tapa el pelo, se baja su video (`bajarVideo`), nunca se encoge la imagen.
5. **Arranque:** ya actuando (ni la cara normal ni el cambio a la cara del video). Mirar a 5 cuadros/s el primer segundo.
6. **Final:** antes de que deje de actuar o vaya a la cámara. Mirar el último segundo.
7. Ojos y pelo libres en TODO el video; **todo dentro de la ZONA SEGURA nueva (punto 11)**; 5–7 s; música seguida acabando en una pausa.
8. El título exacto que pida (mayúsculas incluidas) y que pida interacción ("Dale 2 toques…").
9. **Hacerlo igual o MEJOR que el ejemplo**: si el ejemplo tiene un error (imagen cortada, pequeña), corregirlo.
10. Exportación: 1080×1920, 60 fps, H.264 High CRF 18 (~14 Mb/s), AAC 192 kb/s (`render1080.sh`).
11. **ZONA SEGURA (audio de Fernando, 5-dic, "con decírtelo ahora es suficiente, para que no haya correcciones futuras"):**
    al subirlo, YouTube/TikTok/IG recortan y tapan los bordes. Plantilla `public/marryto/referencia/zona-segura.png`
    (lo blanco es lo seguro): **x 48–1034, y 244–1428; de y 778 hacia abajo solo hasta x 882** (botones de la derecha).
    Imagen, título, pastillas y textos SIEMPRE dentro, con margen generoso ("la línea mucho más gruesa arriba y a los
    lados"). Desde el video 19 de diciembre. Comprobar superponiendo la plantilla en un cuadro de cada video.
12. **Fondo de la banda de arriba (18-dic, Fernando): en cada par, el PRIMER video (una camiseta) con fondo BLANCO y el
    SEGUNDO (la otra camiseta) con fondo NEGRO.** Desde el 95 (`fondo()` en `diciembre95.py`); 63-64 y anteriores no se rehacen.

## Formato (su referencia `public/marryto/referencia/whatsapp.mp4`)
- Franja blanca arriba con el título del Short original (la parte clave en rojo).
- Debajo, la imagen del Short (acertijo, "encuentra las diferencias", etc.) a todo el ancho.
- Abajo, su reacción recortada con **"YO:"** blanco con contorno negro.
- **Sin audio** (él pone el sonido al subirlo).

## Material
- Drive "MARRYTO > SHORTS > <fecha>": carpetas `Video N` con el bruto (.mov 4K vertical) y un Word
  `Instrucciones.docx` que solo trae el enlace del Short de YouTube. Normalmente 2 brutos por Short.
- La imagen del Short sale de su **miniatura vertical** de YouTube:
  `https://i.ytimg.com/vi/<id>/oardefault.jpg` (1080 × 1920; se baja sin problema, el video no).

## Flujo (automático salvo el recorte de la imagen)
1. Bajar la carpeta del día (gdown) → `public/marryto/brutos/`; proxy 1080×1920 h264 →
   `public/marryto/proxies/v<n>.mp4`.
2. `scripts/marryto/analizar.py <n>…` (OpenCV 4 aparte): detecta su cara y recorta el principio
   (acomodando la cámara) y el final; guarda inicio/fin y encuadre en `src/marryto/videos.json`.
3. Bajar la miniatura de cada Short (`public/marryto/shorts/`), mirar dónde está la imagen y anotar
   en `videos.json`: `short`, `recorte` [x, y, ancho, alto] en la miniatura, `titulo`, `rojo`.
4. Render: `npx remotion render Marryto<n> … --muted` → `out/marryto/enviar/marryto-video-<n>.mp4`.

## Recorte del bruto (corrección de Angel, video 1)
- Quitar **2 s al principio** (se acomoda para "actuar") y **2 s al final** (va a apagar la cámara)
  además de lo que detecta `analizar.py` (ya lo aplica: `MARGEN_INICIO`, `MARGEN_FIN`). Revisar
  siempre el primer y el último segundo de cada video antes de entregar.

## Formato "superpuesto" (corrección del video 1, 6-nov)
- Como el Short original (`public/marryto/referencia/ref2.mp4`): su reacción a pantalla completa,
  la imagen del acertijo arriba (la manda Angel; p. ej. la de Navidad en vez de la de Halloween),
  y el mismo texto del Short en blanco con borde negro debajo (Montserrat 700). **Sin "YO:"**.
  En `videos.json`: `"estilo": "superpuesto", "imagen": "marryto/material/<archivo>"`.

- Video 2 (referencia del Short "¿Funcionó?"): imagen **más pequeña, sin ocupar todo el ancho**
  (caja ≈ 683 px de ancho centrada, arriba a 36 px) y **sin texto**. La imagen se recorta de la
  miniatura del Short incluyendo su título. En `videos.json`: `"caja": [x, y, ancho]`, `"sinTexto": true`.
  Cada Short tiene su propio aspecto: copiar las medidas de su referencia.

## Reunión con Fernando (6-nov) — reglas que aplican a TODOS
- **Exportar en 4K 60 fps** (2160×3840): composición a 60 fps y `--scale=2`; él graba 1080 a 30 fps.
  Render `--crf=16 --muted --concurrency=2` y compresión h264 `-crf 20 -maxrate 30M` (≈ 20–25 MB).
  Script: renderizar uno por uno y borrar el intermedio (el disco va justo).
- **Duración 6–7 s** (estándar); 10 s máximo solo en casos muy puntuales. Si el bruto es largo,
  **cámara rápida hasta 1,5×**: `tiempo()` en `Reaccion.tsx` (`OBJETIVO = 6.5`, `MAX_VEL = 1.5`)
  calcula la velocidad y la duración; `Composiciones.tsx` la usa.
- Ritmo muy dopamínico: que aparezca **ya señalando o mostrando**, sin arranque muerto.
- **Sin marca de agua.**
- La imagen de arriba debe ser **distinta a la del Short original y de mayor calidad**: la manda
  Angel (generadas con Gemini) → `public/marryto/material/`.

## Reunión con Fernando (7-nov) — aplicar desde el video 20 (los 1–19 los dio por buenos)
1. **Empezar YA actuando** ("tenlo a fuego en la cabeza"): nada de cuadros en los que todavía se
   prepara o no ha levantado las manos (le pasó al video 2). Revisar cuadro a cuadro el arranque.
2. **Nunca taparle los ojos** con el texto o la imagen (le pasó al 15: "Dale 2 veces…" sobre los ojos).
   El pelo sí se puede tapar. La plantilla ya lo calcula: `finEncima()` + baja/amplía el video
   (`imgAspecto` con `scripts/marryto/medidas.py <n…>` al añadir la imagen).
3. **Cámara rápida solo de vez en cuando** (~20 % de los videos, cuando toque): `"rapido": true` en
   `videos.json`. Los demás a velocidad normal y 6–7 s (se corta el final).
4. **Imágenes con IA de él** (diferencias): que no sean iguales entre videos: **otra pose, otra
   camiseta (p. ej. rosa), otro estadio/lugar, otro todo**. Avisar a Angel al pedirlas.
5. Cambiar siempre la imagen del Short (en el 10 quedó la captura original; lo aceptó esta vez).
6. **Zona segura de las redes** (corrección del 25–26, 8-nov): nada de texto pegado a los bordes
   izquierdo/derecho (al subirlo se recorta un poco). Dejar ≥ 150 px a cada lado; puede tocar
   cuello y cuerpo, nunca los ojos. Lista: `listaMargen: 150`, `listaY` a la altura del cuello.
7. **Imagen y texto NO tan arriba** (audio del 8-nov sobre el video 33, "anótalo para los siguientes"):
   bajarlos hasta más o menos la mitad de las placas de YouTube (pueden taparlas), nunca taparle los
   ojos. `"bajar": 160` en `videos.json` (mueve imagen + texto juntos; la cara se recoloca sola).
   Aplicado desde el 34.
8. **Correcciones del 9-nov (molesto por repetirlas: revisar SIEMPRE antes de entregar):**
   - **Ojos nunca tapados y con SEPARACIÓN de la frente** en TODO el video, no solo en el primer
     cuadro: él levanta la cabeza y se acerca. `scripts/marryto/ojos.py` (MediaPipe) mide cuadro a
     cuadro lo más alto que llegan ojos y frente (`ojosY`, `frenteY`, `ojosX`); la plantilla deja 60 px
     de separación, zoom máx. 1,35 y, si no cabe, encoge un poco lo de arriba. Revisar 3 cuadros por video.
   - **Imágenes hechas desde cero en HD**: nunca una captura del Short (las sandías del 40 eran captura
     y se veía mal). Si la imagen que llega es una captura o se ve borrosa → pedir a Angel que la rehaga.
   - **Arranque**: empezar cuando está a punto de apuntar arriba o de hacer una acción (el 38 tardaba).
   - Si las instrucciones traen **audio** (el 36: "What would yours look like"), va sincronizado con el
     sonido que suena en el bruto (correlación con el audio del .mov) y el video empieza cuando arranca
     el sonido. `"audio"` en `videos.json` y se exporta sin `--muted`.
9. **Cambios de escena como el Short original** (correcciones del 10-nov, 47 y 52): cuando él graba
   dos tomas (cambia de camiseta), el video corta de una a otra en el MISMO segundo que el original
   (medirlo en la referencia) y cada toma lleva su texto ("Es 20" → "No, es 21"). `"tomas"` en
   `videos.json` + `"duracion"` = la de la canción. Audio de la referencia sincronizado.
   Si en su grabación DICE lo que hay que hacer (48: "pon el audio… y ahí haces la transición para que
   desaparezca"), hacerlo como la referencia (`"fundido"`: se funde con la habitación vacía).
   Transcribir siempre el audio del bruto: a veces trae instrucciones.
10. **Correcciones del 11-nov (audio de Fernando: "fíjate en los ejemplos")**:
   - **Exportar en 1080×1920 a 60 fps** (ya no 4K): `render1080.sh` (`--scale=1`).
   - **Tamaño de la imagen = el de la referencia.** Si en el Short la imagen ocupa media pantalla desde
     arriba, igual (`caja: [0, 0, 1080]`, `bajar: 0`); si es pequeña, pequeña. Medirlo en la miniatura
     antes de montar. Para que la cara quepa: `zoomMax` (hasta ~1,75), `separacion` y `proxyHD`
     (proxy 1440×2560 `v<n>-hd.mp4`, para que el zoom no se vea borroso). Nada cortado (piezas A/B/C).
   - **Nunca la misma imagen en los videos de un mismo Short** (3.ª vez que lo pide): en las de cálculo
     o "mueve tres números", cambiar el resultado, los números y los colores en cada video.
   - **Conteos: SIEMPRE uno MÁS de los que hay** ("si hay 5, pon que yo veo 6") para provocar comentarios.
   - **Copiar los textos de la referencia** (48: llevaba "Santi:"; ponerlo). Mínimo 6 s (47 quedó en 5).
   - Antes de seguir con videos nuevos, terminar sus correcciones.
11. **Sin zoom en el video** (13-nov: "queda raro, se ve demasiado cerca"): el video de él siempre a
    tamaño normal. Para que la imagen se vea GRANDE como en la referencia, **el video se desplaza hacia
    abajo** (`"desplazar": true`, `caja: [0, 0, 1080]`): la imagen va a todo el ancho arriba, tapa la
    parte de arriba del video, y su frente queda bajo el título con separación. Nunca encoger la imagen.
    No tocar los videos que ya tienen ✅ (41 y 42 se quedan como estaban). **Siempre un título** bajo la imagen ("Toca 2 veces para saber
    el resultado", "Yo:", …), variando entre videos del mismo Short.
12. **Revisar SIEMPRE el último segundo** (13-nov, video 70): el final se corta justo antes de que se
    incline o se acerque a la cámara para apagarla. Mirar el último segundo a 10 fps en cada video.
13. **Cambios del 16-nov**:
    - Las carpetas nuevas traen **un bruto con 3–4 tomas** del mismo Short, cada una con otra camiseta
      (p. ej. "Video 100-103"). Se separan por el cambio de color de la camiseta y cada toma es un video;
      el proxy se enlaza como `v100.mp4 … v103.mp4` (`ln`, mismo archivo).
    - **Imágenes más grandes** en general (media pantalla si hace falta).
    - **Todos los videos llevan la música del Short de referencia** (`"audio"` en `videos.json`;
      `render1080.sh` exporta con sonido si lo tiene). YouTube bloquea la descarga desde aquí ("Sign in to
      confirm you're not a bot"): Angel pasa los mp3 de cada Short.
14. **Zona segura arriba** (16-nov): TikTok/IG/YouTube tapan ~150 px de arriba → la imagen empieza en
    `caja[1] ≥ 150` y sin huecos vacíos dentro de la imagen (recortarla al contenido).
    **Música**: buscar el tramo del Short en la canción completa (palabras de whisper en inglés/español);
    si el Short va "slowed", medir la velocidad con dos palabras (p. ej. 100–103: ×0,909 con `atempo`)
    y nivelar el volumen (~ −12,5 dB de media).
15. Su Drive: cuando marca un video como hecho (✔ en WhatsApp) lo borra; **los que quedan en la
   carpeta son los únicos pendientes**.

## Imágenes y textos por video (lote del 6-nov)
| Video | Imagen | Texto |
|---|---|---|
| 1 | navidad-v1.webp | Toca 2 veces para encontrar el 4º objeto |
| 2, 3 | funciono-hd.jpg | — |
| 4 | sandias.jpg | Yo veo 16 sandías... y tú? |
| 5 | bananas.jpg | Yo veo 16 bananas... y tú? |
| 6 | estadio-rojo.jpg (Marryto en estadio, diferencias) | Encuentra las 3 diferencias |
| 7 | estadio-verde.jpg | Encuentra las 3 diferencias |
| 8, 9 | ojos-80.png | Toca 2 veces y cierra los ojos al 80% |
| 10, 11 | senal-bateria.png | Cuál eres tú ahora mismo? |
| 12 | sopa-balon.jpg (sopa de letras "balón") | — |
| 13 | sopa-perro.jpg ("perro") | — |
| 14 | gatos.webp | Toca 2 veces y cierra los ojos al 80% |
| 15 | senas.jpg (abecedario de señas) | Dale 2 veces en la 1ra letra de tu nombre |
| 16 | numeros-20.jpg (mueve tres números = 20) | — |
| 17 | cuarto-objeto.jpg (encuentra el 4º objeto) | Toca 2 veces para "ver" el cuarto objeto |
| 18 | error-dias.jpg (¿puedes encontrar el error?), pequeña arriba | — |
| 19 | yate-diferencias.jpg (Marryto con IA en un puerto, 3 diferencias) | Encuentra las 3 diferencias |



## Reglas de Fernando (21-nov-2026) — OBLIGATORIAS, avisó que no las repetirá
- **Calidad antes que cantidad:** máximo **10 videos al día** (contrato 10–15), revisados uno por uno. Prefiere 10
  bien que 30 con 28 mal.
- **Letras:** nada de letra simple. Fuente **Cocogoose** (la de sus retos/entrevistas), gordita, con **trazo
  (borde) + sombra + resplandor**, muy llamativa y legible (son para niños). Referencia: "ESPERA A VER ESTO".
  En su Premiere: trazo, sombra paralela, resplandor, sombra blanca, temblor de entrada y desfase rojo/azul.
- **Emojis de iPhone** (Apple), nunca los de Google/Noto.
- **Nada de cortes feos arriba:** prohibido ver su fondo/la imagen encima y arriba la franja del video. Si la
  imagen no llega arriba: imagen completa a todo lo ancho **pegada arriba (y=0)** y abajo su cara SIN cortes.
  **Corrección 23-nov: tampoco franja negra arriba** (162–167, 170): `caja=[0,0,1080]`,
  `textoY = 1080·imgAspecto + 14`, `bajar=0`. Igualar o mejorar la referencia, nunca peor.
- **Duración (23-nov):** los de imagen + reacción, **6–7 s**. 168 empieza cuando apunta arriba con el dedo
  (≈23,5 s); 169: el texto rápido del medio termina en "perderse." 
- **Duración y ritmo como el ejemplo** (168–169 duran lo del Short; 161 al ritmo de la música; 179–181 las
  transiciones al beat).
- **Leer bien las instrucciones** (p. ej. cámara lenta en 187–188).
- Si el video de arriba es de mala calidad, rehacer sus letras por encima (189–190).

## Correcciones de Fernando (23-nov, tarde) — "HAZLO IGUAL QUE EL EJEMPLO"
- **Sombra que se vea** (lo pidió 5 veces): `estiloCoco` lleva sombra paralela abajo-derecha más allá del trazo
  + halo oscuro difuso doble (como el ejemplo del 161). Comprobar a tamaño real que se note.
- **Copiar el ejemplo tal cual:** mismos textos (también el de arriba de la imagen, con su ortografía),
  misma composición. 162–164: franja negra arriba CON el título "SON 1 O 2 IMAGENES??", imagen a todo lo
  ancho y "TOCA 2 VECES Y DESCUBRELO" abajo. 170–172: franja negra arriba (la imagen no llega arriba).
  Esto manda sobre la regla del 23-nov de quitar la franja: la franja negra vale si el ejemplo la tiene.
- **168–169:** duración del ejemplo (58,9 s) y **el mismo texto** (`scripts/marryto/texto_168.txt`, 321
  palabras sacadas cuadro a cuadro del Short). El Short pone "300PPM" pero va a ~356 ppm: se copia igual
  (cuenta atrás 3-2-1 hasta 4,53 s). Su bruto son **2 videos en uno**: **168 = camiseta roja** (28,2–58,2 s
  del bruto; 24-nov: desde 30,05, cuando ya apunta arriba) y **169 = amarilla** (1,95–26,9 s, ya apuntando), cada uno **en cámara lenta** hasta durar 58,9 s (proxies
  `v168.mp4`/`v169.mp4` hechos con `setpts` + `framerate` a 60 fps; ya no son enlaces al bruto).
- **179–181: cada cambio de foto en el INICIO DE COMPÁS** (`scripts/marryto/ninos_179_181.py`): compases de
  2,055 s (bombo + palmada) en 6,25 8,30 10,36 12,41 14,47 16,52 s de la canción; la foto entra de golpe con un
  "punch" de zoom. (25-nov: a mitad de compás no vale, Fernando lo nota.) "Niños:" en **azul**, "Padres:" en **rojo**.
  26-nov: la canción **desde el principio** como en la versión anterior (gustaba más) y cambios en 4,19 6,25 8,30
  10,36 12,41 14,47; el título de arriba también con "niños" azul y "padres" rojo (`textos[].colores`).
  180 usa las mismas fotos del Short original (recortadas, etiquetas en Cocogoose).
- **161:** la canción es el audio del Short (8,06 s): el video no puede pasar de ahí o vuelve a empezar.

## Reglas nuevas (17-nov)
- **Música en bucle:** el Short se repite al terminar, así que la música **no puede acabar a mitad de
  frase ni de golpe**: el video termina en un **hueco** de la canción (pausa entre frases). Buscar los
  huecos con `python3 scripts/marryto/huecos.py <música> 5.5 10.5` (y la letra con whisper) y fijar
  `duracion` para que el corte caiga ahí, sin pasar del momento en que se acerca a la cámara.
- **Sin fundido final (18-nov):** la música suena hasta el último cuadro (el Short se repite en bucle);
  la pista siempre más larga que el video.
- **Textos (corrección de Fernando, 18-nov):** el título como "Adivina el personaje": recuadro blanco por línea,
  **pegadas sin hueco**, letra blanca con borde negro. Los números/opciones en pastillas como "Dale like a
  este vídeo sin usar", **del color de su ropa** (camiseta roja → pastilla roja y letra blanca; amarilla →
  amarilla y letra negra; verde → verde). Que se vea muy llamativo y jugar con esto en cada video sin que lo pidan.
- **Si la referencia muestra primero un video y después la reacción (159–160), copiar esa estructura** (`intro`:
  video del Short a pantalla con su texto, luego la reacción con sus textos por toma; la música sigue).
- **Inicio:** empezar en el gesto clave (apuntando arriba, acercándose a la cámara, tocándose la barba),
  no cuando se acomoda el pelo o se prepara.
- **Títulos que piden interacción:** siempre del tipo "Toca 2 veces para verlo", "Dale 2 toques y
  compártelo", "Dale like si…" (engagement), nunca solo una pregunta.
- Si la referencia lleva un **video** arriba, todos los videos de esa carpeta llevan video (variantes:
  espejo, otro encuadre, color), nunca una foto fija.
- Duración: la de la referencia si su coreografía es más larga (115–117 ≈ 10 s, incluye el "esperen"
  y el señalar abajo).

## Hechos
- 20-nov-2026: lote 161–190 (menos 181). Música sacada de cada Short (Jingle Bell Rock, Jumper, wrap slowed,
  Run it back, audio propio). `outro` (Reaccion.tsx): tras su reacción, el video del Short a pantalla con su
  audio (189–190 rayo, 179–180 slideshow niños/padres). No voltear imágenes con texto o logos (Tangled).
  Pendiente: 181 con otras fotos niños/padres.
- 19-nov-2026: lote 136–160 (25 videos). Imágenes de Angel (Gemini) + propias (tenedor, lápices, personas,
  días, ¿Funcionó? c/d). 157–158 pastillas del color de la camiseta (`pastillasFondo`/`pastillasColor`).
  159–160 video de los pisos arriba (solo los primeros 6,8 s del Short; después sale la reacción del otro).
  Música: 136–138 y 141–143 con Farruko a falta de sus Shorts (confirmar). Sin fundido final, corte en hueco.
- 16-nov-2026: lote 104–135 (carpetas "Video 104-107" … "Video 134-135", una toma por camiseta).
  - Tomas separadas por color de camiseta; inicio = cuando ya actúa (revisado a 5 fps los 2 primeros
    segundos), final antes de acercarse a la cámara (ancho de la cara con MediaPipe). Si arranca quieto,
    Angel lo corrige: 105 "ya con el teléfono", 106 "ya acercándose con el dedo", 107 "teléfono en la mano sorprendido".
  - 104–107: arriba va el **video** del Short (no una foto): `imagen` puede ser un `.mp4` (se reproduce
    sin sonido). 104 original, 105 espejo, 106–107 foto de calle de Angel. Música = audio del propio Short.
  - 115–117: sin imagen, textos libres encima del video con `capa` (PNG transparente 1080 × 1920, no
    mueve nada); años alternando edades de niños (2016/2017, 2015/2018, 2014/2019).
  - Imágenes hechas aquí (`graficos.mjs`): piel11-a/b/c, dos-seis, examen-a/b/c, ok-a…d, funciono-a/b,
    borroso-a/b/c, anios-115…117. De Angel (Gemini): obj-garaje/jardin/cocina (+ tienda de repuesto),
    obj-gatos (+ b/c/d espejo y encuadre), obj-dona (135), obj-spiderman (134).
  - Música: Angel manda los Shorts bajados (savetube) y se empareja el audio con las canciones completas
    por correlación espectral (`scratchpad`, probando atempo 0.909/1/1.1): wrap slowed (atempo 0.909,
    desde 130.65 s) → 108–114; "Dame hombro" desde 10.08 s → 115–117, 122–124, 127–130, 134–135;
    "Celular do vovô" desde 16.81 s → 118–121, 125–126, 131–133. Volumen medio −12 dB.
  - 111 trae 2 tomas (amarilla y morada) para un solo video: se usó la morada.
- 6-nov-2026: videos 1–14 entregados; rehechos el mismo día en 4K 60 fps, 6,5 s, con las imágenes nuevas.

- 7-nov-2026: videos 15–19.

- 11-nov-2026: lote 61–99 (carpeta "11 NOVIEMBRE"). Entregados 62, 63, 67–69, 73–75, 79–99. Imágenes
  dibujadas por Claude (`scripts/marryto/graficos.mjs`, `scripts/marryto/lote61.py`): letras RAMO/COLA
  (63: "otras letras"), ochos (14), palabras PERRO/GATO/LIBRO (74–75: "no PERRO") y CERDO/CIERVO/
  CANGURO (79–81: "no COCO"), alfabeto sin Q, tono de piel, nombre japonés, pilares, perrito; listas de
  Navidad (82) y trabajos (94). Vacas (88–90) de Angel. Arranques afinados a 10 fps.
  Pendientes por imagen: 61 (supermercado), 64–66 (camiones), 70–72 (loros + número), 76–78 (túnel).
  Las imágenes pegadas en el chat no llegan como archivo: pedirlas en .rar/Drive o una por mensaje.
- 10-nov-2026: 34 y 40 rehechos con imágenes HD nuevas (gallinas-hd, sandias-hd). Videos 41–60:
  41–43 cubo-pieza.jpg ("Toca 2 veces para descubrirlo:"), 44–46 numeros-16.png, 47 triangulos-amarillo.png
  + canción (`audio/v47.mp3`, desde el primer cuadro; su grabación no tiene sonido), 48 teclado-nombre.png,
  49–51 calculo-17.png, 52 dos-ceros.png ("La respuesta es D"), 53–55 libro-edad.png, 56 árbol de
  hámsters / 57 perros / 58 gatos (Angel: "distintas imágenes y cambia el texto según la imagen"; el
  número = animales que se ven), 59 sala-objeto.png (llegó dañada en el .rar: reparada, cojín más
  pequeño), 60 cocina-objeto.jpg. Cámara rápida: 48, 52, 58.
- **Gráficos sencillos dibujados por Claude** desde cero en HD: `scripts/marryto/graficos.mjs`
  (HTML → Chromium 2×, fuentes incrustadas en base64, otros colores que el original).
- 9-nov-2026: videos 34 (gallinas.jpg, "Cuántas 🐔 ves? Yo 9"), 35 (lupita.jpg), 36 (solo texto
  "💛 ARRYT 💛", `sinImagen`), 37 (ciudad.jpg, cámara rápida), 38 (senales-redes.jpg, "Cuál es el tuyo?"),
  39 (papel.jpg, "Cuántos 🧻 ves? Yo 11"), 40 (sandias-40.jpg, "Cuántas 🍉 ves? Yo 10").
- 8-nov-2026: videos 27 (japones-amarillo.jpg), 28 (cuarto-objeto-sala.jpg, "Toca 2 veces para encontrar
  el 4° objeto"), 29–30 (pastillas "Dale like a este video sin utilizar:"), 31–32 (iq-test.jpg; el 32 con
  cámara rápida), 33 (sopa-manzana.jpg). Instrucciones del 27 y 33: "igual pero con otro color".
- 8-nov-2026: videos 20 (moais.jpg, "Cuántos 🗿 ves? Yo 11"), 21–22 (princess-hd.jpg, texto amarillo
  "*Yo luego de darme cuenta:💀*", `textoColor`), 23–24 (barcos-hd.jpg, "Toca 2 veces y cierra los ojos al 80%").
- 7-nov-2026: videos 25 y 26 ("tu próximo viaje": etiqueta + lista, sin imagen; el 25 con cámara rápida).

## Drive y descarga
- Carpeta de Drive de los brutos: `https://drive.google.com/drive/folders/1feFk0foB-ljHA8P64MA0SW4Hb9bkhpM9`
  (subcarpeta del día, p. ej. "11 NOVIEMBRE" → `Video N/`). Las instrucciones ahora son **documentos
  de Google**: gdown.download_folder falla con ellos → listar con `_download_and_parse_google_drive_link`
  y exportarlos con `https://docs.google.com/document/d/<id>/export?format=txt`.
- Formato "pastillas" (p. ej. "Dale like a este video sin utilizar:"): `pastillas` [[izq], [der]],
  `pastillasY`, `pastillasPaso`, `pastillasMargen` (≥ 140, zona segura). Sin imagen ni miniatura de fondo.
- Formato "lista" (Shorts sin imagen): `etiqueta`, `etiquetaY`, `lista` [[col1], [col2]], `listaY`.

## Notas técnicas
- Desde el video 15 los brutos llegan en **4K 60 fps HEVC**: proxy a **1080×1920 y 60 fps** (`-r 60 -crf 17`).
  Un proxy de 1440 px hace que Chrome rechace los cuadros con el disco justo.
- Disco: si un render falla con "Failed to fetch … disk space", liberar cachés (`npm cache clean --force`,
  `uv cache clean`) antes de borrar nada de clientes.

## Pendiente
- Siguiente carpeta: "Video 161" en adelante (hasta 205-206 en el Drive).

## Tercera tanda 182–190 (26-nov) — copiadas del ejemplo
- 182–184: imagen a todo lo ancho pegada arriba y el mismo texto del ejemplo en los tres ("Toca dos veces y
  "encuentra" el 4 objeto"). 185–186: tarjeta ¿FUNCIONÓ? arriba y "Toca 2 veces y prueba". 26-nov: imagen más baja (820 px) para que se le vea más; el fondo de la tarjeta se alarga a los lados (`funciono-c-ancho.png`) para no dejar negro.
- 187–188: Tangled arriba a todo lo ancho, el texto del ejemplo (😭) y "Pista: Fíjense en el cabello." sin fondo;
  **todo en cámara lenta ×1,66** como el ejemplo (9,98 s, termina en el hueco de 9,99 s de la música). Proxies
  `v187.mp4` (amarilla, 1,1–7,1 s del bruto) y `v188.mp4` (roja, 12,2–18,2 s).
- 189–190: el video del rayo con sus letras rehechas en Cocogoose (`outro.letras`); las originales se tapan con
  el propio video desenfocado y bordes difuminados (`outro.tapar`). Tiempos de cada subtítulo sacados cuadro a cuadro.

## 191–200 (26-nov) — copiados del ejemplo
- Instrucciones de los Docs revisadas enteras (texto, imágenes, formato): solo el enlace, y en 195 el título
  "Espera a ver el final 😯". Máximo 10 por día: 191–200 primero; 201–205 después (faltan sus Shorts de ejemplo).
- 191–192: su reacción con el título 7,3 s y luego el pase de fotos del ejemplo (`material/lugares.mp4`) con sus
  etiquetas tapadas por las nuestras en Cocogoose (`outro.letras[].caja`). 193–194: reacción con el título entre
  comillas. 195: él arriba (1080 px, sigue su cara al acercarse) y el bebé abajo (`m195-comp.mp4`), título pedido.
  196–197: reacción + Moana del ejemplo a pantalla completa. 198: niños ahora (ejemplo) → su primer plano con el
  azúcar → él comiendo (ojos abiertos) → el salto del ejemplo, con las etiquetas en Cocogoose (`m198-comp.mp4`).
  199–200: franja negra con el título, los bailarines del ejemplo ampliados y su reacción debajo (`m199-comp.mp4`).
- La música de cada uno es la del Short de ejemplo, en el mismo tiempo (`audio/m<grupo>.mp3`, −12,3 dB).

## 201–205 (26-nov) — copiados del ejemplo (Shorts que mandó Alejandro en un .rar)
- **Corregido 27-nov (me equivoqué de ejemplo):** 201–202 = el tuit de la silla con "Yo después de darme cuenta:" (toma roja 6,9 s / azul 21,8 s, se agarra la cabeza) y 205–206 = la ilusión con "Cuál se está moviendo?". Comprobar SIEMPRE el ejemplo de cada carpeta con el enlace del Doc, no adivinar por el contenido.
- (antes) 201–202: ilusión arriba (del ejemplo) y su reacción abajo con "Cuál se está moviendo?". 203: su reacción a
  pantalla completa con el recuadro de las manos y "Solo el 0.1% de la gente puede hacer esto:". 204: cartel
  leetspeak arriba y abajo en dos mitades "Gamer" (toma azul, tranquilo) y "No Gamer" (amarilla, frustrado).
  205 (azul) –206 (roja): el tuit de la silla arriba y "Yo después de darme cuenta:" con su reacción.
- `outro.letras[].x` para textos no centrados (Gamer / No Gamer). Composiciones en `material/m20X-comp.mp4`.

### Correcciones 191–200 (26-nov)
- **Salieron sin sonido:** `render1080.sh` solo miraba `audio`; ahora también `outro.audioTodo`.
- 192 empieza ya apuntando arriba (12,7 s). 196 empieza cuando él ya habla (1,8 s), con SU voz y la canción
  "A1 – It's just a burning memory" (`audio/burning-memory.mp3`, desde el inicio como el ejemplo) por debajo.
  197: la misma canción + una voz de IA al principio ("Éramos demasiado jóvenes para darnos cuenta", como el
  ejemplo) — voz Richard (eleven_v3, `[sorprendido]`, toma 1 de 2, ~100 créditos con permiso del 26-nov): `voz/v197-1.mp3`. 198: el audio original del ejemplo al principio.
  199–200: recorte limpio de los bailarines (y 81–253 del Short a 360 px: sin restos del título ni del texto de
  abajo); 200 empieza con la cara de confundido (18,3 s).

### Correcciones 27-nov (191–204)
- **Letras sin desvanecimiento** (rompe el bucle): `outro.letras` aparecen de golpe.
- 191–192: intro de 3 s y **cada foto a la par con su voz** (`scripts/marryto/lugares_191.py`: cada foto dura su
  frase, entra cuando la voz la nombra). 28-nov: el audio del Short sigue sin cortes (38,4 s, como el original); intro 4 s.
- 195: su reacción cuando el bol **cae al suelo** (28-nov: el video del bebé a 1,1× para que caiga a 10,6 s; toma desde 6,45 s; dura 12,7 s como el Short, la canción NO se repite).
  final y el audio sigue con el inicio del Short, como el bucle).
- 198: sin dejar la cuchara de vuelta (azúcar 3,8–6,25 s) y luego el azúcar que se le cae al comer (14,3–15,82 s).
- 201–202: la reacción empieza cuando aparece la chica sentada (1,6 s): roja desde 5,66 s, azul desde 18,1 s
  (sonríe y luego se da cuenta, como el ejemplo).
- 204: amarilla más centrada y las dos caras un poco más abajo (más margen bajo "Gamer / No Gamer").
- **191–192 rehechos (28-nov, a petición de Alejandro):** voz propia de Richard (ElevenLabs, `scripts/marryto/locucion_191.json`,
  toma 1 de 2, ~700 créditos con permiso) frase a frase, cada foto ≥ 3,4 s con su frase dentro (entra 0,35 s tras el
  cambio y acaba antes del siguiente), música "It's just a burning memory" debajo, mezcla con numpy a −14 LUFS; 40,2 s.

## 206–230 (28-nov)
- Ejemplos emparejados por el **título real del enlace del Doc** (oEmbed de YouTube), nunca adivinando.
- Imágenes de arriba rehechas en alta (los Shorts vienen a 360 px): 209–210 lista de meses (Montserrat 900 + emoji 👶 de
  iPhone, `material/meses.png`), 211–212 ajedrez con el título rehecho (`ajedrez-titulo.png`), 213–214 uniformes a todo lo
  ancho **sin espacio en blanco** (pedido del Doc), 215–216 cabeza + "TOCA DOS VECES Y GIRA TU TELÉFONO" (`cabeza-texto.png`).
- 207–208: pide imágenes de IA "en otro contexto" (Marryto en GTA 6 con Lucía y vestido de Superman): prompts para Gemini.
- 207–208 (28-nov): imágenes de Gemini de Alejandro (GTA 6 con Lucía / Superman), A a la izquierda y B a la derecha
  (`material/dif-gta.jpg`, `dif-superman.jpg`). Gemini solo aplicó 2 diferencias de 3: la tercera la puse yo (cartel
  pequeño de VICE CITY a verde / zapatilla de abajo a verde) para que "Encuentra las 3 diferencias" sea verdad.
  29-nov: Alejandro pide "Encuentra las 4 diferencias": añadí una cuarta en la imagen B (camiseta de Lucía a rosa /
  logo de Twitch a verde, con borde suave; originales en `material/orig/`). 207 acaba en 8,33 s (hueco de la canción a
  5,93 s) antes de que deje de actuar y se acerque a apagar la cámara.
- 217–230 (28-nov): imágenes de arriba recortadas del ejemplo y ampliadas a 1080 (`generaciones.jpg`, `teclado.jpg`,
  `duermes.jpg`, `pelucas.jpg`, `abuelos.jpg`, `patricio.jpg`) y la tarjeta de Lupita rehecha con emojis de iPhone
  (`lupita.png`). Ojo al recortar: medir el recuadro sobre el fotograma real (bbox con numpy), no a ojo sobre la hoja.
- **Correcciones de Alejandro 209–230 (28-nov)** (`scripts/marryto/correcciones_209_230.py`):
  - **Duración mínima ~6–7 s** por video (alguna excepción un poco más o menos). Si el audio del Short es más corto
    (5–6 s), la canción se **empalma consigo misma** donde suena igual (±0,4 s de espectro, fundido de 40 ms): repite
    un trozo para alargar o lo quita para acortar, y el final sigue siendo el del Short (el bucle queda natural).
  - **Nunca mostrar sus indicaciones**: en 210 dice "…voy a poner que nazco en mayo… me voy a poner como triste"
    (9,1–18,3 s del bruto): el video empieza después, ya actuando, y el título pasa a "MAYO:".
  - Cortar **antes de que deje de actuar** y vaya a apagar la cámara (209, 221); empezar ya apuntando arriba
    (222, 224) o tocándose la barbilla (221).
  - **29-nov: nada de repetir la canción** (Alejandro lo notó en 228–230). Pedir la canción original y tomarla
    seguida: 223–230 usan "AGUA" (Maluma, Shakira) desde 30,124 s (`public/marryto/audio/canciones/agua.mp3`), cada
    video acaba en una pausa (5,99 s o 7,31 s). El empalme consigo misma solo como último recurso, y avisando.
  - 223 empieza ya apuntando arriba (3,25 s), sin que se vea cómo se acomoda el pelo.

## Correcciones 30-nov (209–227) — reglas nuevas
- **Música: NUNCA empalmar, repetir ni cortar a mitad.** La canción del Short (o la original) seguida desde su inicio y
  el video acaba en una pausa (`huecos.py`). "Si hay un error en un video, no recrees el mismo error": aplicar la
  corrección a todos los parecidos. 209–210 y 221–222 rehechos así (6,17 / 6,56 / 7,99 s).
- **Imagen que se ve mal → recrearla con IA** (Canva generate-image con la del ejemplo como referencia; exportar con
  un diseño de Canva a PNG para tenerla a 1080). 217–218: `generaciones-ia.png` (las 8 generaciones, nítida).
  Excepción: fotos de colegialas/menores (213–214 uniformes) NO se generan con IA: mediana de los cuadros del ejemplo
  + escalado limpio (`uniformes-hd.png`) y más pequeña.
- **Imagen de baja calidad o que tapa el pelo → no a todo el ancho** (`caja` más estrecha) con la banda de arriba
  blanca (`fondoArriba: "#fff"`), como en los ejemplos (213–218, 227).
- **Si su cara queda muy arriba → bajarle** (`bajarVideo`, px; nunca deja hueco bajo la imagen): 223–224.
- **Reacción que se corta → entera a cámara rápida 1,5x** (`velocidad` con `duracion`): 227 = 2,0–13,0 s del bruto
  en 7,31 s con AGUA seguida.
- 30-nov (2ª ronda): Alejandro mandó las imágenes en alta (`uniformes-alta.jpg`, `generaciones-alta.jpg`,
  `abuelos-alta.jpg`): usarlas. Uniformes con **poco** blanco alrededor (caja 1020 px). **Pelo de Marryto: frenteY mide
  la frente, el pelo sube 100–150 px más** → en 215–216 imagen a 740 px y `bajarVideo` 170 para que nunca le tape el pelo.
- 30-nov (3ª): 215 con la reacción entera (3,0–10,7 s del bruto) a 1,38x dentro de su canción (5,57 s); 221–222 con
  la imagen de "¿Cómo duermes?" en alta que mandó Alejandro (`duermes-alta.jpg`, se ven las 15 posturas).

## Diciembre 2026 (1-dic): nuevo mes, videos 1–18
- Carpeta de Drive `11mrpdv7DwCF5imOup-5CWohlICk2rdEp`: 9 carpetas (1-2 … 17-18), cada una con su .mov (2 tomas:
  camiseta azul Adidas / chaqueta blanca) y un Doc con solo el enlace del Short de ejemplo.
- Para no pisar los de noviembre (claves 1–230 en videos.json) las de diciembre van con clave `dN`
  (proxies `public/marryto/proxies/vd1-2.mp4` …, composición `Marrytod1`).
- Ejemplos: 1-2 E1QRTHOriJ8 "Ves algo raro en esta foto?" · 3-4 Wwpvx3eFrdc "Lo podies ver?" (cierra los ojos al 80 %) ·
  5-6 wZ1w7VpsrQk "7 animales escondidos" · 7-8 Yiw9PyNHMkQ "huevos" · 9-10 WHch06HaomA "Lee esto" · 11-12
  _7ZFRxmGKio "1 imagen o 2" · 13-14 FAWbjH6AZdY "4 diferencias" (su indicación: él vestido de Papá Noel / del Grinch,
  imágenes con IA) · 15-16 WgMiK7XmRDw "Responde sin usar: sí, sip…" · 17-18 afXJpL7NKHU "Toca 2 veces y gira el móvil".
- 13–14 (2-dic): imágenes de Gemini de Alejandro (Papá Noel / Grinch; "Grinch" se bloquea en Gemini por derechos → describirlo como "duende navideño verde"). 4 diferencias con `scripts/marryto/diferencias_dic.py`: Papá Noel = estrella del árbol azul, pompón verde, espiral rosa, hebilla plateada; Grinch = nariz roja, pompón amarillo, arete dorado, regalo de la derecha azul.
- Diciembre 1–18 (2-dic): `scripts/marryto/diciembre.py` (claves d1…d18; proxies por video = enlaces duros a
  `vd<par>.mp4`). Imagen de arriba = recorte 1:1 de la miniatura 1080 del Short; música = audio del propio Short
  (`public/marryto/shorts/dic/ej<par>.mp4` → `audio/md<par>.mp3`), duración = la canción (3,6–6,7 s). Tramos elegidos a
  ojo (2 cuadros/s). `bajarVideo` 90 (130–140 en 11–14) para no taparle el pelo.
- Correcciones (2-dic, 2.ª ronda): **sin banda blanca alrededor de la foto**: "hazlo como el video original" → la imagen
  flota sobre su video a pantalla completa (`sinBanda`, `desplazar: false`, `separacion` 130 para dejar libre el pelo); el
  bloque imagen + título se encoge lo justo. Se aplica a todos menos 13-14 (3-4 desde la 7.ª ronda, con `dic-3-4-alta.jpg`, la foto que mandó).
  Fotos nuevas en alta (que mandó él): 1-2 `dic-1-2-alta.jpg` completa, sin recortar, con "Ves algo raro en esta foto?"
  encima en blanco con borde (`scripts/marryto/titulo_foto_dic.py`), 5-6 `dic-5-6-alta.jpg`, 11-12 `dic-11-12-alta.jpg`.
  6 empieza ya riéndose (13,6 s); 10 empieza en la 2.ª vez que apunta arriba (15,6 s); 15-16 dice "Yo:", no "Nosotros:".
- Correcciones (2-dic, 3.ª ronda): **nunca cortar la reacción al final**. Duración 5–7 s: la reacción completa con
  cámara rápida (`velocidad` hasta 1,6x; tabla `COMPLETA` en `diciembre.py`); si ni así cabe, se deja completa aunque
  pase de 7 s (18: 8,5 s). Si la canción del Short dura menos que el video, se repite en bucle (`audioBucle`), como
  suena el Short al repetirse. 1-2: imagen más grande con zoom 1,15 anclado arriba y `separacion` 60.
  `ojos.py` mide ahora el bruto que se ve con cámara rápida (duración × velocidad).
- Correcciones (2-dic, 4.ª ronda): **canciones completas** que mandó él en `public/marryto/audio/canciones/`
  (`se-me-nota.mp3` 7-8 desde 43,238 s · `grandpas-cell-phone.mp3` 9–12 desde 16,859 s · `super-funk.mp3` 15-16 desde
  26,084 s · `agua.mp3` 17-18 desde 30,126 s), medidas con `scripts/marryto/buscar_cancion.py` → ya no se repite nada.
  10 dura 5 s (1,6x); 17 acaba antes de que vaya a la cámara a apagarla (10,2 s); 18 empieza tocando el móvil con los
  dedos; 6.ª ronda: desde el segundo 2 del anterior = 16,8 s del bruto, ya con el móvil en la mano tocándolo. 5.ª ronda: 16 acaba en 24,5 s (antes de ir a apagar la cámara); 17 empieza tocando el
  móvil (2,0 s).
- 7.ª ronda (2-dic): 3-4 con su foto en alta flotando; 4 empieza ya tocando la cámara (13,45 s) y sigue la reacción
  completa hasta 21,7 s a 1,3x (6,35 s).

## 8.ª ronda (3-dic) — audio de Fernando muy molesto ("9 de 18 mal")
- Bien: 1, 2, 7, 8, 9, 10, 14 (rehecho igual, ver abajo), 15, 16.
- 3: empieza en 1,5 s (antes se veía el cambio de cara normal a la cara del video). 3-4: el audio del Short traía las voces y
  el "AAAAHHH" de los de las instrucciones → AGUA limpia (`agua-nivelada.mp3` desde 30,126 s, coincidencia 0,94), 5,99 s
  (pausa 36,12 s); 4 a 1,38x. Foto a 800 px (`bajarVideo` automático).
- 5-6: la libreta venía cortada (también en el Short) → rehecha en HD, ancha a dos columnas
  (`scripts/marryto/animales_dic.mjs`, Patrick Hand, `material/dic-5-6-hd.png`) a 1000 px; título "Dale 2 Toques\npara
  encontrarlos"; Celular do vovô completa (16,859 s), 5,92 s.
- 11-12 imagen a 1000 px y título 66 px; 17-18 imagen a 900 px. `GRANDE` en `diciembre.py`: la imagen se queda grande y su
  video baja lo justo (`bajarVideo` = fin del título + 130 − frente); lo de arriba se rellena con su video desenfocado
  (`Reaccion.tsx`, rama sin banda).
- 13 (y 14, mismo error): "Encuentra las 4 diferencias" tenía 4 → ahora 3 (`diferencias_dic.py`: sin la espiral rosa / sin el
  arete dorado). Canción completa en 13-14.
- Archivos renombrados `N-diciembre.mp4`; captura de la calidad de exportación `calidad-exportacion.png`.


## Diciembre 19–31 (6-dic) — primera tanda con la ZONA SEGURA nueva
- Drive (misma carpeta de diciembre): Video 19, 20-21, 22-23, 24-25, 26-27, 28-29, 30-31 (hay más hasta el 50). Cada bruto
  trae 2 tomas: camiseta del **Milan** y camiseta **amarilla** "emestudios". Proxies `vd<par>.mp4` (60 fps).
- **Transcribir SIEMPRE el bruto antes de pedir nada**: en 30-31 Marryto dice cómo quiere las imágenes de las diferencias
  (toma Milan: "como si fuera un duende de Navidad con regalos"; toma amarilla: "en una playa con sol tomando algo"). La
  primera vez pedí a Alejandro otras (estadio/mercadillo) por no haberlo transcrito: hubo que repetirlas.
- Ejemplos (Shorts que mandó Alejandro en .rar, `shorts/dic/ej<par>.mp4`): 19 "El que puede leerlo" (cartel leet + Gamer /
  No Gamer) · 20-21 "Cuál es el mejor?" (uniformes, "Toca doble en el mejor") · 22-23 "Sabes qué pone?" (VIDEO de las chicas
  de rosa arriba, "cierra los ojos al 80%") · 24-25 "Quién es?" (árbol de futbolistas, "Toca 2 veces en el más listo") ·
  26-27 "Que has visto?" (ardilla/caballo, "Toca 2 veces y gira el móvil") · 28-29 "Con qué le diste?" (pastillas "Dale like a
  este vídeo sin usar:", **del color de su camiseta**: amarilla/negro, roja/blanco) · 30-31 "Sabes cuáles son?" (3 diferencias).
- Música (`buscar_cancion.py`): 22–29 AGUA limpia desde 30,126 s; 30-31 Celular do vovô desde 16,859 s; 19 y 20-21 la del
  Short 19 ("Llegó Kevin White…", 7,83 s; 20-21 acaba en su pausa de 6,85 s).
- `scripts/marryto/material_dic19.py` (recortes sin el texto del Short, video 22-23 en ida y vuelta, `m19-comp.mp4`),
  `scripts/marryto/diciembre19.py` (config: imagen desde y 260; si baja de y 778, 684 px de ancho centrada; título en la caja
  198–882; su video bajado para dejar libre el pelo), `scripts/marryto/render_dic.sh` (→ `enviar/diciembre/N-diciembre.mp4`).
  `fichas` en `Reaccion.tsx`: pastillas sueltas colocadas a mano en la zona segura (a la derecha solo por encima de 778 o
  por debajo de la barbilla). Comprobado con la plantilla encima de un cuadro de cada video.
- **Correcciones 7-dic (Alejandro, "todos los videos están mal en una cosa"):**
  - **Nunca más el relleno desenfocado arriba** (su video bajado con blur encima): la imagen va rodeada de **fondo blanco**
    arriba y a los lados (banda blanca de y 0 al final de la imagen, `desplazar: true` + `fondoArriba: "#fff"`); su video
    sigue debajo con el pelo libre. `sinBanda` con blur queda prohibido.
  - 19: el cartel era "enano" → 684 px (lo máximo en la zona segura), sobre blanco; mitades Gamer / No Gamer debajo
    (etiquetas a y 1012, "No Gamer" centrada en x 711 para no entrar en la columna de los botones).
  - Música: los 4 Shorts de ejemplo 22-23 … 28-29 llevan el MISMO trozo de AGUA ("Porque cuando me han…", comprobado con
    whisper y correlación 0,95): por eso suena igual. Avisarlo siempre que pase, para que no parezca un descuido.
- **Correcciones 8-dic (Alejandro): "encájalo como el video original"** (medido en cada miniatura del Short):
  - 22–27 y 30-31: su video a pantalla completa **quieto** (`videoFijo`: sin bajarlo, sin zoom, sin desenfoque y **sin fondo
    blanco**) y la imagen flotando encima como en el Short (22-23 790 px, 24-25 740, 26-27 720, 30-31 A|B de 986 px desde y 244);
    el texto pisa el borde de abajo de la imagen (acaba 40 px por debajo) y queda por encima de los ojos. Tabla `ENCAJE` en
    `diciembre19.py`. 22-23 en 2 líneas como el Short ("Toca 2 veces y / cierra los ojos al 80%", 56 px).
  - 20-21: como su Short, la foto de los uniformes a **todo el ancho seguro** (986 px, y 244) con su borde blanco y su video
    justo debajo; "demasiado blanco / chiquita" con 863 px. Recorte de la miniatura (`dic-20-21.jpg`; la foto en alta se perdió).
    **Acaban antes de que se acerque a la cámara a apagarla**: 20 hasta 11,7 s, 21 hasta 22,9 s.
  - 19: **fondo gris (56, 54, 55) del Short**, el cartel con su trozo de puerta (692 px desde y 250) encajado en el gris, raya
    oscura debajo, mitades desde y 1000 y etiquetas a y 1058 (62 px).
  - 30-31: imágenes de Gemini de Alejandro (duende con regalos / playa con coco) en `material/orig/dif-*-gemini2.jpg`;
    `scripts/marryto/diferencias_dic30.py` hace B con **2 cambios** (el título dice 3): duende = cascabel dorado → plateado y cinta
    amarilla del regalo de la derecha → morada; playa = letras "emestudios" rojas → azules y pajita blanca → rosa (la pajita con
    máscara dibujada a mano: por color se manchaba la espuma del mar). A | B en PNG transparente, sin fondo, como el Short.
  - `src/marryto/entrada.tsx`: entrada solo de Marryto para renderizar (si falta una fuente de otro cliente no se cae).
- **8-dic: se reinició el servidor y se perdió `public/marryto`** (no va en git). Se recupera solo: brutos y Docs de Drive,
  miniaturas de YouTube, fuente Cocogoose (dafont, Pro Regular trial), Montserrat (@fontsource), zona segura e imágenes del chat
  (se pueden sacar del historial de la conversación, .jsonl). **No** se recupera: canciones que mandó él (agua.mp3,
  grandpas-cell-phone.mp3…) ni los Shorts del .rar (YouTube bloquea la descarga) → pedírselos otra vez.
- 8-dic (2.ª): Alejandro reenvió el .rar de Shorts (se abre con `unar`, `apt-get install unar`) y las canciones. Colocados en
  `shorts/dic/ej<par>.mp4` (19 el-que-puede-leerlo · 20-21 cual-es-el-mejor · 22-23 sabes-que-pone · 24-25 quien-es · 26-27
  que-has-visto · 28-29 con-que-le-diste · 30-31 sabes-cuales-son) y `audio/canciones/` (agua.mp3, grandpas-cell-phone.mp3,
  kevin-wai.mp3). `agua-nivelada.mp3` = agua.mp3 +9,6 dB con limitador (el original suena 9,6 LUFS más bajo que el Short).
  20-21 usan ahora la canción completa de Kevin Wai desde 10,091 s (coincidencia 0,91–0,94); el 19 sigue con el audio de su Short.
- **Correcciones 8-dic (2.ª ronda):** 19 cartel 750 px (gris hasta y 1050, etiquetas a y 1108). 20-21 la foto **igual que el
  Short**: 1020 px con 30 px de borde blanco desde y 30 (Alejandro: "es necesario que sea igual"; esto pisa la franja de arriba de
  la zona segura). 23 acaba en 24,9 s; 24 = 1,7–12,0 (ya apuntando arriba); 25 acaba en 23,9 (antes de ir a apagar). 26-27
  imagen y texto 60 px más arriba (y 200; a Marryto no le gusta que le tapen tanto el pelo). 30-31: A | B grandes (519 px cada
  una) juntas arriba con **marco azul** de 14 px (`dif-*-marco.png`, como el Short de 13-14) y su video bajado lo justo.
  28-29 re-renderizados con el material recuperado.
- 9-dic: 28 acaba en 9,1 s (en 9,3 ya se inclina para apagar la cámara) y sus pastillas amarillas llevan la letra negra con **borde blanco** (`pastillasBorde`).
- **9-dic (Marryto, grabación del chat en Drive): MÁRGENES REALES.** El recuadro estrecho de la plantilla (≈135 px a los lados,
  ≈270 arriba) es "NO esto"; los márgenes son **≈100 px a los lados y ≈190 arriba**. "Toque más de espacio de izquierda a derecha,
  que no esté al límite; no pasa nada si se ve el fondo blanco" (20-21: foto de 900 px desde y 200 sobre blanco). **El texto no
  pisa la imagen** (24-25 debajo: "no se ve la mano del 4"; 26-27 solo 25 px) y **no se achica**: si falta sitio, la imagen sube
  (24-25 720 px desde y 180; 26-27 700 px desde y 190). Le gusta el 19 porque arriba no se ve el techo de su cuarto.
  **Empezar más tarde: que no se vea el cambio de cara normal a cara de video** (20 desde 2,5; 21 14,45; 25 13,2; 26 2,7; 27 19,6).
  Aprobados: 19, 22, 23, 28, 29, 30, 31.

### 10-dic: fondo blanco en todos
- Marryto vio el 24 y el 26: "Está bien, pero prefiero que pongas el fondo en blanco o en negro, para que se vea mejor el vídeo".
  A la pregunta "¿con ese o con los que te mandé?" respondió "con todos en general" (con el fondo como el 20, que aprobó: "Así sí").
- Regla nueva: **la imagen va sobre una banda blanca** que llega hasta el final de la imagen, y su video baja debajo
  (`desplazar` + `fondoArriba "#fff"`, separación de 70 px de la frente). Ya no se pone la imagen flotando sobre el video.
- Aplicado a 22–27. Los títulos de 26 le gustaron ("así mejor los títulos"): se mantienen el tamaño y la posición.
- 19 (gris), 28-29 (pastillas sin imagen) y 30-31 (marco azul) ya tenían fondo propio y no se tocaron.
- Las versiones anteriores están en `out/marryto/enviar/diciembre/versiones-anteriores/9dic/`.
- Luego Alejandro: 24-25-26-27 "mejor con el fondo gris / negro" → `FONDO_PAR` = #262526 (gris casi negro); 22-23 siguen en blanco.
  Versiones blancas en `versiones-anteriores/10dic-blanco/`.

## Diciembre 32–50 (9-dic)
- Drive (misma carpeta): Video 32-33 … 48-49 y 50 (hay más hasta el 66). Brutos sin voz (el 50 dice "no, no, no" muy bajo).
  Alejandro mandó los 10 Shorts en .rar (`shorts/dic/ej<par>.mp4`).
- Ejemplos: 32-33 moto blanca / 36-37 cara / 42-43 moto Harley "Toca 2 veces si ves 2 personas" · 34-35 pueblo nevado
  (esconde "ERES MI PERSONA FAVORITA") / 48-49 "SI LEES ESTO HAS PERDIDO" (esconde "¡ERES UN GENIO!") "…cierra los ojos al 80%" ·
  40-41 gatos en la playa ("YOU'RE SEXY") / 46-47 chicas de blanco "…cierra los ojos un 80%" · 38-39 gelatina "agita el móvil" ·
  44-45 árbol "en el más listo" · 50 sketch "Lo que hacen mis primos pequeños cuando me ven en lugar de saludar" (corte a un clip
  de un hipopótamo y un cocodrilo bailando; su Doc: "que la canción rompa en la transición, ponlo con letras que se vean bien").
- Imágenes (`scripts/marryto/material_dic32.py`): el título del Short está quemado sobre la imagen desde el primer cuadro;
  como son ilusiones no se recorta por encima: se detecta (blanco con borde negro) y se rellena con inpainting (OpenCV).
  48-49 se redibuja entero en alta (Bebas Neue con 3 contornos + Anton desenfocado debajo; fuentes en `public/marryto/fuentes/`).
- Música (`buscar_cancion.py`): 32-33, 36-37, 40–47 AGUA desde 30,126 s · 34-35 y 38-39 Celular do vovô desde 16,859 s ·
  48-49 y 50 canción desconocida → su propio audio (48-49 en bucle, 5,4 s). Si Alejandro tiene esas canciones, cambiarlas.
- `scripts/marryto/diciembre32.py`: fondo gris #262526 detrás de la imagen (regla del 10-dic), imagen desde y 190,
  680–880 px de ancho, título 20 px sobre su borde, su video bajado con 70 px de aire. Reacciones completas ≤ 1,6x.
- 50: su parte (se da la vuelta, "no, no", se encoge de hombros) desde 2,6 s hasta el golpe de 3,8 s de la música y ahí el
  clip del Short (`material/d50-clip.mp4`, con sus franjas negras como en el Short) con su título tapado y el nuestro en
  Cocogoose encima; la música va con paso bajo (apagada) hasta el corte y "rompe" entera en él (`audio/md50-rompe.mp3`).
- **Correcciones 10-dic (Alejandro):** 34, 37, 40, 42–48 se veía el gesto de acercarse a apagar la cámara → acaban 0,5–1 s
  antes (medido a 6 cuadros/s: cortar ANTES de que baje las manos o se incline, no solo antes del cambio de camiseta).
  41 empieza ya tocando la cámara (15,2 s). 46-47 con la foto en alta que mandó (`material/orig/dic-46-47-alta.jpg`).
  48-49 con Super Funk completa (`audio/canciones/super-funk.mp3` desde 26,084 s, la del Short). 50: en el clip se colaba
  un cuadro del chico del Short (su corte es en 3,483 s) → el clip empieza en 3,52 s.

## 11-dic: revisión de Marryto (20–45) y arreglo de 38-39

- Aprobados: 20, 21, 24–27, 32–37, 40–45 (algunos "por válidos porque los necesita ya").
- **Regla más estricta (la repite desde el día 1):** no se puede ver NUNCA cómo empieza a
  reaccionar (cara normal → cara de video) ni el final (cambia la cara / va a apagar la cámara).
  Avisó en 26, 33 (final), 36 y 40 (inicio). Desde ahora: el primer cuadro ya con la reacción
  en marcha (mejor medio segundo tarde que temprano) y cortar antes de que relaje la cara.
  Revisar a 2 fps el bruto y elegir inicio/fin con la cara en pleno gesto.
- 38: tramo 1,0 → **2,6** s (ya riéndose con el móvil). 39: 16,4–27,6 → **17,4–27,3** s.
- 38-39 con **fondo blanco** arriba (`FONDO_PAR` en `diciembre32.py`); el resto de 32-49 sigue gris #262526.
- Versiones anteriores en `out/marryto/enviar/diciembre/versiones-anteriores/10dic-38-39-negro/`.

## Diciembre 51–66 (11-dic)
- Drive (misma carpeta): Video 51-52 … 65-66 (hay más hasta el 79-80). Brutos en `public/marryto/proxies/vd<par>.mp4`.
- Ejemplos (Doc = enlace): 51-52 LgDrdzHpzMk "Lee esto" (Short del propio Marryto; Doc: "en el 1. Mamá ponga PAPÁ y las letras
  de otro color") · 53-54 dTRoYpQkG7w "El profesor:" (Verdadero o Falso; Doc: "Atento al zoom") · 55-56 yyozLR8WzZo
  "¿Cuántos 3 ves?" + "Yo viendo 3:" · 57-58 CJWBhchq9g0 ladrillo de LEGO "¿Dónde lo esconderías?" · 59-60 iV3YcuwPEVw
  "VALES MAS DE LO QUE TE IMAGINAS" estirado, "Toca 2 veces y mira por el agujero del cargador" · 61-62 _4d2AUzfYiA Luffy
  "agita el móvil" · 63-64 2Zhp_aQWDz4 "encuentra el último objetivo" · 65-66 kwQbUsQMJlQ "Encuentra las 4 diferencias".
- Imágenes: `scripts/marryto/material_dic51.py` (51-52 y 59-60 redibujadas en alta; el resto recortes de la miniatura,
  65-66 con el marco azul cerrado por abajo). Config: `scripts/marryto/diciembre51.py` (fondo gris; 61-62 blanco por ser oscura).
- Tramos con la regla estricta del 11-dic (medidos a 5 cuadros/s). 65-66 trae 4 tomas: se usan las 2.ª de cada camiseta.
- Shorts en .rar (11-dic) → `shorts/dic/ej<par>.mp4` (nombres por título). Canciones: 51-52 y 61-62 Celular do vovô
  (7,03 s), 59-60 AGUA (7,31 s); el resto su propio audio (solo música): 53-54 5,38 s, 55-56 6,24 s, 57-58 5,15 s (subido
  de −16 a −11 LUFS, `md57-58-nivel.mp3`), 63-64 y 65-66 la misma canción ("uno, dos, tres… soba que soba", 6,73 s).
  54 y 58 recortados lo justo para caber a 1,6x. 52 empieza en 12,6 s (hasta 12,4 tenía la cara normal: revisado en el render).
- 53-54 "Atento al zoom": en el Short la cara del profesor sale grande (fijo, no animado) → su video a 1,5x
  (`escalaVideo` > 1 en `Reaccion.tsx`: frente justo bajo el título, centrado en los ojos) con proxy 1620×2880 del 4K
  (`vd53-54-hd.mp4`, `proxyHD`).
- **12-dic (Alejandro): 53-54 el zoom es progresivo**, no fijo ("va haciendo un zoom in smooth progresivo, solo hiciste un
  zoom y ya"). Medido en el Short con ORB sobre la pared: ×1,0 → ×1,3–1,4 en 5 s. Ahora `zoomProg: [1.15, 1.6]` en
  `Reaccion.tsx` (de s0 a s1 en todo el video, casi lineal y suave, anclado en los ojos; proxy 1800×3200 del 4K).
  Lección: cuando el Doc dice "atento al zoom", medir si la cámara se mueve en el Short (no solo el encuadre).
- 53 empieza en 2,9 s: "cuando ya tiene esta cara 😯 con las dos manos a su lado" (manos a los lados de la cabeza).
  Versiones con zoom fijo en `versiones-anteriores/11dic-53-54-zoom-fijo/`.

## Diciembre 67–80 (12-dic)

- Scripts: `scripts/marryto/material_dic67.py` (recortes, tabla del cerebro, imagen del 73-74) y `diciembre67.py` (config).
- 69-70, Doc "YO: 100%": tabla redibujada en alta con círculo rojo en "M = 100%"; título "Yo: 100%".
- 73-74, Doc "NO HAGAS LA MISMA IMAGEN, pero parecida": Canva sin créditos y Adobe sin generación → escena propia en
  vectores (`scripts/marryto/escena_seis_73.html`, captura con Playwright a 1000×1090 →
  `public/marryto/material/orig/dic-73-74-base.jpg`): chico con cartel 3×3 de 6 en un paseo de playa y 6 escondidos.
- Margen extra abajo (`RELLENO`) en 69-70, 77-78 y en la escena del 73-74 para que el título (que pisa 20 px la imagen)
  no tape la última fila / "si, claro.".
- Canciones: 73-74 y 75-76 Celular do vovô (7,03 s); 71-72, 77-78, 79-80 "soba que soba" (audio del 65-66, 6,73 s);
  67-68 (5,48 s) y 69-70 (5,17 s) audio propio del Short subido a −11 LUFS (`md<par>-nivel.mp3`).
- 14-dic, correcciones de Alejandro:
  - 67-68: nunca el audio del Short si hay canción → C418 "Minecraft" (la mandó él), desde el 63,27 s.
  - 75-76: la foto de las manzanas que mandó él (más calidad) en vez del recorte del Short (`PROPIAS`).
  - 78: empezaba con la pose de preparación → 12,4–20,8.
  - 79 y 80: sus dedos "1, 2, 3" a la par con el "uno, dos, tres" de la canción → `tomas` con `vel` (cámara rápida
    por tramos, `SINCRO` en diciembre67.py; `Reaccion.tsx` acepta `vel` en cada toma).
  - 73-74: la imagen debe ser parecida pero con JASON (GTA VI) en vez de Lucia → Alejandro la genera en Gemini con el prompt.
  - 65-66: Marryto dice al principio de cada toma cómo quiere la foto de las diferencias (65 morada: él jugando a la
    Play sentado en un sofá; 66 roja: él muy abrazado, sin beso, a una chica pelirroja). Capturas en `out/marryto/gemini/`;
    Alejandro la genera en Gemini. **Escuchar siempre el bruto entero: las indicaciones también vienen en su voz.**
- 14-dic (2.ª): imágenes de Gemini de Alejandro.
  - 73-74 Jason (`orig/dic-73-74-jason.jpg`): `scripts/marryto/seises_jason.py` deja **12** seises (título "Yo veo 13"):
    cartel 9 + señal + buzón + valla; borra con inpainting los de la casa, la torre y los coches y pone "VICE" en las matrículas.
  - 65 y 66, una imagen para cada uno (`IMAGEN_CLAVE` en diciembre51.py): `scripts/marryto/diferencias_dic65.py` deja
    **3** diferencias (título "4"): 65 camiseta, mando, cojín; 66 pendiente, bufanda, escudo. Fondo crema → gris de la banda.
- **14-dic, revisión de Alejandro (65–80 ✅ salvo 72; 63, 64 corregidos):**
  - **NADA de cámara rápida/lenta** ("ya te dije que queda muy mal y abusas mucho"): velocidad 1x y como mucho 8 s; se elige
    el mejor tramo de la reacción que quepa en la canción (63, 64 y 72 a 1x en 6,73 s). Las reglas de ≤ 1,6x de arriba
    quedan sustituidas por esto. (Excepción ya aprobada: 79-80, tramos para cuadrar los dedos con la canción.)
  - 63-64 "tapas el último objeto": el título tapaba la etiqueta "cámara instantánea" → columna de la derecha rehecha
    (`objetivo()` en material_dic51.py). Título en 3 líneas cortas ("Toca 2 veces y / encuentra el / último objetivo"):
    en 2 líneas largas se corta al subirlo a YT.
  - 72: empieza antes (mirando el móvil, antes de la sorpresa): 12,5–19,23.

## Diciembre 81–94 (15-dic)
- Shorts (Doc solo con enlaces): 81-82 IQ0F3rRvPbg "Toca 2 veces en el más listo" (árbol de futbolistas) · 83-84
  EyMAYXDRbLg gatitos "Toca 2 veces y cierra los ojos al 80%" · 85-86 4V0KKAuapfQ Lamine "Cuántos 6 hay?" · 87-88
  4vcTq1Ht0so el mismo cartel "Responde sin usar" del 77-78 · 89-90 0FAH60goB4A TE AMO con palmeras (ojos al 80%) ·
  91-92 rZJ1THPLevU "¿Puedes encontrar el ERROR?" · 93-94 qO7cuGQTfTk "¿Cuántos triángulos hay?" (sin título encima:
  va dentro de la imagen).
- Imágenes: `scripts/marryto/material_dic81.py` (recortes de la miniatura; 93-94 redibujada en HD con Pillow, los
  triángulos de "cuero" =1, =5, =?). Config: `scripts/marryto/diciembre81.py`.
- Brutos sin voz (whisper): no hay instrucciones habladas en este lote.
- Música (whisper + espectro de los Shorts del .rar): "uno, dos, tres… soba que soba" en 81-82 y 85-86 (versión larga
  `md65-66.mp3`, 6,73 s) y 93-94 (su propio audio, 5,77 s, empieza 0,66 s más tarde); "y entiende, entiende corazón" en
  83-84, 87-88, 89-90, 91-92 (`md89-90-nivel.mp3`, 6,32 s, bajada 2,1 dB a −11 LUFS). Todo a 1x, sin cámara rápida/lenta.
- 15-dic (correcciones): 83–86 con **fondo blanco** (`FONDO_PAR`); 93 duraba poco (5,77 s con el audio de su Short) →
  versión larga de la canción (6,73 s) y toma 0,8–7,53 s (`CANCION_CLAVE` en `diciembre81.py`).
- 16-dic: 72 empieza cuando se acerca el teléfono a la cara (16,8 s del bruto; los ojos saltan en 18,0 s) → 16,8–23,53 a 1x.
  63-64 "que dure 8 segundos máximo… no la respetaste": quiere ~8 s de reacción seguida a 1x (antes metíamos 8,5–9,7 s
  acelerados en 6,73 s). La canción "uno, dos, tres… soba que soba" solo la tenemos en 6,77 s (audio del Short 65-66) y
  no se repite ni se empalma → pedida la canción completa a Alejandro.
- 16-dic (2.ª): Alejandro mandó "Soba que soba" (feat. Dicky Ranking) completa → `audio/canciones/soba-que-soba.mp3`
  (el Short la usa desde el 0,0 s, coincidencia 0,91). 64: 13,6–21,6 s a 1x, 8,0 s (acaba en el hueco tras el 2.º "echa
  un balón"). 63: 2,25–9,65 s a 1x, 7,4 s (hueco tras el 1.er "balón"): antes de 2,2 s se ve su cara normal con los ojos
  cerrados y en 9,8 s ya relaja, así que no caben 8 s limpios.
- 16-dic (3.ª), "el 63 sigue sin durar 8 segundos": **cuando pide 8 s, son 8 s justos**. 63: 1,65–9,65 s a 1x, desde
  el toque a la pantalla (1,2–1,8 s, ya es reacción) → 8,0 s con la canción completa.

## Diciembre 95–104 (17/18-dic)
- Shorts (Doc solo con enlaces): 95-96 CpF3k0LYzdM "¿Cuál es el TUYO?" (meses) · 97-98 qNsGh_0QU1g días de la semana
  "Toca dos veces y encuentra el ERROR 🙄" · 99-100 3Lbh-41IpOY cara al revés "Toca 2 veces y gira el móvil 🔄" ·
  101-102 0CCzhg_kyy8 árbol (Trump, chico, MrBeast, Nicki) "Toca 2 veces en el más listo" · 103-104 DN8Ix6dHhGk chica con
  helado "Cuántos 8 veis?". Miniaturas `oardefault` vacías (120×90) en 95-96 y 97-98 → `oar2.jpg` (1080×1920).
- Imágenes: `scripts/marryto/material_dic95.py` (recortes; 95-96 con 70 px de blanco abajo para que el título no tape
  "Diciembre"). Config: `scripts/marryto/diciembre95.py`. Brutos sin voz.
- Títulos partidos para la zona segura (bajo y 778 solo hasta x 882): "Toca dos veces / y encuentra / el ERROR 🙄",
  "Toca 2 veces y / gira el móvil 🔄".
- Música: 99-100 y 101-102 "Soba que soba" completa, **8,0 s**; 95-96, 97-98 (instrumentales que no tenemos) y 103-104
  ("entiende corazón", la versión más larga es la de su Short) con su propio audio a −11 LUFS: 6,05 / 6,1 / 6,5 s.
  Con canción más corta que la reacción, se queda el final de la reacción (`desde = hasta − dur`).
- Los PNG de emojis de iPhone (`public/marryto/emoji/`, ignorado por git) se habían perdido: se reponen con
  `npm install --no-save emoji-datasource-apple@15.1.2` y copiando `img/apple/64/*.png`.
- 18-dic: **regla nueva de fondos** (punto 12 de la lista de control): 95, 97, 99, 101, 103 blanco; 96, 98, 100, 102, 104 negro.

### Correcciones 19-dic (95–104)

- 97, 102 y 103 acababan cuando él ya iba a apagar la cámara: ahora terminan en la mueca sostenida
  (97 hasta 7,9 s del bruto; 102 hasta 18,4 s; 103 hasta 8,1 s).
- 102 dura 7,35 s: antes de 11,05 s la cara está neutra y después va a apagar, así que no caben 8 s
  limpios. Corta en el hueco de "Soba que soba" (~7,4 s).
- 99-100 usan la foto HD que mandó Alejandro (`material/orig/dic-99-100-hd.jpg`), ancho 800.
- Alejandro aprobó 95-96 (6,05 s), 97-98 (6,1 s) y 103-104 (6,5 s) así, sin buscar las canciones completas.

## Diciembre 105–120 (21-dic)
- Shorts (.rar de Alejandro → `shorts/dic/ej<par>.mp4`): 105-106 RIvrcT76GzA "Lee esto" (es nuestra tarjeta del 51-52) ·
  107-108 Yo_k8mfuE40 "Encuentra las 4 diferencias" (él y una pelirroja dibujados) · 109-110 EZXTUD-7UA4 perros "Toca 2
  veces y cierra los ojos al 80%" · 111-112 MuvFfZSNmlw "Ingrese el código" (chico con los números 1–9 encima; **Doc: el
  código 2247**) · 113-114 3v2bb9xuEg8 "Solo los hombres entenderán 😭" (gestos y luego aviones Invierno/Verano) ·
  115-116 JRp1iXp-DEk "encontrar el 4º objeto" · 117-118 5My41Lf87Yk pavo "gira el móvil" · 119-120 f2sV0CNt3H4
  tomates (**Doc: "No pongas la misma imagen, haz una de cero"**).
- Brutos: camiseta roja del Manchester United y chaqueta blanca/azul del Inter. Solo el 107-108 trae voz: 107 (Inter)
  "abrazado a una chica rubia"; 108 (roja) "con una chica morena, otra posición, tomando algo" → prompts de Gemini y
  capturas en `out/marryto/gemini/` (107-chaqueta-inter.jpg, 108-camiseta-roja.jpg, prompts-107-108.txt).
- Imágenes: `scripts/marryto/material_dic105.py` (Lee esto en azul/naranja, perros y pavo recortados, teclado, aviones) y
  `scripts/marryto/tomates_119.mjs` (12 tomates sobre mantel azul, 2 con otro escondido detrás).
- Config: `scripts/marryto/diciembre105.py`. Canciones: Soba que soba 8,0 s (105-106, 117-118, 119-120); "entiende
  corazón" del Short 107-108, la más larga (6,8 s) para 107-108 y 115-116; audio propio a −11 LUFS en 109-110 (6,17 s),
  111-112 (7,26 s) y 113-114 ("You Spin Me Round", 7,05 s).
- 111-112: Marryto sale más abajo que el chico del Short → el teclado va **encima de su cabeza** (entre el título y su
  frente) y él señala hacia arriba. 113-114: 3,6 s de sus gestos con el título y luego los aviones (sin la marca de agua,
  letreros rehechos en Cocogoose, a 834 px dentro de la zona segura). En estos 4 no hay banda (formato del Short).
- 117-118: el título del Short tapa el borde de abajo del cuadro del pavo → recortado justo encima (se pierde un poco
  del mantel). 115-116: el título tapa los pies de la chica y la etiqueta "gafas" → pedida la imagen entera a Alejandro.

### Correcciones 22-dic (105–120)
- **111-112**: música que mandó Alejandro, "Dreamcore" (sped up) desde el 55,85 s (`md111-112-dreamcore.mp3`, −11 LUFS).
  112 empezaba antes de tiempo → ahora empieza cuando ya sube la mano (10,35–17,05, 6,7 s; `DUR_CLAVE`).
- **113-114**: el corte a los aviones cae cuando la palma tapa toda la cámara (113 en 5,25 s, 114 en 13,45 s del bruto),
  como el Short. Aviones **a todo el ancho, en la misma posición que el Short** (y 368–1551), sin la marca de agua y con
  "Invierno"/"Verano" donde estaban.
- **119-120**: fresas en vez de tomates (`scripts/marryto/fresas_119.mjs`, 12 a la vista + 2 escondidas), título
  "Cuántas fresas hay?". 119 acaba en 7,95 s (en 8,05 se acerca a la cámara) → 7,65 s.
- **107-108**: imágenes de Gemini de Alejandro (`orig/dic-107-gemini.jpg`, `dic-108-gemini.jpg`); la B la hace
  `scripts/marryto/diferencias_dic107.py` con 3 cambios (título "4"): 107 banco rojo, sin Nike, sin la estrella del Inter;
  108 toldo azul, sin la cruz del collar, flores amarillas. A|B lado a lado con marco azul, como el Short, sobre el color
  de su banda. Una imagen por video (`IMAGEN_CLAVE`), ancho 920.
- 107 acaba en 18,0 s del bruto (en 18,1 relaja la cara). 115 (corrección de Alejandro): en 10,1 va a apagar la
  cámara → 3,3–9,95 (6,65 s).
- **115-116**: imagen entera que mandó Alejandro (`dic-115-116.jpg`, 1074×928), ancho 780, título debajo de la imagen
  (`SOLAPE_PAR` −30) para no tapar "gafas".
- Versiones anteriores de 111–114, 119, 120 en `out/marryto/enviar/diciembre/versiones-anteriores/*-v21dic.mp4`.

## Diciembre 121–129 (22-dic)
- Drive: carpetas "Video 120-121" (Short ZBBv74itOUQ "Cuántos 19 hay?", 2 tomas: roja 0–9,9 e Inter 10–21,8),
  122-123 OxePOZHzjPY "Cuántos 7 hay?", 124-125 kBO0aFIzMPU "Yo veo 10 perros Y tu?" (Doc: "Haz una imagen nueva"),
  126-127 q7dsuI3VkJs "Toca 2 veces y cierra los ojos un 80%" (calle desde arriba), 128-129 if317pXi_og "…al 80%"
  (ojo de pez). Cada bruto trae 2 tomas (10 tomas para 9 números). Proxies: `vdc121.mp4` (sin enlazar a vd120/vd121
  para no pisar el 120) y `vd122-123` … `vd128-129`.
- Los brutos están en silencio (−50 LUFS): no hay instrucciones habladas y la canción hay que sacarla de los Shorts
  (pedido el .rar a Alejandro).
- Imágenes recortadas de la miniatura (`scripts/marryto/material_dic121.py`): dic-121, dic-122-123, dic-126-127,
  dic-128-129. 124-125: prompt de Gemini en `out/marryto/gemini/prompts-124-125.txt` (9 perros, título "10").
- 22-dic (Alejandro mandó el .rar `21qoaksd` y la imagen de perros): Shorts en `shorts/dic/ej121.mp4`, `ej122-123` …
  `ej128-129`. Canciones: "Soba que soba" desde el 0 en 121, 122-123, 126-127, 128-129; "Dame hombro" (Kevin Wai)
  desde el 10,09 s en 124-125. Config `scripts/marryto/diciembre121.py` (d121, d121b extra Inter, d122…d129).
  Duraciones: 8 s salvo 122 (7,45: empieza ya mirando arriba y acaba en la sonrisa), 124 (6,75), 126 (7,55), 128 (7,2)
  y 129 (7,75): 128-129 empezaban con la cara normal. 124-125 con `md124-125-nivel.mp3` (Kevin Wai venía a −7,8 LUFS).
  124-125: imagen de Gemini de Alejandro con 9 perros (2 en la ventana, bichón, beagle en la cesta, yorkie en la silla,
  salchicha bajo la mesa, pug en la caja, corgi junto a la nevera, golden en la alfombra), título "Yo veo 10 perros".

### Correcciones 23-dic (Fernando + Alejandro)
- **Regla nueva de fondos (Fernando):** la banda de arriba tiene que contrastar con la imagen. Si la imagen es blanca y
  la banda iba blanca, se pone un color **pálido** (amarillo clarito o rosa-rojo clarito): 105 rosa #FFD9D6 (tarjeta
  crema), 115 amarillo #FFF2B3. **La banda "negra" vuelve a ser gris #262526** ("el negro oscuro no, como antes, más
  grisáceo"); aplicado a todos los de banda oscura desde 106 (`NEGRO` en diciembre105.py y diciembre121.py; dic-108.jpg
  rehecho con borde gris).
- 109-110: tenían que verse **los 2 toques** (antes empezaban a la mitad): 109 2,65–8,82 (mano en 2,7), 110 12,6–18,77
  (mano en 13,3); la música del Short dura 6,17 s.
- 111-112: números "como en el ejemplo, más separados y más abajo": rejilla 215/540/855 × 1170/1410/1650 sobre el torso
  (Short 218/536/836 × 1076/1380/1690). La fila 7-8-9 queda bajo la zona segura, como en el Short.
- 113-114: aviones más pequeños por la zona segura de YouTube: encuadre del Short escalado a 834 px en x 48–882,
  y 379–1293.
- 115-116: "encontrar el **5º** objeto" (hay 5 en la imagen; aquí no se aplica el "uno más").
- 122 (Alejandro): sin el arranque ni el final cuando la para → 1,0–7,3 (6,3 s). 119: aún se veía acercarse → 0,3–7,2.
- 24-dic: 129 se veía ir a apagar la cámara (se inclina desde 17,3) → 10,25–17,25 (7,0 s).
- Versiones anteriores en `out/marryto/enviar/diciembre/versiones-anteriores/*-v22dic.mp4`.

## Enero 1–12 (26-dic) — reciclar brutos de diciembre, en ESPEJO
- Audios de Fernando (25-dic): para grabar menos, en enero no manda brutos: **reutilizar las tomas de diciembre**,
  **invertidas en espejo** (izquierda ↔ derecha) para que no salte el copyright, con **otro color de banda** que el que
  tuvo (si fue negro → gris, azul pálido…) e **imagen nueva** (la del Short de la instrucción, rehecha). Cada video con
  una **camiseta distinta a la del anterior** ("una amarilla, otra roja, otra morada… con todos los colores que haya").
- Drive "01 ENERO" (`1w1wzf7F8ZfvBa9x_i66DL-97CWcF3Agg`): carpetas "Video 1"–"Video 12", solo un Doc con el enlace del
  Short y la instrucción (rehacer la imagen; 6: que la moto ponga "Marryto"; 11: moto de otros colores; 12: más calidad).
- Plan de tomas (tipo de reacción que encaja + color alterno), propuesto a Alejandro:
  1 campana 4º objeto → d64 morada · 2 sorbete → d79 amarilla · 3 el más tonto → d81 negra · 4 claqueta → d63 granate ·
  5 azul/manzana "dije Rosa" → d91 azul · 6 moto Marryto → d32 amarilla · 7 abuelos 4º objeto → d116 Inter blanca ·
  8 patitos → d85 negra · 9 cuántos 19 → d121 roja · 10 cuántos 7 → d123 Inter · 11 moto pizza → d33 Milan · 12 80 % → d48 amarilla.
- Prompts de Gemini en `out/marryto/gemini/enero/prompts-enero.txt` (1, 2, 3, 4, 6, 7, 8, 9, 10, 11); el 5 (texto) y el 12
  (ilusión del campo de té, mejorar calidad) los hago yo. Falta el .rar con los 12 Shorts para la música.
- **Hecho 26-dic:** `scripts/marryto/enero.py` (claves e1–e12), `material_enero.py` (5 = cuadro de texto en HD con
  Inter; 12 = campo de té con la mediana de 41 cuadros, ×2 y enfoque), `render_ene.sh` → `out/marryto/enviar/enero/N-enero.mp4`.
  Proxies en espejo `proxies/ve<n>.mp4` (hflip de la toma; el bruto viene invertido por la cámara frontal, así que en
  espejo las letras de las camisetas se leen al derecho). Imágenes Gemini de Alejandro en `material/ene-<n>.jpg`
  (originales en `material/orig/ene-<n>-gemini.jpg`). 1, 4 y 7 a 780 px para que la columna de objetos quede en la zona
  segura. Música: la del Short en 1, 3, 4, 5 (nivelada); Soba que soba en 8–10; 2 super-funk, 6 grandpas, 7 dreamcore,
  11 Kevin Wai, 12 agua (los Shorts de 2, 6, 7, 11, 12 duran 3–4,9 s). 11 acaba en 19,6 (después gira la cabeza).
  Bandas pálidas: 1 azul, 2 rosa, 3 amarilla, 4 menta, 5 lila, 6 melocotón, 7 rosa, 8 azul, 9 menta, 10 amarilla, 11 azul, 12 rosa.

### Correcciones 27-dic (enero 1–12) — Fernando
- ✅ 3, 5, 6, 8, 11, 12. **Regla nueva (audio):** las imágenes tienen que verse **de cerca y grandes**, como en los
  ejemplos: pocos elementos, personajes grandes, objetos y letras grandes ("la gente no tiene un móvil tan grande; un
  niño ni lo va a ver y se va del vídeo"). En "busca y encuentra" nada de escenas gigantes con todo diminuto.
- 1, 2, 4, 7, 10: imagen muy lejana → nuevas en Gemini con plano cercano (`out/marryto/gemini/enero/prompts-enero-v2.txt`).
- 10 (28-dic, Alejandro): también "Yo veo X" → hay 16 sietes → "Cuántos 7 hay?\nYo veo 17". **Regla: todos los "Cuántos X hay?" llevan "Yo veo N+1".**
- 9: objetos más grandes + título con "Yo veo X" (uno más de los que hay): imagen nueva con 14 → "Cuántos 19 hay?\nYo veo 15".
- 27-dic: llegaron las nuevas de 2, 7, 9, 10 (rar "asodio"); 1 y 4 llegaron cortadas y Alejandro las reenvió sueltas: a 820 px, título 10 px más abajo para no pisar la última etiqueta.
  Más grandes en el video: 2 y 9 a 940 px, 7 a 900 (su columna acaba en x 882), 10 a 860 (el balón dentro de la zona segura).

### Correcciones 28-dic (enero 2, 4, 7 y 10)
- **Regla "Toca 2 veces y encuentra el 4º objeto": UNO de los objetos de la lista NO puede estar en la escena** (ese es el
  truco) y los objetos no pueden estar todos juntos. Las imágenes de Gemini traían los 4 → editadas con
  `scripts/marryto/quitar_objeto_enero.py`: 2 sin huevo, 7 sin pastilla, 4 sin cámara y con los auriculares movidos de
  la pared al respaldo morado de la silla (antes globo, cámara, auriculares y claqueta estaban en el mismo rincón).
  En los prompts futuros pedirlo explícito: "dibuja solo 3 de los 4 objetos, repartidos y camuflados".
- 10: no le llegó → reenviado (ya tenía "Yo veo 17").

### Enero 13–16 (29-dic) — plan
- Fernando aprobó 2, 4, 7 y 10. Nuevos en el Drive: Video 13–16 (Docs con el enlace).
  - 13 wC-dlurv50c "Cuántos 7 hay?"
  - 14 C3OXYrQvu0I "Toca 2 veces y encuentra el 4 objeto" (pizza, taza, vela, manzana)
  - 15 Z-Uvin2BXrE "Cuántos 10 hay?"
  - 16 K9NHeis4W6c "Encuentra las 4 diferencias": él solo, selfie en el espejo con un gesto parecido y con la
    camiseta que lleva en la toma.
- Regla: tomas **no usadas en enero**, en espejo, y camisetas alternas.
  - 13: d86, azul adidas
  - 14: d80, roja Man Utd
  - 15: d119, chaqueta blanca y azul
  - 16: d30, Milan rojinegra; referencia `out/marryto/gemini/enero/referencia-16-marryto-milan.jpg`, del segundo 19.0
    de vd30 en espejo
- Prompts en `out/marryto/gemini/enero/prompts-enero-13-16.txt`. El 14 se pide sin manzana; las 4 diferencias del 16
  las hago yo.
- Hecho 29-dic (rar "caos" con las 4 imágenes):
  - 13 "Cuántos 7 hay?\nYo veo 14": hay 13 (cartel 9, camiseta, cuadro, bolsa, caja).
  - 15 "Cuántos 10 hay?\nYo veo 13": hay 12 (cartel 9, tienda, bolsa, trofeo).
  - 14: imagen sin manzana; a 820 px y título 10 px más abajo.
  - 16: `diferencias_ene16.py` con 3 cambios (sin póster, sin la estrella del escudo, sin el anillo). Va recortado
    para que él salga más grande y a lo ancho de la zona segura (986).
  - Bordes revisados.
  - Música con los Shorts (rar "akd", 30-dic; en `shorts/ene/ej13..16.mp4`):
    - 13 y 15: "Soba que soba" desde 0 (buscar_cancion 0,95), la que ya tenían.
    - 14: el Short dura 3,8 s y su música no está en la biblioteca, así que dreamcore.
    - 16: su propia canción ("entiende, entiende…", 5,2 s, `me16-nivel.mp3` a −11,4) → el video pasa a 5,2 s
      (17.0–22.2 de la toma).

### Enero 16 ilustrado (30-dic)
- Pidió que la imagen fuera más ilustrada y colorida, como la del Short. Nuevo prompt en
  `out/marryto/gemini/enero/prompt-16-ilustrado.txt`; la v1 fotorrealista quedó en `orig/ene-16-gemini-v1-foto.jpg`.
- `diferencias_ene16.py` rehecho con 3 cambios: funda verde → rosa, sin la estrella del escudo, anillo plateado →
  dorado.
- Marco como el Short: azul claro redondeado con estrellitas blancas y cada imagen con borde azul oscuro.
