"""Marryto diciembre 1–2: foto completa (167, la que mandó en alta) con "Ves algo raro en esta foto?" encima en blanco
con borde negro, como el Short original → public/marryto/material/dic-1-2-titulo.png (franja de arriba transparente).

    python3 scripts/marryto/titulo_foto_dic.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[2]
M = RAIZ / "public/marryto/material"

foto = Image.open(M / "dic-1-2-alta.jpg").convert("RGBA")
W, H = foto.size
t = "Ves algo raro en esta foto?"
d0 = ImageDraw.Draw(foto)
tam = int(W * 0.09)
while True:  # lo más grande que quepa en el ancho de la foto
    f = ImageFont.truetype(str(RAIZ / "public/marryto/fuentes/montserrat-700.ttf"), tam)
    bb = d0.textbbox((0, 0), t, font=f, stroke_width=11)
    if bb[2] - bb[0] <= W * 0.97:
        break
    tam -= 2
bb = d0.textbbox((0, 0), t, font=f, stroke_width=11)
alto = bb[3] - bb[1] + 24
lienzo = Image.new("RGBA", (W, H + alto), (0, 0, 0, 0))
lienzo.paste(foto, (0, alto))
d = ImageDraw.Draw(lienzo)
d.text(((W - (bb[2] - bb[0])) // 2 - bb[0], 6 - bb[1]), t, font=f, fill="white", stroke_width=11, stroke_fill="black")
lienzo.save(M / "dic-1-2-titulo.png")
print(lienzo.size)
