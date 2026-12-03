# Miniatura VR (cliente nuevo, 1-dic): canal de juegos de VR

Referencias: miniaturas de un canal de VR (Blade and Sorcery, Haymaker, Battle Talent…): captura en primera persona
del momento clave, manos/arma en primer plano, enemigo reaccionando, cielo azul limpio, colores muy saturados,
contraste alto, luz de impacto y chispas, brillo en el arma, viñeta suave, detalle nítido; sin texto.
- Captura del cliente: `public/miniaturavr/captura.png` (katana en el cuello de un enemigo, desierto, 1920×1080).
- `scripts/miniaturavr/psd.py` (psd-tools) → `out/miniaturavr/miniatura-vr.psd` con 9 capas: captura original,
  color (saturación y contraste), cielo azul, brillo de la katana (Trama), luz de impacto (Trama), chispas (Trama),
  luz cálida en la cara (Trama), nitidez de paso alto (Superponer) y viñeta (Multiplicar). Vista previa 1280×720.
- Prompts para regenerarla con IA (Gemini / Nano Banana) en el chat del 1-dic.
- Final (1-dic): imagen de la IA (Gemini) como base a 1920×1080 + retoques suaves (`psd_ia.py` → `miniatura-vr-final.psd`, 8 capas, la captura original oculta como referencia).
- 2-dic: el cliente pidió manos menos realistas → capa "Manos menos realistas" (polígono de cada mano, mediana + desenfoque suave, piel más uniforme, contorno fino) y sin nitidez de paso alto sobre las manos.

## Miniatura 2 (3-dic): BONELAB con el compañero IA "Doppel"
- Video: "¿Puedo pasarme la campaña de BONELAB con un compañero con IA malísimo?". Doppel = muñeco de pelo oscuro
  hacia arriba, cara de nada, buzo gris con línea naranja punteada. Chiste central: se queda mirando la pared
  mientras al jugador lo matan; le pega a su compañero; el jugador le agarra la cara; go-karts y lo atropella.
- Captura: `public/miniaturavr/bonelab-captura.png` (Doppel de frente, mano en su pecho y pistola).
- `scripts/miniaturavr/bonelab.py` → `out/miniaturavr/enviar/miniatura-bonelab.psd` (8 capas: captura, color,
  cielo más vivo, contraluz azul, luz en la cara, brillo de la pistola, nitidez, viñeta) + jpg 1920/1280.
  Primer intento demasiado fuerte (manos rojas, cara quemada): retoque suave, que siga pareciendo el juego.
- Prompts de Gemini para una versión con IA en el chat del 3-dic.
- Versión IA (3-dic, pedida por el estilo del cliente: 3D brillante, manos menos realistas): Gemini re-renderizó la
  captura (`public/miniaturavr/bonelab-ia.jpg`) pero la sacó al exterior con cielo azul. Alejandro quiere que siga
  dentro de la nave. `scripts/miniaturavr/bonelab_ia.py` cambia el cielo azul de Gemini por el de la captura
  (nebulosa roja, estrellas, focos; saturación 1.5, contraste 1.25), repone el cartel "BONEL" y añade neblina rosada
  en Trama. PSD de 8 capas (captura oculta de referencia) → `out/miniaturavr/enviar/miniatura-bonelab-ia*.{psd,jpg}`.
  Prompt que funcionó en Gemini: "Edita la PRIMERA imagen, no cambies composición…"; nunca pedir "cielo azul".
  Alejandro pidió de vuelta el letrero "06 MODS" (importante): se pintan las letras oscuras de la captura sobre la
  pared de Gemini (4 px a la izquierda). Halo azul de Gemini en los bordes: máscara crecida 2 px + relleno con colores
  vecinos (convolución normalizada). Para un acabado sin uniones: se le manda a Gemini la composición
  (`PARA-GEMINI-bonelab.jpg`) con un prompt de "un solo render coherente, interior de estación espacial, nebulosa roja,
  conserva 06 MODS y BONEL, manos estilizadas, no cambies composición".
- **Final (3-dic):** Gemini con ese prompt devolvió la imagen limpia (sin uniones, con 06 MODS, BONEL y la nebulosa):
  `public/miniaturavr/bonelab-gemini-final.jpg` (1376×768). `scripts/miniaturavr/bonelab_final.py` la lleva a
  1920×1080 y pone nitidez, luz suave en la cara y viñeta en capas → `out/miniaturavr/enviar/miniatura-bonelab-final*`.
  Lección: el mejor flujo fue componer yo el fondo correcto y que Gemini solo "unifique el render".
- **Cara original (3-dic):** Gemini embellece a Doppel (guapo, pelo hacia atrás). `scripts/miniaturavr/bonelab_cara.py`
  pega la cabeza de la captura sobre la final (puntos MediaPipe, ajuste de semejanza; las dos caras casi coinciden),
  máscara = contorno de la cara + pelo oscuro, color de piel igualado → `PARA-GEMINI-cara-bonelab.jpg` +
  `CARA-original-doppel.jpg` (primer plano de referencia). Prompt: "solo pasa la cara al estilo 3D, no la embellezcas,
  ojos caídos medio cerrados, boca abierta, pelo despeinado en punta; no cambies nada más".

