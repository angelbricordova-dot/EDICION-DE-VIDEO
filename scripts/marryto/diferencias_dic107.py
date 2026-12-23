"""107-108 (22-dic): imágenes de diferencias a partir de las de Gemini que mandó Alejandro (una sola imagen cada una):
107 (Inter) abrazado a una chica rubia en un parque (selfie); 108 (roja) con una chica morena en una terraza, brindando.
El título dice "Encuentra las 4 diferencias" → la imagen B lleva 3 cambios (el título siempre dice uno más).
- 107: banco marrón → rojo; sin el logo de Nike; sin la estrella encima del escudo del Inter.
- 108: toldo grande de arriba verde → azul; sin la cruz del collar; flores rosas de la maceta de la izquierda →
  amarillas.
Como en el Short: A y B lado a lado con marco azul redondeado, sobre el color de la banda (107 blanco, 108 gris #262526).

    python3 scripts/marryto/diferencias_dic107.py   (→ material/dic-107.jpg y dic-108.jpg)
"""
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

RAIZ = Path(__file__).resolve().parents[2]
MAT = RAIZ / "public/marryto/material"
AZUL = (47, 128, 237)


def tono(im, caja, cond, nuevo_h, sat=None, mayor=False, fuera=()):
    """Cambia el tono (OpenCV H 0–180) de los píxeles de la caja que cumplen cond(h, s, v).
    mayor=True: solo la mancha conectada más grande (el objeto, sin el suelo ni el tronco)."""
    x0, y0, x1, y1 = caja
    hsv = cv2.cvtColor(im[y0:y1, x0:x1], cv2.COLOR_BGR2HSV).astype(np.int16)
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    m = cond(h, s, v).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    if mayor:
        n, lab, st, _ = cv2.connectedComponentsWithStats(m)
        m = (lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))).astype(np.uint8)
    for ex0, ey0, ex1, ey1 in fuera:  # zonas a no tocar (coordenadas de la imagen)
        m[max(0, ey0 - y0):max(0, ey1 - y0), max(0, ex0 - x0):max(0, ex1 - x0)] = 0
    hsv[..., 0] = np.where(m > 0, nuevo_h, h)
    if sat is not None:
        hsv[..., 1] = np.where(m > 0, np.clip(s * sat, 0, 255), s)
    im[y0:y1, x0:x1] = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    return int(m.sum())


def borrar(im, caja, cond, crecer=4):
    """Rellena (inpaint) los píxeles de la caja que cumplen cond(b, g, r, h, s, v)."""
    x0, y0, x1, y1 = caja
    trozo = im[y0:y1, x0:x1]
    hsv = cv2.cvtColor(trozo, cv2.COLOR_BGR2HSV).astype(np.int16)
    b, g, r = [trozo[..., i].astype(np.int16) for i in range(3)]
    m = cond(b, g, r, hsv[..., 0], hsv[..., 1], hsv[..., 2]).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((crecer * 2 + 1, crecer * 2 + 1), np.uint8))
    mm = np.zeros(im.shape[:2], np.uint8)
    mm[y0:y1, x0:x1] = m
    im[:] = cv2.inpaint(im, mm, 7, cv2.INPAINT_TELEA)
    return int((m > 0).sum())


def b_107(im):
    # banco: madera marrón → roja
    print(" banco", tono(im, (50, 495, 236, 590), lambda h, s, v: (h >= 5) & (h <= 22) & (s > 90) & (v > 50) & (v < 215),
                         176, 1.15, mayor=True, fuera=[(40, 480, 95, 515)]))  # sin el tronco de detrás
    # logo de Nike (blanco con contorno oscuro sobre la franja azul)
    print(" nike", borrar(im, (255, 838, 360, 888), lambda b, g, r, h, s, v: (s < 60) & (v > 170) | (v < 85), 5))
    # estrella dorada (con contorno oscuro) sobre el escudo
    x0, y0, x1, y1 = 456, 774, 490, 803
    hsv = cv2.cvtColor(im[y0:y1, x0:x1], cv2.COLOR_BGR2HSV).astype(np.int16)
    oro = ((hsv[..., 0] >= 10) & (hsv[..., 0] <= 35) & (hsv[..., 1] > 40) & (hsv[..., 2] > 100)).astype(np.uint8)
    cerca = cv2.dilate(oro, np.ones((11, 11), np.uint8))
    m = (oro | (cerca & (hsv[..., 2] < 150))).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((3, 3), np.uint8))
    mm = np.zeros(im.shape[:2], np.uint8); mm[y0:y1, x0:x1] = m
    im[:] = cv2.inpaint(im, mm, 4, cv2.INPAINT_NS)
    print(" estrella", int((m > 0).sum()))


def b_108(im):
    # toldo grande de arriba: verde → azul (solo arriba a la derecha, sin los árboles)
    print(" toldo", tono(im, (425, 0, 864, 205), lambda h, s, v: (h >= 32) & (h <= 100) & (s > 18) & (v > 40), 108, 1.4))
    # cruz del collar (sobre la camiseta roja)
    print(" cruz", borrar(im, (258, 626, 286, 672), lambda b, g, r, h, s, v: ~((r > 140) & (r - g > 60)), 3))
    # flores rosas de la maceta de la izquierda → amarillas
    print(" flores", tono(im, (0, 440, 125, 512), lambda h, s, v: ((h >= 140) | (h <= 8)) & (s > 18) & (v > 110), 25, 1.6))


def clonar(im, caja, dx, dy, borde=6):
    """Tapa la caja con el trozo desplazado (dx, dy), con el borde difuminado."""
    x0, y0, x1, y1 = caja
    a = im[y0 + dy:y1 + dy, x0 + dx:x1 + dx].astype(np.float32)
    b = im[y0:y1, x0:x1].astype(np.float32)
    h, w = a.shape[:2]
    alfa = np.ones((h, w), np.float32)
    for i in range(borde):
        k = (i + 1) / (borde + 1)
        alfa[i, :] = np.minimum(alfa[i, :], k); alfa[-1 - i, :] = np.minimum(alfa[-1 - i, :], k)
        alfa[:, i] = np.minimum(alfa[:, i], k); alfa[:, -1 - i] = np.minimum(alfa[:, -1 - i], k)
    im[y0:y1, x0:x1] = (a * alfa[..., None] + b * (1 - alfa[..., None])).astype(np.uint8)


def lado_a_lado(a, b, fondo):
    """A | B con marco azul redondeado, sobre el color de la banda."""
    W = 864
    hueco, marco, radio, pad = 28, 7, 22, 6
    w, h = a.width, a.height
    lienzo = Image.new("RGB", (pad * 2 + w * 2 + hueco + marco * 4, pad * 2 + h + marco * 2), fondo)
    d = ImageDraw.Draw(lienzo)
    for i, im in enumerate((a, b)):
        x = pad + i * (w + hueco + marco * 2)
        d.rounded_rectangle((x, pad, x + w + marco * 2 - 1, pad + h + marco * 2 - 1), radio + marco, fill=AZUL)
        masc = Image.new("L", (w, h), 0)
        ImageDraw.Draw(masc).rounded_rectangle((0, 0, w - 1, h - 1), radio, fill=255)
        lienzo.paste(im, (x + marco, pad + marco), masc)
    assert W == w
    return lienzo


def main():
    for n, funcion, fondo in (("107", b_107, "white"), ("108", b_108, "#262526")):  # 23-dic: banda gris
        print(n)
        a = cv2.imread(str(MAT / "orig" / f"dic-{n}-gemini.jpg"))
        b = a.copy()
        funcion(b)
        cv2.imwrite(str(MAT / "orig" / f"dic-{n}-b.png"), b)
        ia = Image.fromarray(cv2.cvtColor(a, cv2.COLOR_BGR2RGB))
        ib = Image.fromarray(cv2.cvtColor(b, cv2.COLOR_BGR2RGB))
        lado_a_lado(ia, ib, fondo).save(MAT / f"dic-{n}.jpg", quality=95)


if __name__ == "__main__":
    main()
