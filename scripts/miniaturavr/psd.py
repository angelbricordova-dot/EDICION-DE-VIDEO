"""Miniatura VR (cliente nuevo, 1-dic): PSD editable con capas a partir de la captura del juego.

Estilo de las referencias (canal de VR, Blade and Sorcery / Haymaker…): captura en primera persona, colores muy
saturados y contrastados, cielo azul limpio, luz de impacto y destellos, brillo en el arma, viñeta suave, detalle
nítido. Cada retoque va en su propia capa con su modo de fusión para poder tocarlo en Photoshop.

    PYTHONPATH=<psd-tools> python3 scripts/miniaturavr/psd.py public/miniaturavr/captura.png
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


def rgba(a, alfa=None):
    a = np.clip(a, 0, 255).astype(np.uint8)
    if alfa is None:
        alfa = np.full(a.shape[:2], 255, np.uint8)
    return Image.fromarray(np.dstack([a, np.clip(alfa, 0, 255).astype(np.uint8)]), "RGBA")


def main():
    base = Image.open(sys.argv[1]).convert("RGB")
    W, H = base.size
    b = np.asarray(base).astype(np.float32)
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    capas = []  # (nombre, imagen RGBA, modo, opacidad 0-255)

    # 1) color: más saturación y contraste (como pixel aparte, por si quieren bajarle la opacidad)
    g = b / 255
    lum = g.mean(2, keepdims=True)
    sat = np.clip(lum + (g - lum) * 1.35, 0, 1)
    con = np.clip((sat - 0.5) * 1.15 + 0.5, 0, 1)
    capas.append(("Color: saturación y contraste", rgba(con * 255), BlendMode.NORMAL, 200))

    # 2) cielo: azul limpio de las referencias en lugar del cielo beige (máscara por color + altura, suavizada)
    # cielo = tono claro poco saturado (r−b < 100, luminoso) conectado con la esquina de arriba (relleno por inundación)
    from PIL import ImageDraw as _D
    cand = ((b[..., 0] - b[..., 2]) < 100) & (b.mean(2) > 150) & (ys < 760)
    bin_ = Image.fromarray((cand * 255).astype(np.uint8)).copy()
    _D.floodfill(bin_, (100, 50), 128)
    m = (np.asarray(bin_) == 128).astype(np.float32) * 255
    m = np.asarray(Image.fromarray(m.astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(4))).astype(np.float32)
    t = (ys / 700)[..., None]
    arriba, horiz = np.array([38, 110, 210], np.float32), np.array([150, 205, 245], np.float32)
    cielo = arriba * (1 - t) + horiz * t
    # nubes suaves
    ruido = np.asarray(Image.effect_noise((W // 8, H // 8), 60).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(14))).astype(np.float32)
    nubes = np.clip((ruido - 140) / 50, 0, 1)[..., None] * np.clip((ys - 80) / 300, 0, 1)[..., None]
    cielo = cielo * (1 - 0.55 * nubes) + 255 * 0.55 * nubes
    capas.append(("Cielo azul", rgba(cielo, m), BlendMode.NORMAL, 255))

    # 3) brillo de la katana (línea de la hoja, de la empuñadura al cuello) en Trama
    p0, p1 = np.array([760, 600]), np.array([1180, 655])
    v = p1 - p0
    tt = np.clip(((xs - p0[0]) * v[0] + (ys - p0[1]) * v[1]) / (v @ v), 0, 1)
    dist = np.hypot(xs - (p0[0] + tt * v[0]), ys - (p0[1] + tt * v[1]))
    brillo = np.exp(-(dist / 22) ** 2)[..., None] * np.array([255, 170, 120], np.float32)
    capas.append(("Brillo de la katana", rgba(brillo), BlendMode.SCREEN, 230))

    # 4) luz de impacto en el cuello: destello radial + rayos
    cx, cy = 1170, 650
    r = np.hypot(xs - cx, ys - cy)
    ang = np.arctan2(ys - cy, xs - cx)
    rayos = (0.5 + 0.5 * np.cos(ang * 14)) ** 6 * np.exp(-r / 260)
    destello = np.exp(-(r / 90) ** 2) + 0.55 * rayos
    luz = np.clip(destello, 0, 1)[..., None] * np.array([255, 220, 160], np.float32)
    capas.append(("Luz de impacto", rgba(luz), BlendMode.SCREEN, 235))

    # 5) chispas
    rng = np.random.default_rng(4)
    chispas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    from PIL import ImageDraw
    dr = ImageDraw.Draw(chispas)
    for _ in range(34):
        a = rng.uniform(-np.pi * 0.35, np.pi * 0.55)  # hacia la derecha y abajo: la cara queda libre
        l0, l1 = rng.uniform(50, 110), rng.uniform(130, 300)
        w = int(rng.integers(2, 5))
        dr.line([(cx + l0 * np.cos(a), cy + l0 * np.sin(a)), (cx + l1 * np.cos(a), cy + l1 * np.sin(a))], fill=(255, 210, 120, 255), width=w)
    chispas = Image.alpha_composite(chispas.filter(ImageFilter.GaussianBlur(3)), chispas)
    capas.append(("Chispas", chispas, BlendMode.SCREEN, 200))

    # 6) borde de luz (rim light) en la cabeza del enemigo
    cab = np.exp(-(((xs - 1075) / 150) ** 2 + ((ys - 470) / 170) ** 2))
    rim = cab[..., None] * np.array([255, 180, 90], np.float32) * 0.8
    capas.append(("Luz cálida en la cara", rgba(rim), BlendMode.SCREEN, 180))

    # 7) detalle: paso alto en Superponer
    gris = np.asarray(base.convert("L")).astype(np.float32)
    suave = np.asarray(base.convert("L").filter(ImageFilter.GaussianBlur(3))).astype(np.float32)
    hp = np.clip(128 + (gris - suave) * 2.2, 0, 255)
    capas.append(("Nitidez (paso alto)", rgba(np.dstack([hp] * 3)), BlendMode.OVERLAY, 170))

    # 8) viñeta en Multiplicar
    vr = np.hypot((xs - W / 2) / (W / 2), (ys - H / 2) / (H / 2))
    vin = np.clip(1 - 0.55 * np.clip(vr - 0.6, 0, 1) ** 1.4, 0, 1)[..., None] * 255
    capas.append(("Viñeta", rgba(np.repeat(vin, 3, 2)), BlendMode.MULTIPLY, 255))

    # PSD
    psd = PSDImage.new("RGB", (W, H))
    fondo = PixelLayer.frompil(base.convert("RGBA"), psd, "Captura original")
    psd.append(fondo)
    for nombre, im, modo, op in capas:
        ly = PixelLayer.frompil(im, psd, nombre)
        ly.blend_mode = modo
        ly.opacity = op
        psd.append(ly)
    OUT.mkdir(parents=True, exist_ok=True)
    psd.save(OUT / "miniatura-vr.psd")

    # vista previa (composición propia con los mismos modos)
    def mezclar(fondo, im, modo, op):
        a = np.asarray(im).astype(np.float32) / 255
        c, al = a[..., :3], a[..., 3:] * (op / 255)
        f = fondo
        if modo == BlendMode.SCREEN:
            r = 1 - (1 - f) * (1 - c)
        elif modo == BlendMode.MULTIPLY:
            r = f * c
        elif modo == BlendMode.OVERLAY:
            r = np.where(f < 0.5, 2 * f * c, 1 - 2 * (1 - f) * (1 - c))
        else:
            r = c
        return f * (1 - al) + r * al
    comp = b / 255
    for nombre, im, modo, op in capas:
        comp = mezclar(comp, im, modo, op)
    prev = Image.fromarray((np.clip(comp, 0, 1) * 255).astype(np.uint8))
    prev.save(OUT / "enviar/miniatura-vr-1920.jpg", quality=95)
    prev.resize((1280, 720), Image.LANCZOS).save(OUT / "enviar/miniatura-vr-1280.jpg", quality=95)
    print("PSD con", len(capas) + 1, "capas →", OUT / "miniatura-vr.psd")


if __name__ == "__main__":
    main()
