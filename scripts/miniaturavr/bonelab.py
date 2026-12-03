"""Miniatura VR · BONELAB con el compañero IA "Doppel" (3-dic): PSD por capas a partir de la captura.

Video: "¿Puedo pasarme la campaña de BONELAB con un compañero con IA malísimo?". La captura ya cuenta el chiste:
Doppel con cara de nada, la mano del jugador en su pecho y la pistola en la otra. El retoque sigue el estilo del
canal (captura en primera persona, colores saturados, contraste alto, luz que separa al personaje, brillo en el arma,
viñeta, detalle nítido, sin texto). Cada retoque en su capa con su modo de fusión, para tocarlo en Photoshop.

    PYTHONPATH=<psd-tools> python3 scripts/miniaturavr/bonelab.py public/miniaturavr/bonelab-captura.png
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
CARA = (1000, 330)  # centro de la cara de Doppel en la captura 1920×1080


def rgba(a, alfa=None):
    a = np.clip(a, 0, 255).astype(np.uint8)
    if alfa is None:
        alfa = np.full(a.shape[:2], 255, np.uint8)
    return Image.fromarray(np.dstack([a, np.clip(alfa, 0, 255).astype(np.uint8)]), "RGBA")


def mezclar(f, im, modo, op):
    a = np.asarray(im).astype(np.float32) / 255
    c, al = a[..., :3], a[..., 3:] * (op / 255)
    if modo == BlendMode.SCREEN:
        r = 1 - (1 - f) * (1 - c)
    elif modo == BlendMode.MULTIPLY:
        r = f * c
    elif modo == BlendMode.OVERLAY:
        r = np.where(f < 0.5, 2 * f * c, 1 - 2 * (1 - f) * (1 - c))
    elif modo == BlendMode.SOFT_LIGHT:
        r = np.where(c < 0.5, f - (1 - 2 * c) * f * (1 - f), f + (2 * c - 1) * (np.sqrt(f) - f))
    else:
        r = c
    return f * (1 - al) + r * al


def main():
    base = Image.open(sys.argv[1]).convert("RGB")
    W, H = base.size
    b = np.asarray(base).astype(np.float32)
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    capas = []  # (nombre, RGBA, modo, opacidad 0-255)

    # 1) color: la captura sale lavada (niebla blanca del lobby) → más saturación, contraste y negros más firmes
    g = b / 255
    lum = g.mean(2, keepdims=True)
    sat = np.clip(lum + (g - lum) * 1.22, 0, 1)
    con = np.clip((sat - 0.5) * 1.12 + 0.5, 0, 1)
    capas.append(("Color: saturación y contraste", rgba(con * 255), BlendMode.NORMAL, 255))

    # 2) cielo: la nebulosa naranja y el azul del fondo más vivos (solo la franja de arriba, fuera de Doppel)
    arriba = np.clip(1 - ys / 560, 0, 1) ** 1.3
    lejos = np.clip(np.hypot((xs - CARA[0]) / 260, (ys - CARA[1] - 120) / 380) - 0.9, 0, 1)
    m = arriba * lejos
    tinte = np.array([255, 120, 70], np.float32) * (1 - xs[..., None] / W) + np.array([60, 140, 255], np.float32) * (xs[..., None] / W)
    capas.append(("Cielo más vivo", rgba(tinte, m * 255), BlendMode.SOFT_LIGHT, 150))

    # 3) contraluz azul detrás de la cabeza: separa a Doppel del fondo gris
    r = np.hypot((xs - CARA[0]) / 330, (ys - CARA[1] + 20) / 300)
    halo = np.exp(-r ** 2 * 2.2)[..., None] * np.array([90, 170, 255], np.float32)
    capas.append(("Contraluz azul", rgba(halo), BlendMode.SCREEN, 90))

    # 4) luz en la cara: su "cara de nada" es el chiste, que se lea bien
    rc = np.hypot((xs - CARA[0]) / 150, (ys - CARA[1] - 20) / 180)
    luz = np.exp(-rc ** 2 * 1.6)[..., None] * np.array([255, 225, 190], np.float32)
    capas.append(("Luz en la cara", rgba(luz), BlendMode.SOFT_LIGHT, 110))

    # 5) brillo en la corredera de la pistola (línea del canto de arriba)
    p0, p1 = np.array([1240, 95]), np.array([1830, 600])
    v = p1 - p0
    tt = np.clip(((xs - p0[0]) * v[0] + (ys - p0[1]) * v[1]) / (v @ v), 0, 1)
    dist = np.hypot(xs - (p0[0] + tt * v[0]), ys - (p0[1] + tt * v[1]))
    brillo = (np.exp(-(dist / 14) ** 2) * (0.35 + 0.65 * np.sin(np.pi * tt) ** 2))[..., None] * np.array([200, 225, 255], np.float32)
    capas.append(("Brillo de la pistola", rgba(brillo), BlendMode.SCREEN, 200))

    # 6) detalle: paso alto en Superponer
    gris = np.asarray(base.convert("L")).astype(np.float32)
    suave = np.asarray(base.convert("L").filter(ImageFilter.GaussianBlur(3))).astype(np.float32)
    hp = np.clip(128 + (gris - suave) * 2.4, 0, 255)
    capas.append(("Nitidez (paso alto)", rgba(np.dstack([hp] * 3)), BlendMode.OVERLAY, 120))

    # 7) viñeta en Multiplicar, centrada un poco hacia Doppel
    vr = np.hypot((xs - (W / 2 + 40)) / (W / 2), (ys - H * 0.45) / (H / 2))
    vin = np.clip(1 - 0.4 * np.clip(vr - 0.7, 0, 1) ** 1.3, 0, 1)[..., None] * 255
    capas.append(("Viñeta", rgba(np.repeat(vin, 3, 2)), BlendMode.MULTIPLY, 255))

    psd = PSDImage.new("RGB", (W, H))
    psd.append(PixelLayer.frompil(base.convert("RGBA"), psd, "Captura original"))
    for nombre, im, modo, op in capas:
        ly = PixelLayer.frompil(im, psd, nombre)
        ly.blend_mode = modo
        ly.opacity = op
        psd.append(ly)
    (OUT / "enviar").mkdir(parents=True, exist_ok=True)
    psd.save(OUT / "enviar/miniatura-bonelab.psd")

    comp = b / 255
    for nombre, im, modo, op in capas:
        comp = mezclar(comp, im, modo, op)
    prev = Image.fromarray((np.clip(comp, 0, 1) * 255).astype(np.uint8))
    prev.save(OUT / "enviar/miniatura-bonelab-1920.jpg", quality=95)
    prev.resize((1280, 720), Image.LANCZOS).save(OUT / "enviar/miniatura-bonelab-1280.jpg", quality=95)
    print("PSD con", len(capas) + 1, "capas →", OUT / "enviar/miniatura-bonelab.psd")


if __name__ == "__main__":
    main()
