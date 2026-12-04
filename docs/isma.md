# Isma rCastro · shorts de música (cliente nuevo, dic 2026)

Llegó por Alejandro el 4-dic con un RAR (su video, imágenes y referencias) y 4 enlaces de Drive.
**La referencia 4 no cuenta** (era de Roblox, se le coló). Guían el estilo las referencias 1–3.

## Material
- `public/isma/bruto.mp4`: él a cámara, 576×1024 30 fps, 21,7 s (pasamontañas negro con ojos rojos,
  camiseta roja "puerto rico", micro de audífonos). Baja resolución → `proxy.mp4` a 1080×1920 (Lanczos + nitidez).
- `public/isma/material/img1..4.jpg`: capturas (historias de Instagram de Bad Bunny con Soda Stereo,
  Pixies, Joachim Witt; foto con gorra "I'm with the band"; foto bajo la lluvia). `scripts/isma/material.py`
  recorta los mosaicos en tarjetas sueltas (`historia-*.jpg`, `concierto-*.jpg`, `benito-gorra.jpg`, `gorra-cerca.jpg`)
  y limpia la voz (`voz.wav`).

## Estilo (de sus referencias)
- Cortes secos cada 1–3 s entre su cara (con zoom de golpe) y el material a pantalla completa.
- Material como tarjeta recta con borde blanco sobre su propia foto desenfocada.
- Subtítulo de **una palabra**, Anton mayúsculas, blanco con trazo negro, a y≈1180; clave en color:
  rojo #FF2E3B (BAD BUNNY, BENITO), amarillo #FFD21F (PRUEBAS, TEORÍA, LOOK, GORRA, HISTORIA, CONTEXTO, ÁLBUM, PROYECTO).
- Título gigante "THE / ROCK" rojo con temblor y destello cuando lo dice.
- Efectos de Mixkit suaves (barridos en los cortes, golpe en ROCK, pops en las historias). Voz a −14 LUFS.

## Archivos
- `scripts/isma/guion.py <transcripción.json>` → `src/isma/guion.json` + `public/isma/mezcla.wav`.
- `src/isma/TheRock.tsx` (composición `IsmaTheRock`, 1080×1920 30 fps).
- Entregas en `out/isma/enviar/`.

## Pendiente (preguntado a Alejandro, 4-dic)
- ¿Hay original del video en más calidad? (llegó a 576×1024).
- Música de fondo: ElevenLabs (rock instrumental ~22 s, ~300 créditos, **pedir permiso**), una canción que mande, o que Isma la ponga en la app.
- Clips en video de Bad Bunny / las bandas para el B-roll (opcional).
