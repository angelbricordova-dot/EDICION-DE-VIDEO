# Angelica: video ensayo de cumpleaños (proyecto personal de Alejandro)

Regalo para el cumpleaños de Angelica (**22-nov-2026**); pronto cumplen un año juntos. Video ensayo íntimo
al estilo de Atherion ("cine en un minuto": lo pequeño, lo cotidiano, voz en off poética). **Voz: Alejandro**
(él graba todo el guion). Montaje en Premiere (Alejandro) + escenas que hago yo en Remotion.

## Formato y tono
- **4:3** (1440 × 1080) para verlo en el móvil. Sin capítulos: un solo hilo continuo, voz en off de Alejandro.
- Hilo: la luz (de penumbra fría a cálido y dorado). Fe compartida: se conocieron por la iglesia, ella le
  regaló una Biblia, Eclesiastés 4:9-12 ("la cuerda de tres hilos no se rompe fácilmente").
- Material (`public/angelica/fotos/14 DE FEBRERO/`): fotos, capturas de chats, videos cortos, su primer
  audio ("En un rato te respondo, es que ya no tengo batería…"), música (`musica/musica para el video.mp3`, 2:20).

## Datos reales (de las capturas)
- 16-oct-2025: primer mensaje de él por Instagram ("Creo que te he visto en la iglesia…"); ella: "también te
  vi la última vez creo". Bio de ella: "Levántate y come, porque largo camino te resta" (estudia Farmacia).
- 19-oct-2025: primera llamada. 22-oct: llamada de 8 h. 26-oct: llamada de 10 h. Llamadas por Discord viendo
  Lupin y Malcolm. Chats: "Ven" / "No mentira, cuando Dios quiera"; "Quiero verte jugar fútbol con tus
  amigos"; ella le regaña por comprarle a todos antes que a él; él en la UCV.
- Primera salida (foto con Mickey, flores), iglesia, su bautizo, comidas, Tucacas, piscina, pool, MK, su
  "cuñi" y "mis amadas", fotos de pequeños.

## Guion v2 (continuo, ≈ 4:30)
Ver el texto aprobado en el chat del 19-nov; se guarda aquí cuando Alejandro lo confirme.

## Lo que hago yo (Remotion → archivos para Premiere)
- Títulos de capítulo y frases en pantalla (tipografía serif fina, entrada lenta, grano).
- Animaciones de luz: luz que se enciende en la oscuridad, partículas/bokeh, destellos para transiciones
  (exportadas con fondo transparente, ProRes 4444, para poner encima en Premiere).
- Contador de días juntos y, si da tiempo, el cielo estrellado de la noche en que se conocieron.
- Ayuda con la mezcla de su voz (limpieza, ecualización) y música.

## Pendiente de Alejandro
- Respuestas a las preguntas del guion (recuerdos, fecha de inicio, cómo se conocieron).
- Fotos y videos de ellos y de ella; formato (16:9 cine o vertical).
- Grabar la voz cuando el guion esté aprobado.

## Paquete final (1-dic) → montaje completo en Remotion
Alejandro mandó el paquete "Considera los lirios" (`public/angelica/paquete/paquete-video-mi-lirio/`): voz en off
limpia (4:12), subtítulos, guion visual plano por plano, 72 fotos (A–J), clips, música (*Everything is romantic*,
Alina Kay remix) y el primer audio de voz de ella. Ella cumplió 19 el 22-11-2026; la llama "mi Lirio".
- **Formato:** vertical 1080×1920, 30 fps, 4:32 (13 s de apertura + voz + 7 s de cierre). `src/angelica/Lirios.tsx`
  (`Lirios` con subtítulos y `LiriosSinSubtitulos`), planos en `scripts/angelica/guion.py` → `src/angelica/guion.json`.
- **Estilo:** Ken Burns lento, fundidos de 0,35 s, cálido con grano y viñeta; mes difícil frío/desaturado; giro de
  color a 1:40. Fotos pequeñas (chats, la niña, iglesia…) en tarjeta sobre vinotinto, sin pixelar.
- **Textos:** versículo (Fraunces Italic amarillo pálido), "Mi Lirio" con el lirio, "19", "20 · 25 · 30", nota en
  Caveat "miedo de no ser suficiente", trenza de tres hilos "Tú · yo · Dios" (con temblor), cierre "Feliz
  cumpleaños, mi Lirio · 22 · 11 · 2026". Subtítulos DM Sans crema con sombra (sin repetir el versículo).
- **Stock:** lirios, billetes, lluvia y libreta generados con IA en Canva (`public/angelica/stock/`). Tulipanes,
  anillo y pinceladas no salieron (cuota de Canva agotada): tulipanes = foto de flores en la Plaza La Soledad; anillo
  de oro y pinceladas de colores = gráficos animados propios.
- **Sonido** (`scripts/angelica/mezcla.py`): su primer audio solo sobre negro; colchón de acordes sintetizado (sin
  derechos) hasta 1:01; nota grave casi en silencio en el mes difícil; vuelve en el giro; *Everything is romantic*
  desde 2:27 y crece al final; música −19 dB bajo la voz; −14 LUFS.
- Entregado (1-dic): 4:32, 1080×1920 (99 MB, para YouTube) y copia móvil 720p (29 MB). Render por tramos de 1400 cuadros (disco justo); besito.mov (HEVC 10 bits) pasado a besito.mp4 H.264 porque tumbaba el navegador.
