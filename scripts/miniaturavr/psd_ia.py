"""Miniatura VR · PSD final a partir de la imagen retocada con IA (1-dic).

La imagen de la IA ya trae cielo azul, chispas y piel realista; encima van retoques suaves y editables:
color (vibrance y contraste), brillo de la hoja, destello en el impacto, luz en la cara, nitidez y viñeta.
La captura original va como capa oculta de referencia.

    PYTHONPATH=<psd-tools> python3 scripts/miniaturavr/psd_ia.py public/miniaturavr/ia.jpg public/miniaturavr/captura.png
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from psd_tools import PSDImage
from psd_tools.api.layers import PixelLayer
from psd_tools.constants import BlendMode

RAIZ = Path(__file__).resolve().parents[2]
OUT = RAIZ / "out/miniaturavr"
W, H = 1920, 1080


def a_169(im):
    esc = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))


def rgba(a, alfa=None):
    a = np.clip(a, 0, 255).astype(np.uint8)
    if alfa is None:
        alfa = np.full(a.shape[:2], 255, np.uint8)
    return Image.fromarray(np.dstack([a, np.clip(alfa, 0, 255).astype(np.uint8)]), "RGBA")


def main():
    base = a_169(Image.open(sys.argv[1]).convert("RGB"))
    orig = a_169(Image.open(sys.argv[2]).convert("RGB"))
    b = np.asarray(base).astype(np.float32)
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    capas = []
    g = b / 255
    lum = g.mean(2, keepdims=True)
    sat = np.clip(lum + (g - lum) * 1.12, 0, 1)
    con = np.clip((sat - 0.5) * 1.08 + 0.5, 0, 1)
    capas.append(("Color: viveza y contraste", rgba(con * 255), BlendMode.NORMAL, 255))
    # hoja de la katana: de la guarda (~840,575) al cuello (~1240,660) en 1920×1080
    p0, p1 = np.array([850, 590]), np.array([1250, 675])
    v = p1 - p0
    tt = np.clip(((xs - p0[0]) * v[0] + (ys - p0[1]) * v[1]) / (v @ v), 0, 1)
    dist = np.hypot(xs - (p0[0] + tt * v[0]), ys - (p0[1] + tt * v[1]))
    capas.append(("Brillo de la hoja", rgba(np.exp(-(dist / 16) ** 2)[..., None] * np.array([255, 245, 225], np.float32)), BlendMode.SCREEN, 150))
    cx, cy = 1235, 640
    r = np.hypot(xs - cx, ys - cy)
    capas.append(("Destello del impacto", rgba(np.clip(np.exp(-(r / 110) ** 2) * 0.9, 0, 1)[..., None] * np.array([255, 205, 130], np.float32)), BlendMode.SCREEN, 200))
    cab = np.exp(-(((xs - 1070) / 170) ** 2 + ((ys - 470) / 190) ** 2))
    capas.append(("Luz cálida en la cara", rgba(cab[..., None] * np.array([255, 190, 120], np.float32) * 0.55), BlendMode.SCREEN, 170))
    gris = np.asarray(base.convert("L")).astype(np.float32)
    suave = np.asarray(base.convert("L").filter(ImageFilter.GaussianBlur(2.5))).astype(np.float32)
    hp = np.clip(128 + (gris - suave) * 1.8, 0, 255)
    capas.append(("Nitidez (paso alto)", rgba(np.dstack([hp] * 3)), BlendMode.OVERLAY, 140))
    vr = np.hypot((xs - W / 2) / (W / 2), (ys - H / 2) / (H / 2))
    vin = np.clip(1 - 0.5 * np.clip(vr - 0.65, 0, 1) ** 1.4, 0, 1)[..., None] * 255
    capas.append(("Viñeta", rgba(np.repeat(vin, 3, 2)), BlendMode.MULTIPLY, 255))

    psd = PSDImage.new("RGB", (W, H))
    ref = PixelLayer.frompil(orig.convert("RGBA"), psd, "Captura original (referencia)")
    ref.visible = False
    psd.append(ref)
    psd.append(PixelLayer.frompil(base.convert("RGBA"), psd, "Imagen IA (base)"))
    for nombre, im, modo, op in capas:
        ly = PixelLayer.frompil(im, psd, nombre)
        ly.blend_mode = modo
        ly.opacity = op
        psd.append(ly)
    psd.save(OUT / "enviar/miniatura-vr-final.psd")

    def mezclar(f, im, modo, op):
        a = np.asarray(im).astype(np.float32) / 255
        c, al = a[..., :3], a[..., 3:] * (op / 255)
        if modo == BlendMode.SCREEN:
            r_ = 1 - (1 - f) * (1 - c)
        elif modo == BlendMode.MULTIPLY:
            r_ = f * c
        elif modo == BlendMode.OVERLAY:
            r_ = np.where(f < 0.5, 2 * f * c, 1 - 2 * (1 - f) * (1 - c))
        else:
            r_ = c
        return f * (1 - al) + r_ * al
    comp = b / 255
    for _, im, modo, op in capas:
        comp = mezclar(comp, im, modo, op)
    prev = Image.fromarray((np.clip(comp, 0, 1) * 255).astype(np.uint8))
    prev.save(OUT / "enviar/miniatura-vr-final-1920.jpg", quality=95)
    prev.resize((1280, 720), Image.LANCZOS).save(OUT / "enviar/miniatura-vr-final-1280.jpg", quality=95)
    print("listo")


if __name__ == "__main__":
    main()
