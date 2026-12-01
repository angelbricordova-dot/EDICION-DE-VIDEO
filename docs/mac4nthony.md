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
