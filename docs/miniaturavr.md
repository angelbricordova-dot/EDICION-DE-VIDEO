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
