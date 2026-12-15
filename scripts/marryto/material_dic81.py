"""Marryto diciembre 81–94 (15-dic): imágenes de los Shorts (miniatura vertical de YouTube, recortada sin su título).

    python3 scripts/marryto/material_dic81.py && python3 scripts/marryto/diciembre81.py
"""
import shutil
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = Path(__file__).resolve().parents[2]
PUB = RAIZ / "public/marryto"
MAT = PUB / "material"

# caja en coordenadas de la miniatura llevada a 1080 de ancho
RECORTES = {
    "81-82": ("IQ0F3rRvPbg", (135, 55, 945, 650)),   # árbol de futbolistas (sin "Toca 2 veces en el más listo")
    "83-84": ("EyMAYXDRbLg", (106, 106, 973, 575)),  # gatitos en el sofá
    "85-86": ("4V0KKAuapfQ", (111, 77, 969, 714)),   # Lamine Yamal con el cartel de 6
    "89-90": ("0FAH60goB4A", (120, 77, 960, 525)),    # TE AMO con palmeras
    "91-92": ("rZJ1THPLevU", (140, 52, 940, 580)),    # ¿Puedes encontrar el ERROR?
}


def recortes():
    for par, (vid, caja) in RECORTES.items():
        im = Image.open(PUB / "shorts" / f"{vid}-oardefault.jpg").convert("RGB")
        im = im.resize((1080, round(im.height * 1080 / im.width)), Image.LANCZOS).crop(caja)
        if im.width < 1000:
            im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS)
        im.save(MAT / f"dic-{par}.jpg", quality=95)
        print(par, im.size)


def dinero():
    """87-88: el mismo cartel "Responde sin usar" que 77-78."""
    shutil.copy(MAT / "dic-77-78.jpg", MAT / "dic-87-88.jpg")
    print("87-88 (= 77-78)")


def triangulos():
    """93-94: "¿Cuántos triángulos hay?" redibujado en HD (la miniatura es de 430 px): =1, =5, =?"""
    E = 2  # supermuestreo
    W, H = 1000 * E, 1000 * E
    im = Image.new("RGB", (W, H), (255, 255, 255))
    rng = np.random.default_rng(7)

    def cuero(w, h):
        """textura marrón con grano y brillo arriba a la izquierda"""
        yy, xx = np.mgrid[0:h, 0:w]
        luz = 1.0 - 0.35 * (xx / w + yy / h) / 2
        grano = rng.normal(0, 1, (h // 3 + 1, w // 3 + 1))
        grano = np.array(Image.fromarray(((grano + 3) * 40).clip(0, 255).astype(np.uint8)).resize((w, h), Image.BILINEAR)) / 255 - 0.5
        base = np.array([176, 82, 40], float)
        rgb = base[None, None, :] * (luz[..., None] + 0.12 * grano[..., None])
        return Image.fromarray(rgb.clip(0, 255).astype(np.uint8))

    def triangulo(cx, top, lado, filas):
        h = lado * 3 ** 0.5 / 2
        x0, y0 = cx - lado / 2, top
        borde = 0.05 * lado
        # sombra
        sombra = Image.new("L", (W, H), 0)
        ImageDraw.Draw(sombra).polygon([(cx, top + 10 * E), (x0 + lado + 6 * E, top + h + 14 * E), (x0 - 6 * E, top + h + 14 * E)], fill=110)
        im.paste((90, 60, 40), (0, 0), sombra.filter(ImageFilter.GaussianBlur(10 * E)))
        # contorno oscuro (marco)
        m = Image.new("L", (W, H), 0)
        dm = ImageDraw.Draw(m)
        dm.polygon([(cx, top - borde * 1.6), (x0 + lado + borde * 1.4, top + h + borde * 0.8), (x0 - borde * 1.4, top + h + borde * 0.8)], fill=255)
        im.paste((84, 30, 12), (0, 0), m)
        # piezas pequeñas
        tex = cuero(W, H)
        piezas = Image.new("L", (W, H), 0)
        dp = ImageDraw.Draw(piezas)
        s = lado / filas
        hs = s * 3 ** 0.5 / 2
        g = 0.045 * lado / filas * 2.2  # surco
        def enc(pts):
            ccx = sum(p[0] for p in pts) / 3; ccy = sum(p[1] for p in pts) / 3
            return [(ccx + (px - ccx) * (1 - g / s * 2.2), ccy + (py - ccy) * (1 - g / s * 2.2)) for px, py in pts]
        for r in range(filas):
            yt = top + r * hs
            for k in range(r + 1):  # hacia arriba
                xa = cx - r * s / 2 + k * s
                dp.polygon(enc([(xa, yt), (xa + s / 2, yt + hs), (xa - s / 2, yt + hs)]), fill=255)
            for k in range(r):  # hacia abajo
                xa = cx - (r - 1) * s / 2 + k * s
                dp.polygon(enc([(xa - s / 2, yt), (xa + s / 2, yt), (xa, yt + hs)]), fill=255)
        im.paste(tex, (0, 0), piezas)
        # brillo de borde en cada pieza
        brillo = piezas.filter(ImageFilter.GaussianBlur(3 * E))
        arr = np.array(piezas, float) - np.array(brillo, float)
        hl = Image.fromarray((arr.clip(0, 255) * 0.7).astype(np.uint8))
        im.paste((236, 150, 100), (0, 0), hl)
        return h

    def igual(txt, x, yc):
        f = ImageFont.truetype(str(PUB / "fuentes" / "baloo800.ttf"), 110 * E)
        d = ImageDraw.Draw(im)
        d.text((x + 4 * E, yc + 6 * E), txt, font=f, fill=(120, 90, 70), anchor="lm")
        d.text((x, yc), txt, font=f, fill=(158, 62, 22), anchor="lm", stroke_width=3 * E, stroke_fill=(84, 30, 12))

    d = ImageDraw.Draw(im)
    ft = ImageFont.truetype(str(PUB / "fuentes" / "fredoka700.ttf"), 76 * E)
    d.text((W // 2, 70 * E), "¿Cuántos triángulos hay?", font=ft, fill=(20, 20, 20), anchor="mm")
    cx = 430 * E
    h1 = triangulo(cx, 150 * E, 170 * E, 1)
    igual("=1", 600 * E, 150 * E + h1 * 0.62)
    h2 = triangulo(cx, 350 * E, 220 * E, 2)
    igual("=5", 610 * E, 350 * E + h2 * 0.62)
    h3 = triangulo(cx, 612 * E, 375 * E, 4)
    igual("=?", 680 * E, 612 * E + h3 * 0.62)
    im = im.resize((1000, 1000), Image.LANCZOS)
    im.save(MAT / "dic-93-94.jpg", quality=95)
    print("93-94", im.size)


if __name__ == "__main__":
    recortes()
    dinero()
    triangulos()
