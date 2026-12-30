"""Enero 16 (30-dic): "Encuentra las 4 diferencias" con la ilustración de Gemini de Marryto (selfie en el espejo con
la del Milan; la v1 fotorrealista quedó en orig/ene-16-gemini-v1-foto.jpg). El título dice uno más → B lleva 3 cambios:
- funda del móvil verde → rosa;
- sin la estrella encima del escudo del Milan;
- anillo del dedo de la V plateado → dorado.
Como el Short: A y B lado a lado dentro de un marco azul claro con estrellitas.

    python3 scripts/marryto/diferencias_ene16.py   (→ material/ene-16.jpg)
"""
import math
import random
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

RAIZ = Path(__file__).resolve().parents[2]
MAT = RAIZ / "public/marryto/material"
RECORTE = (60, 95, 864, 1085)  # sin el marco del espejo de abajo ni el techo
CIELO, AZUL_OSC = (64, 196, 255), (25, 118, 210)


def cambios(im):
    # funda verde → rosa (las florecitas de otros colores se quedan)
    x0, y0, x1, y1 = 150, 355, 310, 650
    hsv = cv2.cvtColor(im[y0:y1, x0:x1], cv2.COLOR_BGR2HSV).astype(np.int16)
    m = (hsv[..., 0] >= 28) & (hsv[..., 0] <= 55) & (hsv[..., 1] > 70) & (hsv[..., 2] > 80)
    hsv[..., 0] = np.where(m, 165, hsv[..., 0])
    im[y0:y1, x0:x1] = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    # estrella: lo amarillo y su contorno oscuro → inpaint (NS respeta mejor el borde entre rayas)
    x0, y0, x1, y1 = 578, 796, 622, 840
    hsv = cv2.cvtColor(im[y0:y1, x0:x1], cv2.COLOR_BGR2HSV)
    oro = ((hsv[..., 0] >= 12) & (hsv[..., 0] <= 40) & (hsv[..., 1] > 50) & (hsv[..., 2] > 120)).astype(np.uint8) * 255
    oro = cv2.dilate(oro, np.ones((11, 11), np.uint8))
    m = np.zeros(im.shape[:2], np.uint8); m[y0:y1, x0:x1] = oro
    im[:] = cv2.inpaint(im, m, 6, cv2.INPAINT_NS)
    # anillo: plateado → dorado (borrarlo se comía el borde del dedo)
    x0, y0, x1, y1 = 660, 638, 710, 680
    hsv = cv2.cvtColor(im[y0:y1, x0:x1], cv2.COLOR_BGR2HSV).astype(np.int16)
    poli = np.zeros(hsv.shape[:2], np.uint8)
    cv2.fillPoly(poli, [np.array([[2, 21], [41, 4], [46, 26], [7, 39]])], 1)
    m = (poli > 0) & (hsv[..., 1] < 70) & (hsv[..., 2] > 70)
    hsv[..., 0] = np.where(m, 19, hsv[..., 0])
    hsv[..., 1] = np.where(m, 175, hsv[..., 1])
    hsv[..., 2] = np.where(m, np.clip(hsv[..., 2] * 1.15 + 15, 0, 255), hsv[..., 2])
    im[y0:y1, x0:x1] = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)


def estrella(d, cx, cy, r, color):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=color)


def lado_a_lado(a, b):
    """Marco azul claro redondeado con estrellitas; dentro A y B con borde azul oscuro (como el Short)."""
    w, h = a.size
    borde, hueco, linea, radio = 36, 14, 5, 18
    W, H = borde * 2 + w * 2 + hueco + linea * 4, borde * 2 + h + linea * 2
    lienzo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lienzo)
    d.rounded_rectangle((0, 0, W - 1, H - 1), 34, fill=CIELO)
    rnd = random.Random(16)
    for _ in range(400):  # estrellitas por el marco
        x, y = rnd.uniform(6, W - 6), rnd.uniform(6, H - 6)
        if borde - 4 < x < W - borde + 4 and borde - 4 < y < H - borde + 4 and not (W / 2 - hueco < x < W / 2 + hueco):
            continue
        estrella(d, x, y, rnd.uniform(6, 13), (255, 255, 255, rnd.choice((170, 220, 255))))
    for i, im in enumerate((a, b)):
        x = borde + i * (w + linea * 2 + hueco)
        d.rounded_rectangle((x, borde, x + w + linea * 2 - 1, borde + h + linea * 2 - 1), radio + linea, fill=AZUL_OSC)
        masc = Image.new("L", (w, h), 0)
        ImageDraw.Draw(masc).rounded_rectangle((0, 0, w - 1, h - 1), radio, fill=255)
        lienzo.paste(im, (x + linea, borde + linea), masc)
    return lienzo


def main():
    a = cv2.imread(str(MAT / "orig/ene-16-gemini.jpg"))
    b = a.copy(); cambios(b)
    cv2.imwrite(str(MAT / "orig/ene-16-b.png"), b)
    x0, y0, x1, y1 = RECORTE
    ia, ib = [Image.fromarray(cv2.cvtColor(x[y0:y1, x0:x1], cv2.COLOR_BGR2RGB)) for x in (a, b)]
    fondo = Image.new("RGB", (1, 1), "#FFE3C2")  # color de la banda del 16 debajo de las esquinas redondeadas
    lam = lado_a_lado(ia, ib)
    out = Image.new("RGB", lam.size, fondo.getpixel((0, 0))); out.paste(lam, (0, 0), lam)
    out.save(MAT / "ene-16.jpg", quality=95)


if __name__ == "__main__":
    main()
