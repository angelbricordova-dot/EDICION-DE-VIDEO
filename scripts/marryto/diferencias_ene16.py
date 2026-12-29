"""Enero 16 (29-dic): "Encuentra las 4 diferencias" con la foto de Gemini de Marryto (selfie en el espejo con la del
Milan, hecha desde el segundo 19.0 de la toma d30). El título dice uno más → B lleva 3 cambios:
- sin el póster de la pared de la izquierda;
- sin la estrella encima del escudo del Milan;
- sin el anillo del dedo de la V.
Recortada (sin techo ni piernas) para que se vea más grande. A y B lado a lado con marco azul, como el Short.

    python3 scripts/marryto/diferencias_ene16.py   (→ material/ene-16.jpg)
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from PIL import ImageDraw

RAIZ = Path(__file__).resolve().parents[2]
MAT = RAIZ / "public/marryto/material"
RECORTE = (55, 290, 805, 1070)  # sin el techo vacío ni las piernas → él más grande (con el póster dentro)
AZUL = (47, 128, 237)
FONDO = "#FFE3C2"


def filas(im, x0, x1, y0, y1):
    """Rellena cada fila entre x0 y x1 mezclando los dos bordes (pared lisa)."""
    for y in range(y0, y1):
        a, b = im[y, x0].astype(float), im[y, x1].astype(float)
        t = (np.arange(x0 + 1, x1) - x0) / (x1 - x0)
        im[y, x0 + 1:x1] = a[None] * (1 - t[:, None]) + b[None] * t[:, None]


def cambios(im):
    filas(im, 78, 204, 414, 561)  # póster (abajo empieza la lámpara: ahí relleno desde su borde)
    im[414:561, 79:204] = cv2.GaussianBlur(im[400:575, 79:204], (1, 9), 0)[14:161]
    m = np.zeros(im.shape[:2], np.uint8)
    m[555:588, 99:206] = 255; m[555:566, 89:99] = 255  # borde de abajo del póster, sin tocar la lámpara
    im[:] = cv2.inpaint(im, m, 9, cv2.INPAINT_TELEA)
    im[744:771, 330:362] = im[716:743, 330:362]  # estrella: las rayas son verticales → copio las de encima
    x0, y0, x1, y1 = 586, 520, 620, 549  # anillo: lo gris (poco saturado) dentro de la caja
    hsv = cv2.cvtColor(im[y0:y1, x0:x1], cv2.COLOR_BGR2HSV)
    r = ((hsv[..., 1] < 75) | (hsv[..., 2] < 70)).astype(np.uint8) * 255
    poli = np.zeros_like(r)
    cv2.fillPoly(poli, [np.array([[2, 22], [26, 4], [33, 10], [9, 29]]) ], 255)
    r = cv2.dilate(r & poli, np.ones((5, 5), np.uint8))
    m = np.zeros(im.shape[:2], np.uint8); m[y0:y1, x0:x1] = r
    im[:] = cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA)


def lado_a_lado(a, b, fondo):
    """A | B con marco azul redondeado, sobre el color de la banda (como diferencias_dic107, de cualquier ancho)."""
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
    return lienzo


def main():
    a = cv2.imread(str(MAT / "orig/ene-16-gemini.jpg"))
    b = a.copy(); cambios(b)
    cv2.imwrite(str(MAT / "orig/ene-16-b.png"), b)
    x0, y0, x1, y1 = RECORTE
    ia, ib = [Image.fromarray(cv2.cvtColor(x[y0:y1, x0:x1], cv2.COLOR_BGR2RGB)) for x in (a, b)]
    lado_a_lado(ia, ib, FONDO).save(MAT / "ene-16.jpg", quality=95)


if __name__ == "__main__":
    main()
