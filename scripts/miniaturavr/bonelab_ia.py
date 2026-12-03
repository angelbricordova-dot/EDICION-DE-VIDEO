"""Miniatura VR · BONELAB, versión con IA (3-dic).

Gemini re-renderizó la captura con el acabado que pide el cliente (3D limpio, brillante, manos estilizadas), pero
la sacó al exterior con cielo azul. Alejandro: "no se ve como la imagen original… en la original están como en una
nave espacial y se ve humo rojo al fondo". Aquí se le devuelve el fondo del juego: el cielo azul de Gemini se cambia
por el de la captura (nebulosa roja, estrellas, luces), se repone el cartel "BONEL" y la neblina rosada.
PSD por capas (base IA, cielo de la captura, limpieza de bordes, letrero 06 MODS, cartel, neblina, color, nitidez, viñeta; la captura oculta).

    PYTHONPATH=<psd-tools> python3 scripts/miniaturavr/bonelab_ia.py public/miniaturavr/bonelab-ia.jpg public/miniaturavr/bonelab-captura.png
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


def a_169(im):
    esc = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))


def rgba(a, alfa):
    return Image.fromarray(np.dstack([np.clip(a, 0, 255).astype(np.uint8), np.clip(alfa, 0, 255).astype(np.uint8)]), "RGBA")


def mascara_cielo(ia):
    """Cielo azul y nubes de Gemini: color + conectado al borde de arriba/lados, más los huecos azules sueltos."""
    s = np.asarray(ia.resize((W // 2, H // 2))).astype(np.float32)
    r, b = s[..., 0], s[..., 2]
    ys, xs = np.mgrid[0:H // 2, 0:W // 2]
    cand = (((b > r + 35) & (b > 120)) | ((s.min(2) > 185) & (b >= r - 8))) & (ys < 320)
    cur = np.zeros_like(cand)
    cur[:3] = True
    cur[:300, :3] = True
    cur[:300, -3:] = True
    cur &= cand
    for _ in range(800):  # crecer dentro de los candidatos (relleno)
        d = cur.copy()
        d[1:] |= cur[:-1]; d[:-1] |= cur[1:]; d[:, 1:] |= cur[:, :-1]; d[:, :-1] |= cur[:, 1:]
        n = d & cand
        if (n == cur).all():
            break
        cur = n
    cur[:, 345:690] = False  # el edificio del centro no entra en el relleno (es gris claro como las nubes)
    suelto = (b > r + 40) & (b > 150) & (ys < 290)  # azul que queda entre barandas, ventanas y junto al edificio
    cur |= suelto
    m = Image.fromarray((cur * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3))
    return np.asarray(m.resize((W, H), Image.BILINEAR).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.5))).astype(np.float32)


def mezclar(f, im, modo, op):
    a = np.asarray(im).astype(np.float32) / 255
    c, al = a[..., :3], a[..., 3:] * (op / 255)
    if modo == BlendMode.SCREEN:
        r = 1 - (1 - f) * (1 - c)
    elif modo == BlendMode.MULTIPLY:
        r = f * c
    elif modo == BlendMode.OVERLAY:
        r = np.where(f < 0.5, 2 * f * c, 1 - 2 * (1 - f) * (1 - c))
    else:
        r = c
    return f * (1 - al) + r * al


def main():
    ia = a_169(Image.open(sys.argv[1]).convert("RGB"))
    og = Image.open(sys.argv[2]).convert("RGB").resize((W, H), Image.LANCZOS)
    b = np.asarray(ia).astype(np.float32)
    o = np.asarray(og).astype(np.float32) / 255
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    capas = []

    # 1) cielo de la captura (nebulosa roja, estrellas, focos) con el mismo acabado vivo que la IA
    lum = o.mean(2, keepdims=True)
    viva = np.clip((lum + (o - lum) * 1.5 - 0.5) * 1.25 + 0.5, 0, 1) * 255
    capas.append(("Cielo del juego (nebulosa)", rgba(viva, mascara_cielo(ia)), BlendMode.NORMAL, 255))

    # 1b) limpieza de bordes: el halo azul que dejó el cielo de Gemini alrededor de la tubería, muros y edificio
    mc = mascara_cielo(ia) / 255
    duro = Image.fromarray(((mc > 0.5) * 255).astype(np.uint8))
    banda = np.asarray(duro.filter(ImageFilter.MaxFilter(15))).astype(np.float32) / 255 * (1 - mc)
    # el halo (azul/turquesa de Gemini junto al cielo) se rellena con los colores vecinos (convolución normalizada)
    halo = banda * (b[..., 2] > b[..., 0] + 8)
    c1 = b * (1 - mc[..., None]) + viva * mc[..., None]
    def borrosa(x, r=4):  # caja ×3 ≈ gaussiana, en float (PIL no desenfoca modo F)
        for eje in (0, 1):
            for _ in range(3):
                c = np.cumsum(np.pad(x, [(r + 1, r) if e == eje else (0, 0) for e in range(x.ndim)], mode="edge"), axis=eje)
                x = (np.take(c, range(2 * r + 1, c.shape[eje]), axis=eje) - np.take(c, range(0, c.shape[eje] - 2 * r - 1), axis=eje)) / (2 * r + 1)
        return x
    peso = 1 - halo
    limpio = borrosa(c1 * peso[..., None]) / np.maximum(borrosa(peso), 1e-3)[..., None]
    alfa_l = np.asarray(Image.fromarray((halo * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1))).astype(np.float32)
    capas.append(("Limpieza de bordes (halo azul)", rgba(limpio, alfa_l), BlendMode.NORMAL, 255))

    # 1c) letrero "06 MODS" de la pared izquierda (Gemini lo borró): se toman las letras oscuras de la captura
    x0, y0, x1, y1 = 205, 352, 330, 528
    trozo = o[y0:y1, x0:x1].mean(2) * 255
    fondo_l = np.asarray(Image.fromarray(trozo.astype(np.uint8)).filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(4))).astype(np.float32)
    letra = np.clip((fondo_l - trozo - 15) / 55, 0, 1)
    letra[:, 112:] = 0  # sin la barra de luz vertical
    alfa_m = np.zeros((H, W), np.float32)
    dx = -4  # la pared de Gemini está 4 px a la izquierda
    alfa_m[y0:y1, x0 + dx:x1 + dx] = letra * 255
    alfa_m = np.asarray(Image.fromarray(alfa_m.astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32)
    tinta = np.zeros((H, W, 3), np.float32) + np.array([38, 38, 46])
    capas.append(("Letrero 06 MODS", rgba(tinta, alfa_m), BlendMode.NORMAL, 245))

    # 2) cartel "BONEL" encima del edificio, como en la captura
    cart = np.zeros((H, W), np.float32)
    cart[0:95, 690:1060] = 255
    cart = np.asarray(Image.fromarray(cart.astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))).astype(np.float32)
    capas.append(("Cartel BONELAB", rgba(viva, cart), BlendMode.NORMAL, 255))

    # 3) neblina rosada al fondo (horizonte), como la luz del lobby
    nb = np.exp(-((ys - 470) / 170) ** 2) * (0.55 + 0.45 * np.cos(np.pi * (xs - W / 2) / W) ** 0) * np.clip(np.abs(xs - 980) / 500, 0.25, 1)
    capas.append(("Neblina rosada", rgba(np.zeros((H, W, 3)) + np.array([255, 120, 150]), nb * 255), BlendMode.SCREEN, 90))

    # 4) color: un poco más de contraste para que todo case
    comp = b / 255
    for _, im, modo, op in capas:
        comp = mezclar(comp, im, modo, op)
    l2 = comp.mean(2, keepdims=True)
    col = np.clip((l2 + (comp - l2) * 1.08 - 0.5) * 1.06 + 0.5, 0, 1) * 255
    capas.append(("Color (contraste)", rgba(col, np.full((H, W), 255)), BlendMode.NORMAL, 255))

    # 5) nitidez y viñeta
    gris = np.asarray(ia.convert("L")).astype(np.float32)
    suave = np.asarray(ia.convert("L").filter(ImageFilter.GaussianBlur(3))).astype(np.float32)
    hp = np.clip(128 + (gris - suave) * 2.0, 0, 255)
    capas.append(("Nitidez (paso alto)", rgba(np.dstack([hp] * 3), np.full((H, W), 255)), BlendMode.OVERLAY, 90))
    vr = np.hypot((xs - W / 2) / (W / 2), (ys - H * 0.45) / (H / 2))
    vin = np.clip(1 - 0.4 * np.clip(vr - 0.7, 0, 1) ** 1.3, 0, 1)[..., None] * 255
    capas.append(("Viñeta", rgba(np.repeat(vin, 3, 2), np.full((H, W), 255)), BlendMode.MULTIPLY, 255))

    psd = PSDImage.new("RGB", (W, H))
    ref = PixelLayer.frompil(og.convert("RGBA"), psd, "Captura original (referencia)")
    ref.visible = False
    psd.append(ref)
    psd.append(PixelLayer.frompil(ia.convert("RGBA"), psd, "Imagen IA (Gemini)"))
    for nombre, im, modo, op in capas:
        ly = PixelLayer.frompil(im, psd, nombre)
        ly.blend_mode = modo
        ly.opacity = op
        psd.append(ly)
    OUT.mkdir(parents=True, exist_ok=True)
    psd.save(OUT / "miniatura-bonelab-ia.psd")
    comp = b / 255
    for _, im, modo, op in capas:
        comp = mezclar(comp, im, modo, op)
    prev = Image.fromarray((np.clip(comp, 0, 1) * 255).astype(np.uint8))
    prev.save(OUT / "miniatura-bonelab-ia-1920.jpg", quality=95)
    prev.resize((1280, 720), Image.LANCZOS).save(OUT / "miniatura-bonelab-ia-1280.jpg", quality=95)
    print("PSD con", len(capas) + 2, "capas →", OUT / "miniatura-bonelab-ia.psd")


if __name__ == "__main__":
    main()
