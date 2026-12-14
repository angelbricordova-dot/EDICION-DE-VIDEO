"""Imágenes de arriba para Marryto diciembre 67–80 (12-dic).

- 69-70: tabla "Según la primera letra de tu nombre…" redibujada en alta con el círculo en M = 100 %
  (Doc: "YO: 100%"; Marryto empieza por M).
- 73-74: Doc "NO HAGAS LA MISMA IMAGEN, pero parecida" → imagen propia (`material/orig/dic-73-74-base.jpg`, generada sin
  números) y los 6 escondidos los pone este script.
- El resto: recorte de la miniatura 1080 del Short, por encima del título quemado.
Salida: public/marryto/material/dic-<par>.jpg
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[2]
PUB = RAIZ / "public" / "marryto"
MAT = PUB / "material"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"

RECORTES = {
    "67-68": ("T0hC0gYi8aU", (300, 175, 780, 660)),
    "71-72": ("3m0fCt11na0", (55, 80, 1080, 675)),
    "77-78": ("ZCM_gpSH-j8", (130, 82, 948, 554)),
    "79-80": ("ObC-cJLWQ3A", (232, 68, 855, 608)),
}


# margen extra abajo (color del borde) para que el título, que pisa la imagen, no tape lo importante
RELLENO = {"77-78": 80, "69-70": 50}


def relleno(im, par):
    px = RELLENO.get(par, 0)
    if not px:
        return im
    fila = im.crop((0, im.height - 6, im.width, im.height - 2)).resize((1, 1), Image.BOX).getpixel((0, 0))
    nueva = Image.new("RGB", (im.width, im.height + px), fila)
    nueva.paste(im, (0, 0))
    return nueva


# 14-dic, Alejandro: "para el 75 y 76 usa mejor la imagen que te pasé que tiene mejor calidad"
PROPIAS = {"75-76": "dic-75-76-manzanas.jpg"}


def propias():
    for par, nombre in PROPIAS.items():
        im = Image.open(MAT / "orig" / nombre).convert("RGB")
        im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS) if im.width > 1000 else im
        im.save(MAT / f"dic-{par}.jpg", quality=95)
        print(par, im.size)


def recortes():
    for par, (vid, caja) in RECORTES.items():
        im = Image.open(PUB / "shorts" / f"{vid}-oardefault.jpg").convert("RGB").crop(caja)
        if im.width < 1000:
            im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS)
        im = relleno(im, par)
        im.save(MAT / f"dic-{par}.jpg", quality=95)
        print(par, im.size)


def linea(txt, tam, ancho_max, estrecho=0.84):
    """Texto en serif negrita algo estrecho (como la tabla del Short); si no cabe se estrecha más."""
    f = ImageFont.truetype(SERIF, tam)
    x0, y0, x1, y1 = f.getbbox(txt)
    im = Image.new("L", (x1 + 4, round(tam * 1.25)), 0)
    ImageDraw.Draw(im).text((0, 0), txt, font=f, fill=255)
    w = round(im.width * estrecho)
    if w > ancho_max:
        w = ancho_max
    return im.resize((w, im.height), Image.LANCZOS)


def cerebro():
    W, H = 1000, 1060
    im = Image.new("RGB", (W, H), "white")
    negro = Image.new("RGB", (W, H), "#111")

    def poner(m, x, y, centrado=False):
        if centrado:
            x = (W - m.width) // 2
        im.paste(negro.crop((0, 0, m.width, m.height)), (x, y), m)

    y = 18
    for t in ("Según la primera letra de", "tu nombre, ¿cuánto cerebro", "tienes?"):
        poner(linea(t, 84, 940, 0.9), 0, y, True)
        y += 86
    izq = [("M", "100%"), ("W", "50%"), ("A", "30%"), ("X", "Un poquito"), ("H", "Ningún cerebro"), ("I", "Infinito"),
           ("P", "Ningún cerebro"), ("E", "Ilimitado"), ("C", "Infinito"), ("L", "Nada"), ("J", "Ningún cerebro"), ("O", "80%")]
    der = [("F", "0%"), ("N", "0%"), ("K", "0%"), ("Z", "99%"), ("Q", "10%"), ("R", "99.99%"), ("T", "0%"),
           ("G", "Ningún cerebro"), ("U", "Un poquito"), ("S", "Ilimitado"), ("Y", "Nada"), ("B", "0%"), ("V", "Ningún cerebro")]
    top = y + 14
    paso_i = (H - top - 20) / len(izq)
    paso_d = (H - top - 20) / len(der)
    d = ImageDraw.Draw(im)
    d.line((520, top, 520, H - 18), fill="#111", width=4)

    def fila(x, yy, letra, valor, ancho):
        largo = len(valor) > 6
        m = linea(f"{letra} = {valor}", 66 if not largo else 62, ancho, 0.86 if not largo else 0.74)
        poner(m, x, round(yy))
        return m

    for i, (l, v) in enumerate(izq):
        m = fila(28, top + i * paso_i, l, v, 470)
        if l == "M":  # círculo rojo a mano alzada, como el del Short pero en la M
            yy = top + i * paso_i
            d.ellipse((6, yy - 4, 28 + m.width + 34, yy + m.height - 6), outline="#C0392B", width=7)
    for i, (l, v) in enumerate(der):
        fila(560, top + i * paso_d, l, v, 425)
    im = relleno(im, "69-70")
    im.save(MAT / "dic-69-70.jpg", quality=95)
    print("69-70", im.size)


def seises():
    """73-74: los 6 escondidos sobre la imagen propia (si ya está)."""
    base = MAT / "orig" / "dic-73-74-base.jpg"
    if not base.exists():
        print("73-74 falta", base)
        return
    im = Image.open(base).convert("RGB")
    im.save(MAT / "dic-73-74.jpg", quality=95)
    print("73-74", im.size)


if __name__ == "__main__":
    MAT.mkdir(parents=True, exist_ok=True)
    recortes()
    propias()
    cerebro()
    seises()
