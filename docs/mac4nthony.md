# Mac4nthony (cliente nuevo, 30-nov): video de prueba "el peor amigo"

Copia al 100 % del Short de referencia (`public/mac4nthony/material/referencia.mp4`, 360×640, 53,4 s) con su
grabación (`/mnt/user-data/uploads/…/IMG_8830.MOV`, 1080×1920, 30 fps, 201 s, tomas seguidas).
Música: "Dancin (Krono Remix)" – Aaron Smith ft. Luvli (`material/dancin.mp3`), la misma de la referencia.

## La referencia
- Un solo actor hace de los dos amigos (sudadera azul claro = él, sudadera azul petróleo = el amigo) y del profesor
  (camisa). Fondos cambiados (croma): cuarto (0–23 s), cartel negro "1 semana después…" (24 s), pasillo con
  taquillas (25–32 s), cartel negro "Día de resultados" (33–34 s), aula con pupitres (35–39 s), aula hacia la
  pizarra con el profesor (40–42 s), examen "0/10" en rojo (44 s), aula (45–52 s) y zoom de golpe a su cara al final.
- Textos arriba entre comillas, blancos con borde negro ("Yo jugando con mi amigo", "Amigo:" en caja negra encima
  del diálogo del amigo, "Profesor:" igual).

## Su grabación
- Sin croma: pared lisa amarillo claro, techo visible, cámara a la altura del pecho mirando un poco hacia arriba.
  Personajes: él (camiseta negra), el amigo (sudadera azul "STW" con gafas), el profesor (americana negra, carpeta
  naranja y folios). Hay que recortarlo del fondo con segmentación por IA.

## Fondos: los genera Alejandro con Gemini (mismo tipo de sitio, distinto del de la referencia)
1. cuarto · 2. pasillo con taquillas · 3. aula (zona de alumnos) · 4. aula hacia la pizarra (profesor) ·
5. examen con "0/10". Prompts en el chat del 30-nov. Carteles negros los hago yo.

## Montaje (1-dic) — `scripts/mac4nthony/montaje.py`
- Su grabación no tiene sonido (lo actúa en silencio, los diálogos van en texto): 19 tomas pegadas (cortes medidos
  con el detector de escena). Cada frase de la referencia se emparejó con su toma por vestuario y gesto (jugar con
  los puños, mano en la barbilla = "Mmm", la funda del portátil = mochila, el folio = el examen).
- Recorte con Robust Video Matting (`public/mac4nthony/modelos/rvm_mobilenetv3_fp32.onnx`, colores de primer plano de
  RVM para que no quede borde amarillo de su pared) sobre los fondos de Gemini (ligero desenfoque 1,2 px).
- Tiempos, textos (con su ortografía: "Si bro", "¿que has sacado?") y cortes iguales a la referencia; carteles negros,
  examen con zoom al 0/10 y zoom de golpe a su cara al final. Montserrat SemiBold 92 blanca con borde negro; el
  primero en caja blanca; "Amigo:" y "Profesor:" en caja negra encima.
- Música: "Dancin (Krono Remix)" desde 76,30 s, seguida, −14 LUFS. 53,4 s.

## Corrección de timings (1-dic) — "el texto sale cuando él ya está hablando"
- `scripts/mac4nthony/boca.py`: apertura de la boca cuadro a cuadro con MediaPipe (su grabación no tiene sonido).
  Cada toma arranca justo antes de que empiece a mover la boca: el texto aparece cuando él empieza a hablar, como en
  la referencia, y nunca se ve cuando se acomoda o va a la cámara (tamaño de la cara = se acerca).
- Comprobado: en las 22 frases la boca está cerrada justo antes del texto y se abre en el primer medio segundo.
- Tomas del amigo: 11 = jugar · 12 = "¿Qué pasa?" (se gira a 2:03) · 13 = "¿Y qué?" · 14 = "Yo no voy a estudiar",
  "Si bro", "¡Esa es!" · 15 = "Yo tampoco" · 16 = "Si" · 17 = "Umm… si, yo igual" · 18 = "he sacado un 10".
- Frases largas en una línea, más pequeñas para que quepan (como la referencia).

## v2 (1-dic, 2ª corrección de Alejandro)
- **Cada plano dura lo que dura su actuación** de la frase (el texto no cambia antes de que termine): 65,3 s en vez
  de 53,4; la canción sigue sola. Tramos elegidos con boca.py + revisión de su cara a 3–5 cuadros/s.
- **Inicio**: solo los dos "peleándose" de broma bajo el título (él 8,0–9,5 / amigo 115,6–117,0 / él 11,0–12,9); él
  se pone serio a los 16,8 s y dice "Bro, me acabo de acordar…" (16,75–21,7, segundo texto a +2,45 s).
- **Zooms de la referencia** (medidos con ORB plano a plano): acercamiento lento ~8 % o alejamiento ~10 % en los
  planos que lo tienen, carteles negros con el texto que se acerca, y al final zoom de golpe (×1,95→×1,33).
- **Campana del instituto** (en la referencia, 29,3–31,4 s): extraída del original con máscara espectral y puesta en
  el plano "Vamos" del pasillo.
- **Final ya sorprendido**: 1:45,7–1:48 de su grabación (boca en "O"). Toma 14 tenía un corte oculto a 2:17
  (va a la cámara): "Yo no voy a estudiar" 133,2–135,6 y "Si bro" / "¡Esa es!" de la segunda parte.

## v3 (2-dic, 3ª corrección): dura exactamente 53,4 s
- Los 27 cortes del reel en el mismo segundo (`PLANOS` con desde/hasta del reel). Cada toma entra ~0,2 s antes de que
  él abra la boca; si la frase es más larga que el plano del reel se acelera un poco (×1,1–1,3; sin sonido no se nota).
- Comprobado con boca.py: todos los textos salen a ±0,2 s de que empiece a mover la boca. Fuera los arranques en los
  que todavía vuelve de la cámara (cara que encoge: toma 2 hasta 15,6 s, toma 5 hasta 39,9 s).
- Profesor: segunda toma ("Vale clase, sentaros" 192,9 s, "Este es el tuyo" 195,1 s al entregar el folio).

## v4 (2-dic): la primera parte (el cuarto) con cada frase en su toma
- Toma 2 (14,6–22,4): pelea de broma y a los 16,8 s se queda **callado con cara rara** → plano 3 (el amigo le
  pregunta "¿Qué pasa?"). Antes se usaba para "Bro, me acabo de acordar…" y no movía la boca.
- Toma 3: 24,4–26,4 cara de dolor con ojos cerrados ("Bro, me acabo de acordar…") y 26,5–29,7 habla ("tenemos un
  examen la semana que viene").
- Toma 4: 36,0 ojos muy abiertos = "¿En serio?". Toma 5: mano en la barbilla ("Mmm") y habla a 41,7 = "¿No
  deberíamos empezar a estudiar?". Toma 6: mano en la barbilla, sonríe y habla a 47,6 = "Entonces yo tampoco…".
- v5 (2-dic): inicio ya golpeando (8,55 s); "me acabo de acordar / tenemos un examen" desde que empieza a hablar
  (26,45–31,6 a ×1,27, sin la cara de colocarse); "¿Y qué?" sin el momento quieto (128,15); "¿No deberíamos…?"
  hablando (40,9 a ×1,15); "Yo no voy a estudiar" desde que habla (133,2). Alejandro: "está excelente".

## v6 (3-dic, audio de Mac4nthony): "los cortes se notan" y "los fondos son los mismos"
- Lo que dijo: no se debe ver cuando empieza/deja de grabar (va a la cámara); él y el amigo no pueden tener el mismo
  fondo: plano y **contraplano** del mismo sitio (él en una parte de la habitación, el amigo en la otra). Igual en el
  pasillo. Quiere una edición "más profesional".
- Fondos nuevos de Gemini (contraplano, el mismo sitio visto desde el otro lado, 3-dic): `cuarto-amigo.jpg`,
  `pasillo-amigo.jpg`, `aula-amigo.jpg`. Mientras no estén, el script usa el fondo en espejo (solo para pruebas).
- Quitados los momentos de cámara: amigo 1 empieza en 116,0 (antes salía agachado entrando); toma 3 acaba en 30,95
  (luego se acerca a la cámara; ×1,098); "Si" del pasillo 158,66–160,22 (antes se giraba hacia la cámara al final).
- Recorte más integrado: fondo con desenfoque de móvil (3 px), su tono llevado un poco hacia la luz del fondo,
  "light wrap" en el borde y grano fino común.

## v7 (3-dic): "más dinámico, que no se quede parado antes de hablar"
- Cada plano con diálogo empieza ya hablando: el bruto se adelanta lo que tardaba en abrir la boca (0,25–0,7 s, medido
  con `boca.json`: primer cuadro con apertura > 0,035 tres cuadros seguidos) y los textos salen en el mismo corte.
- El "Si" del pasillo dura 0,83 s (no se puede alargar: luego se gira a la cámara); el cartel "Día de resultados"
  entra antes y el plano siguiente gana ese tiempo. Duración total igual (53,4 s).
- Revisados los finales que se alargan (0,25–0,45 s): sigue actuando, nunca va a la cámara.
