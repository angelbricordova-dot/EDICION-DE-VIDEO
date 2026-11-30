# Monólogo "el miedo a no ser suficiente" (IMG_4154, 30-nov)

Alejandro pidió hacer su video **exactamente igual** que un reel de referencia, con la misma música ("Present").

## Lo que se midió de la referencia (`public/monologo/material/referencia.mp4`, 720×1280, 58,4 s)
- Vertical 9:16, plano horizontal en una franja central (filas 353–878 de 1280 → 1080×788 en y=530), negro arriba/abajo.
- Tono oscuro, cálido, contrastado.
- Subtítulos de una palabra (o dos si la primera es corta: "a tener,", "tú no", "Y entonces"), amarillo #E0B72E,
  Montserrat 700, con sombra suave, al lado de la persona.
- Música "Present" seguida desde 63,75 s, sin ducking, ~4 dB por debajo de la voz; −14 LUFS.
- Mismo guion que su toma: la puntuación y mayúsculas se copian de la transcripción de la referencia.

## Montaje
- `scripts/monologo/montaje.py` (ffmpeg + ASS): su toma desde 4,85 s (antes se acomoda), recorte 986×720 centrado en
  su cara, palabra a la derecha de la cara (x 845, y 860), música a −4,5 dB de su voz, 56,8 s.
