"""Miniatura VR · BONELAB, versión final (3-dic): la imagen que Gemini sacó de `PARA-GEMINI-bonelab.jpg`.

Gemini la entrega en 1376×768: se lleva a 1920×1080 (Lanczos) y se le da el acabado en capas para Photoshop
(nitidez de paso alto, luz suave en la cara de Doppel, viñeta). PSD + JPG 1920 y 1280.

    PYTHONPATH=<psd-tools> python3 scripts/miniaturavr/bonelab_final.py public/miniaturavr/bonelab-gemini-final.jpg
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from psd_tools import PSDImage
from psd_tools.api.layers import PixelLayer
from psd_tools.constants import BlendMode

RAIZ = Path(__file__).resolve().parents[2]
OUT = RAIZ / "out/miniaturavr/enviar"
W, H = 1920, 1080
CARA = (985, 440)  # centro de la cara de Doppel en 1920×1080


def rgba(a, alfa=None):
    a = np.clip(a, 0, 255).astype(np.uint8)
    if alfa is None:
        alfa = np.full(a.shape[:2], 255, np.uint8)
    return Image.fromarray(np.dstack([a, np.clip(alfa, 0, 255).astype(np.uint8)]), "RGBA")


def mezclar(f, im, modo, op):
    a = np.asarray(im).astype(np.float32) / 255
    c, al = a[..., :3], a[..., 3:] * (op / 255)
    if modo == BlendMode.MULTIPLY:
        r = f * c
    elif modo == BlendMode.OVERLAY:
        r = np.where(f < 0.5, 2 * f * c, 1 - 2 * (1 - f) * (1 - c))
    elif modo == BlendMode.SOFT_LIGHT:
        r = np.where(c < 0.5, f - (1 - 2 * c) * f * (1 - f), f + (2 * c - 1) * (np.sqrt(f) - f))
    else:
        r = c
    return f * (1 - al) + r * al


def main():
    src = Image.open(sys.argv[1]).convert("RGB")
    esc = max(W / src.width, H / src.height)
    base = src.resize((round(src.width * esc), round(src.height * esc)), Image.LANCZOS)
    x, y = (base.width - W) // 2, (base.height - H) // 2
    base = base.crop((x, y, x + W, y + H))
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    capas = []

    gris = np.asarray(base.convert("L")).astype(np.float32)
    suave = np.asarray(base.convert("L").filter(ImageFilter.GaussianBlur(2.2))).astype(np.float32)
    capas.append(("Nitidez (paso alto)", rgba(np.dstack([np.clip(128 + (gris - suave) * 1.8, 0, 255)] * 3)), BlendMode.OVERLAY, 110))

    rc = np.hypot((xs - CARA[0]) / 170, (ys - CARA[1]) / 200)
    luz = np.exp(-rc ** 2 * 1.6)[..., None] * np.array([255, 228, 195], np.float32)
    capas.append(("Luz en la cara", rgba(luz), BlendMode.SOFT_LIGHT, 70))

    vr = np.hypot((xs - W / 2) / (W / 2), (ys - H * 0.45) / (H / 2))
    vin = np.clip(1 - 0.35 * np.clip(vr - 0.75, 0, 1) ** 1.3, 0, 1)[..., None] * 255
    capas.append(("Viñeta", rgba(np.repeat(vin, 3, 2)), BlendMode.MULTIPLY, 255))

    psd = PSDImage.new("RGB", (W, H))
    psd.append(PixelLayer.frompil(base.convert("RGBA"), psd, "Imagen Gemini (final)"))
    for nombre, im, modo, op in capas:
        ly = PixelLayer.frompil(im, psd, nombre)
        ly.blend_mode = modo
        ly.opacity = op
        psd.append(ly)
    OUT.mkdir(parents=True, exist_ok=True)
    psd.save(OUT / "miniatura-bonelab-final.psd")
    comp = np.asarray(base).astype(np.float32) / 255
    for _, im, modo, op in capas:
        comp = mezclar(comp, im, modo, op)
    prev = Image.fromarray((np.clip(comp, 0, 1) * 255).astype(np.uint8))
    prev.save(OUT / "miniatura-bonelab-final-1920.jpg", quality=95)
    prev.resize((1280, 720), Image.LANCZOS).save(OUT / "miniatura-bonelab-final-1280.jpg", quality=95)
    print("PSD con", len(capas) + 1, "capas →", OUT / "miniatura-bonelab-final.psd")


if __name__ == "__main__":
    main()
