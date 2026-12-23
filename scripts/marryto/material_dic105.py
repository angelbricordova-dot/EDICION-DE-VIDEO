"""Marryto diciembre 105–120 (21-dic): imágenes de arriba → public/marryto/material/dic-<par>.jpg

- 105-106 "Lee esto": el Short es nuestra tarjeta del 51-52 → redibujada en alta con otros colores (azul/naranja).
- 109-110 perros ("cierra los ojos al 80%"): recorte de la miniatura (sin el título quemado).
- 111-112 "Ingrese el código": capa con los números 1–9 encima de su video (Doc: "el codigo que sea 2247", va en el título).
- 113-114 "Solo los hombres entenderán": tras sus gestos, los aviones Invierno/Verano del Short (cuadro del .rar, sin la
  marca de agua ni sus letreros, que se rehacen en Cocogoose) dentro de la zona segura.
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
    # miniatura de 1215×2160: el cuadro del pavo hasta justo encima del título del Short (pierde ~55 px del mantel)
    "117-118": ("5My41Lf87Yk", (118, 58, 1097, 767)),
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


def teclado():
    """PNG transparente 1080×1920: números 1–9 en blanco con borde negro, como el Short.
    23-dic (Fernando): "como en el ejemplo, más separados los números y más abajo" → rejilla ancha como el Short
    (columnas 215/540/855, en el Short 218/536/836) sobre el torso, por debajo de su barbilla (filas 1170/1410/1650;
    en el Short 1076/1380/1690). Antes iban apretados encima de su cabeza (filas 495/610/725)."""
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(str(FUE / "fredoka700.ttf"), 104)
    cols, filas = [215, 540, 855], [1170, 1410, 1650]
    for i in range(9):
        x, y = cols[i % 3], filas[i // 3]
        d.text((x, y), str(i + 1), font=f, fill="white", anchor="mm", stroke_width=7, stroke_fill="black")
    im.save(MAT / "dic-111-112-numeros.png")
    print("111-112 números", im.getbbox())


def aviones():
    """Fotograma 1080×1920 de los aviones (113-114): fondo negro y las dos fotos como en el Short."""
    import subprocess

    import cv2
    import numpy as np

    tmp = MAT / "orig/dic-113-114-cuadro.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "5.5", "-i", str(PUB / "shorts/dic/ej113-114.mp4"),
                    "-frames:v", "1", str(tmp)], check=True)
    a = cv2.imread(str(tmp))
    m = np.zeros(a.shape[:2], np.uint8)
    for x0, y0, x1, y1 in [(0, 405, 100, 505), (640, 540, 975, 625), (635, 1128, 935, 1215)]:  # marca, Invierno, Verano
        m[y0:y1, x0:x1] = 255
    a = cv2.inpaint(a, m, 9, cv2.INPAINT_TELEA)
    foto = Image.fromarray(cv2.cvtColor(a, cv2.COLOR_BGR2RGB))
    # 22-dic: Alejandro pidió las fotos encuadradas como en el Short (a todo el ancho, misma altura).
    # 23-dic (Fernando): "un poco más pequeña, en YouTube se va a cortar por la zona segura" → el mismo encuadre del
    # Short escalado a 834 px (x 48–882, el borde derecho seguro por debajo de y 778) y centrado en y 244–1428.
    W, X = 834, 48
    k = W / 1080
    fotos = foto.crop((0, 368, 1080, 1551))
    fotos = fotos.resize((W, round(fotos.height * k)), Image.LANCZOS)
    Y = 244 + (1184 - fotos.height) // 2
    lienzo = Image.new("RGB", (1080, 1920), "black")
    lienzo.paste(fotos, (X, Y))
    d = ImageDraw.Draw(lienzo)
    f = ImageFont.truetype(str(FUE / "cocogoose.ttf"), round(70 * k))
    for (cx, cy), texto in [((808, 583), "Invierno"), ((790, 1171), "Verano")]:
        d.text((X + cx * k, Y + (cy - 368) * k), texto, font=f, fill="white", anchor="mm", stroke_width=6,
               stroke_fill="black")
    lienzo.save(MAT / "dic-113-114-aviones.png")
    y = Y + fotos.height
    print("113-114 aviones hasta y", y)


def propias():
    for par, nombre in {"119-120": "dic-119-120-fresas.png"}.items():
        im = Image.open(MAT / "orig" / nombre).convert("RGB")
        im.save(MAT / f"dic-{par}.jpg", quality=95)
        print(par, im.size)


if __name__ == "__main__":
    recortes()
    lee_esto()
    teclado()
    aviones()
    propias()
