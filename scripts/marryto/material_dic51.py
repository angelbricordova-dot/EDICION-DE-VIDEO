"""Imágenes de arriba para Marryto diciembre 51–66 (11-dic).

- 51-52: tarjeta "Lee esto" redibujada en alta. Doc: "Que en el 1. Mamá ponga PAPÁ y las letras de otro color
  para que sea diferente" (el ejemplo es un Short del propio Marryto).
- 59-60: "VALES MÁS DE LO QUE TE IMAGINAS" estirado (se lee mirando de canto) redibujado en alta.
- El resto: recorte de la miniatura 1080 del Short (sin el título quemado, que va en nuestra letra).
Salida: public/marryto/material/dic-<par>.jpg
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[2]
PUB = RAIZ / "public" / "marryto"
MAT = PUB / "material"
FUE = PUB / "fuentes"

# par → (id del Short, caja en la miniatura 1080×1920) — solo la imagen, sin títulos
RECORTES = {
    "53-54": ("dTRoYpQkG7w", (0, 386, 1080, 828)),
    "55-56": ("yyozLR8WzZo", (0, 62, 1080, 1022)),  # con "¿Cuántos 3 ves?" arriba, como el Short
    "57-58": ("CJWBhchq9g0", (222, 116, 808, 728)),
    "61-62": ("_4d2AUzfYiA", (222, 48, 858, 700)),
    "63-64": ("2Zhp_aQWDz4", (229, 42, 852, 573)),
    "65-66": ("kwQbUsQMJlQ", (4, 4, 1076, 676)),  # cortado sobre el título; borde azul redibujado
}


# filas (del recorte) con el título quemado encima de la imagen → se rellena con inpainting
TAPAR = {}


def recortes():
    for par, (vid, caja) in RECORTES.items():
        im = Image.open(PUB / "shorts" / f"{vid}-oardefault.jpg").convert("RGB").crop(caja)
        if par in TAPAR:
            import cv2
            import numpy as np
            sys.path.insert(0, str(Path(__file__).resolve().parent))
            from material_dic32 import mascara_titulo
            a = np.array(im)
            m = mascara_titulo(a, *TAPAR[par])
            im = Image.fromarray(cv2.inpaint(a, m.astype(np.uint8) * 255, 7, cv2.INPAINT_TELEA))
        if par == "65-66":  # cierra por abajo el marco azul de cada foto
            d = ImageDraw.Draw(im)
            azul = im.getpixel((1, 300))
            for x0, x1 in ((0, 531), (541, im.width - 1)):
                d.rounded_rectangle((x0, -40, x1, im.height - 1), 26, outline=azul, width=6)
        if im.width < 1000:
            im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS)
        im.save(MAT / f"dic-{par}.jpg", quality=95)
        print(par, im.size)


def lee_esto():
    """Tarjeta blanca como la del Short, con PAPÁ y colores nuevos."""
    W, H = 1000, 1390
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    titulo = ImageFont.truetype(str(FUE / "fredoka700.ttf"), 128)
    lista = ImageFont.truetype(str(FUE / "baloo800.ttf"), 92)
    nums = ImageFont.truetype(str(FUE / "baloo800.ttf"), 120)
    ROJO, ROJO_OSC = "#E53935", "#7F0000"
    LISTA = "#1B1B1B"
    VERDE_N, VERDE_OSC = "#8E24AA", "#38006B"  # "Ahora lee esto" en morado

    def centrado(y, txt, f, color, borde=None, bw=0):
        w = d.textlength(txt, font=f)
        d.text(((W - w) / 2, y), txt, font=f, fill=color, stroke_width=bw, stroke_fill=borde)
        return w

    w = centrado(18, "Lee esto:", titulo, ROJO, ROJO_OSC, 5)
    d.rounded_rectangle(((W - w) / 2 - 10, 178, (W + w) / 2 + 10, 190), 6, fill=ROJO)
    items = ["Papá", "¿", "Tú", "Sabes", "Quién", "Eres", "La", "Mejor madre", "Del mundo ?"]
    y = 200
    for i, t in enumerate(items, 1):
        d.text((70, y), f"{i}.", font=lista, fill=ROJO if i == 1 else LISTA)
        d.text((185, y), t, font=lista, fill=ROJO if i == 1 else LISTA)
        y += 92
    w = centrado(y + 14, "Ahora lee esto:", ImageFont.truetype(str(FUE / "fredoka700.ttf"), 100), VERDE_N, VERDE_OSC, 4)
    d.rounded_rectangle(((W - w) / 2 - 10, y + 142, (W + w) / 2 + 10, y + 152), 5, fill=VERDE_N)
    centrado(y + 160, "7, 8, 9, 6, 3", nums, LISTA)
    im.save(MAT / "dic-51-52.jpg", quality=95)
    print("51-52", im.size)


def vales_mas():
    """Texto comprimido a lo ancho (se lee inclinando el móvil / mirando por el agujero del cargador)."""
    frase = "VALES MAS DE LO QUE TE IMAGINAS"  # sin tilde, como el Short
    f = ImageFont.truetype(str(FUE / "anton.ttf"), 400)
    caja = list(f.getbbox(frase))
    caja[1], caja[3] = f.getbbox("VALES")[1], f.getbbox("VALES")[3]  # alto de las mayúsculas (la cola de la Q se corta)
    tw, th = caja[2] - caja[0], caja[3] - caja[1]
    txt = Image.new("L", (tw, th), 255)
    ImageDraw.Draw(txt).text((-caja[0], -caja[1]), frase, font=f, fill=0)
    W, H = 1000, 920
    txt = txt.resize((W - 60, H - 60), Image.LANCZOS)
    im = Image.new("RGB", (W, H), "white")
    im.paste(txt.convert("RGB"), (30, 30))
    im.save(MAT / "dic-59-60.jpg", quality=95)
    print("59-60", im.size)


if __name__ == "__main__":
    MAT.mkdir(parents=True, exist_ok=True)
    recortes()
    lee_esto()
    vales_mas()
