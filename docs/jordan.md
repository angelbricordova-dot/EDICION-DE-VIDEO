# Jordan (Jeremiah) / Jay, canal IamKingJay: edición de vídeos de YouTube

El cliente se llama **Jay** y su canal **IamKingJay** (@iamkingjayy); en el chat de The Fezz aparece como Jordan.

Cliente de vídeos largos de YouTube (deporte/vlog; referencias: youtu.be/930sDFlynwU, 5885Xu1GSOk,
AVbd76zq9og, U1JG_rR9NsY). Estilo: cortes, zooms, subtítulos y sfx buscando retención.

## Condiciones (chat del 19-nov-2026)
- Mínimo 4 vídeos largos al mes (1 por semana); a veces uno será un directo de Twitch con edición rápida.
- 100 USD/mes para empezar; él se compromete a subir el pago según crezca el canal.
- Canal: IamKingJay (@iamkingjayy), 27,6 K suscriptores y 420 vídeos (19-nov). Pago 100 % por adelantado; precio revisado cada mes con hitos (35K/50K/75K/100K subs, +25 % visualizaciones, vídeo > 100K, patrocinio).
- Pagos por Wise, PayPal o Binance. Alejandro pidió acuerdo por escrito; Jordan lo revisa con su manager.
- Acuerdo: `scripts/jordan/acuerdo.html` → `node scripts/jordan/pdf.mjs` → `out/jordan/enviar/Acuerdo-edicion-video.pdf`.
  Propuestas mías a confirmar: 50 % al inicio / 50 % tras el 2.º vídeo, revisión de precio periódica,
  rondas de correcciones, plazos y preaviso (quedan en blanco para rellenar).

## Vídeo 1 (nov-2026): vlog con Landis + 1v1 con Ongu (primer mes pagado: 100 USD)

Entrega: **1080p 60 fps** (horizontal), **12–15 min**, en **español** (Jay habla español). Del 1v1 (`IMG_0103`, 27 min) solo los mejores momentos. Título: lo decide Jay. Material: SwissTransfer `01a21f38-a2ab-7ff7-a727-35123f95307c` (caduca
~5-dic): `vlog landis.zip` de 22,4 GB = 60 clips de iPhone 4K (HEVC, 60 fps casi todos) de la carpeta
"vlog with landis + 1v1 with ongu", 3 efectos (`SFX_ding/boom/whoosh.wav`) y un `IMG_0103.MOV` suelto de 10,9 GB.

## Cómo se trabaja sin bajar los 22 GB
- `scripts/jordan/proxies.py`: lee cada clip directamente del zip por HTTP (protocolo `subfile` de ffmpeg, el zip
  no está comprimido) y hace copias ligeras 960×540 60 fps en `public/jordan/proxies/`. Guarda en
  `public/jordan/indice.json` dónde empieza cada clip dentro del zip.
- `scripts/jordan/url_transfer.mjs`: saca el enlace firmado de descarga (dura 1 h); el script lo renueva solo.
- Para el render final se sacan en 1080p solo los trozos usados (mismo `subfile` + `-ss`).
- Los iPhone traen 2 pistas de audio (AAC estéreo + otra de 4 canales que ffmpeg no lee): usar `-map 0:a:0`.

## Referencia (Drive `1hOrHWtiXj6IIeJ2UWPJ6nIgRtC52Tc5z`, 25 min, 854×480)
- Vlog diario estilo "day in my life": selfie hablando a cámara + planos de lo que ve (B-roll), ~280 cortes
  (un plano cada ~5 s), ritmo suelto y natural.
- **Subtítulos pequeños en minúsculas**, blancos, centrados abajo (~92 % de alto), sin cajas ni animaciones.
- Hora en texto fino blanco a media pantalla ("11:02am") al cambiar de lugar; a veces fecha estilo cámara
  (amarilla, "Saturday, July 25, 2026") abajo a la derecha.
- Sin grafismos pesados; cierre con texto pequeño de agradecimiento.

### Historia del día (transcripción de los 61 clips, `public/jordan/transcripcion/`)
1. Entreno a las 5:30 de la mañana, pabellón vacío ("no tenemos competencia"): IMG_0938–0939, IMG_1070–1076
   (sparring con Ongu, "este domingo en Barcelona").
2. **1v1 con Ongu**: IMG_0103 (27 min, plano fijo lateral y lejano, 4K → se puede ampliar ×2 en 1080p sin perder calidad).
3. Trabajo de repartidor ("para ser viernes tenemos poco trabajo… estoy cansado del entreno"; "mucha gente me llama
   loco por mi rutina… hago este trabajo por el baloncesto"): IMG_1078–1079, fin de turno IMG_1086.
4. Con Landis en bus a La Roca Village: IMG_1088–1092.
5. Compras: Dr. Martens (90 €), Adidas "mi tienda favorita", Superstar, prueba tallas, paga 79 €, piedra-papel-tijera
   con Landis ("Dios está conmigo, yo gané"): IMG_1093–1125.
6. Vuelta a casa en bus: IMG_1126–1129. 7. Cena dominicana (salami, queso frito, huevo, plátano; "soy de Villa Mella"):
   IMG_1130–1136.

### Montaje (28-nov)
- `scripts/jordan/montaje.py`: EDL desde la transcripción (presupuesto de segundos por clip, silencios > 0,45 s fuera),
  1v1 = 12 tiros al aro detectados por el movimiento de la red (zoom ×1,6 al aro, 6 s antes y 2,5 después),
  subtítulos ASS en minúsculas (Inter Medium 38, abajo) y rótulos de lugar (Inter Light 58, centro), música
  ElevenLabs lo-fi 3 min (`public/jordan/musica/vlog1.mp3`, permiso de Alejandro) a −20 dB bajo la voz, −14 LUFS.
- Borrador 13:39 (`out/jordan/borrador.mp4`, copia de 27 MB para el móvil). Final: `montaje.py final` lee los 4K del
  transfer (subfile) → 1080p 60 fps. Falta disco (~1 GB) para el final.

### Correcciones de Alejandro (28-nov) → montaje v2
- Subtítulos **sin borde**: blancos sobre una caja oscura semitransparente (ASS BorderStyle 3), subidos al tercio
  inferior (no pegados abajo). Textos clave arriba cuando él los dice (precios, tiendas, "yo gané", la cena).
- Lo más **smooth** posible: empuje de cámara continuo en todos los planos (zoom 1,00↔1,05 con curva suave; escala
  2× por fotograma + recorte fijo, sin tirones), fundido cruzado de 0,3 s entre escenas (vídeo y audio, hecho dentro
  del segmento que entra para no recodificar todo) y micro-fundidos de audio en cada corte.
- **Música variada**: cada escena usa otra parte de la canción (intro suave, groove A, hype, groove B, outro) con
  fundidos; siempre por debajo del vídeo: −27 dB bajo la voz, −20 en pausas, −14 sin voz, −12 en la preview.
- Tras el gancho ("mucha gente me llama loco…"), **preview** de 12 planos al pulso (2 pulsos de 0,743 s) con "un día
  conmigo".
- **1v1 más dinámico**: cada tiro 3,5 s antes y 1,2 después, zoom que avanza 1,55→1,85 al aro, y los dos mejores
  (739,55 y 837,05) se repiten a cámara lenta con golpe.
- Clips grabados de lado (IMG_1095, IMG_1125, IMG_1136): `transpose=2`.
- Disco: el final escribe cada plano ya con subtítulos (`.ts` a ~5 Mbps), une el audio para la mezcla y luego une el
  vídeo sin recodificar con la mezcla (pico ≈ 2× el tamaño final).
- **Final entregado (28-nov):** `out/jordan/vlog1-final.mp4` (1920×1080, 60 fps, 12:06, −14,8 LUFS, 55 min de render
  desde los 4K del transfer). Copia móvil `out/jordan/enviar/jay-vlog1-final-movil.mp4` (480p, 28 MB) y copia de
  calidad completa < 500 MB para enviar (`jay-vlog1-final-1080p60.mp4`, 2 pasadas a 5,15 Mbps): el envío de archivos
  no acepta más de 500 MiB.

### Correcciones de Alejandro (29-nov) → montaje v3
- **Empieza con él a las 5:28 en el pabellón** (como la primera versión): su frase hasta "…de la mañana", luego la
  preview al pulso y el resto del día.
- **Subtítulos como la referencia**: pequeños (Inter Medium 38), blancos, sin caja ni borde, abajo. **Lo que whisper
  no entiende bien no se subtitula** (`scripts/jordan/transcribir_prob.py`: confianza por palabra; frase con media
  < 0,6 o alguna palabra < 0,2 → sin subtítulo).
- **Títulos de cada parte como la referencia ("6.12am")**: la hora real de grabación (metadatos de los MOV, hora de
  España) en texto fino blanco a media pantalla, entra desenfocado → nítido: 5.28am entreno, 5.58am 1v1, 7.03am después,
  10.06am curro, 5.47pm fin del turno, 6.40pm bus, 7.43pm La Roca, 8.21pm Adidas, 8.41pm piedra-papel-tijera,
  8.53pm vuelta, 10.35pm cena.
- **Final como la referencia**: pantalla negra con texto pequeño "suscríbete para más" → "me ayuda mucho a seguir
  subiendo contenido para ustedes :)".
- **Música**: 10 canciones de ElevenLabs (`scripts/jordan/musica.py`, ~750 créditos/min, 12.400 créditos en total;
  permiso de Alejandro): mañana, preview, 1v1 (trap), curro, bus, compras, outlet, adidas, piedra, noche. Ninguna se
  repite: cada canción sigue donde se quedó y al acabarse entra otra. Nivel relativo a su voz: −20 dB cuando habla.
- **1v1 centrado en los jugadores** (centro del movimiento al principio y al final de cada jugada, paneo suave).
- Zoom muy sutil de vez en cuando mientras habla; planos de recurso con el tramo más nítido (±1,5 s).
- **Voz nivelada clip a clip** (los MOV se grabaron entre −35 y −16 dB): todos al nivel medio antes de mezclar; sin
  esto la música quedaba por encima de su voz en los clips bajos (la apertura de las 5:28). Normalización final con
  ganancia fija + limitador (loudnorm cambiaba a modo dinámico y subía la música). Medido: música sola 10 dB bajo su
  voz, preview 6,5 dB, −15,1 LUFS, pico −0,8 dB. `montaje.py audio` rehace solo el sonido sobre el vídeo final (4 min).
- Entregado v3 (29-nov): 13:15, móvil 28 MB + 1080p60 en 3 partes (el envío no acepta archivos de más de ~450 MB).

### Notas de Jay (Jeremiah) sobre la v3 → v4 (30-nov)
- 1v1: 3 fallos guapos (166,65 · 296,95 · 837,05) + 6 canastas: Ongu (gris con trenzas) 138,3 y 384,05; Jay
  (sudadera negra Dellacroce) 268,65 y las 3 secuencias que le gustaron (1091,55 · 1297,65 · 1568,0). Sin
  repeticiones ni golpe. Canastas comprobadas siguiendo el balón (entra desde arriba y cae por el centro de la red).
- Fuera IMG_1073 (sentado en el pabellón) tras el entreno; pantalla negra antes del curro (cambio de lugar).
- Bus: canción graciosa (pista "piedra") + zoom de golpe a su cara + "vine boom" sintetizado (sin créditos) cuando pone
  la cara de "¿cómo vas a decir eso?" (IMG_1090 8,45 s). Llegada con contexto: "llegamos en 20 minutos" (IMG_1088
  139–150 s) + plano de entrada al outlet (IMG_1093).
- Piedra-papel-tijera entero hasta que se ve quién gana (IMG_1095 19,6–39,8 s).
- Fuera el trozo de IMG_1104 3–9 s; IMG_1116 entero hasta que termina de explicar las zapas.
- Subtítulos un poco más grandes (Inter Medium 44). Transcripción nueva con vocabulario (`transcripcion_p2`) y
  correcciones (`CORRECCIONES` en montaje.py: Uber, "no quiero ni saber", Carhartt, North Face, bota…).
- Entregado v4 (30-nov): 13:09, −15,5 LUFS, pico −1,7 dB; móvil 28 MB + 1080p60 en 3 partes.
