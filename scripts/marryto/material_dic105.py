"""Marryto diciembre 105–120 (21-dic): imágenes de arriba → public/marryto/material/dic-<par>.jpg

- 105-106 "Lee esto": el Short es nuestra tarjeta del 51-52 → redibujada en alta con otros colores (azul/naranja).
- 109-110 perros ("cierra los ojos al 80%"): recorte de la miniatura (sin el título quemado).
- 119-120 tomates: Doc "No pongas la misma imagen, haz una de cero" → `tomates_119.mjs` (vectores) → aquí solo se copia.

    G=$(npm root -g)/ node scripts/marryto/tomates_119.mjs
    python3 scripts/marryto/material_dic105.py && python3 scripts/marryto/diciembre105.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[2]
PUB = RAIZ / "public/marryto"
MAT = PUB / "material"
FUE = PUB / "fuentes"

# par → (id del Short, caja en la miniatura 1080×1920) — solo la imagen, sin títulos
RECORTES = {
    "109-110": ("EZXTUD-7UA4", (34, 208, 1046, 830)),  # perros en el césped
}


def recortes():
    for par, (vid, caja) in RECORTES.items():
        im = Image.open(PUB / "shorts" / f"{vid}-oardefault.jpg").convert("RGB").crop(caja)
        if im.width < 1000:
            im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS)
        im.save(MAT / f"dic-{par}.jpg", quality=95)
        print(par, im.size)


def lee_esto():
    """Tarjeta "Lee esto" (misma letra que la del 51-52) con colores nuevos para que no sea la misma imagen."""
    W, H = 1000, 1390
    im = Image.new("RGB", (W, H), "#FFFDF4")
    d = ImageDraw.Draw(im)
    titulo = ImageFont.truetype(str(FUE / "fredoka700.ttf"), 128)
    lista = ImageFont.truetype(str(FUE / "baloo800.ttf"), 92)
    nums = ImageFont.truetype(str(FUE / "baloo800.ttf"), 120)
    AZUL, AZUL_OSC = "#1E88E5", "#0D3C7A"
    LISTA = "#1B1B1B"
    NAR, NAR_OSC = "#FB8C00", "#8A3A00"

    def centrado(y, txt, f, color, borde=None, bw=0):
        w = d.textlength(txt, font=f)
        d.text(((W - w) / 2, y), txt, font=f, fill=color, stroke_width=bw, stroke_fill=borde)
        return w

    w = centrado(18, "Lee esto:", titulo, AZUL, AZUL_OSC, 5)
    d.rounded_rectangle(((W - w) / 2 - 10, 178, (W + w) / 2 + 10, 190), 6, fill=AZUL)
    items = ["Papá", "¿", "Tú", "Sabes", "Quién", "Eres", "La", "Mejor madre", "Del mundo ?"]
    y = 200
    for i, t in enumerate(items, 1):
        d.text((70, y), f"{i}.", font=lista, fill=AZUL if i == 1 else LISTA)
        d.text((185, y), t, font=lista, fill=AZUL if i == 1 else LISTA)
        y += 92
    w = centrado(y + 14, "Ahora lee esto:", ImageFont.truetype(str(FUE / "fredoka700.ttf"), 100), NAR, NAR_OSC, 4)
    d.rounded_rectangle(((W - w) / 2 - 10, y + 142, (W + w) / 2 + 10, y + 152), 5, fill=NAR)
    centrado(y + 160, "7, 8, 9, 6, 3", nums, LISTA)
    im.save(MAT / "dic-105-106.jpg", quality=95)
    print("105-106", im.size)


def propias():
    for par, nombre in {"119-120": "dic-119-120-tomates.png"}.items():
        im = Image.open(MAT / "orig" / nombre).convert("RGB")
        im.save(MAT / f"dic-{par}.jpg", quality=95)
        print(par, im.size)


if __name__ == "__main__":
    recortes()
    lee_esto()
    propias()
