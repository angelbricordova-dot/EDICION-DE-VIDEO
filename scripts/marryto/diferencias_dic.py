"""Marryto diciembre 13–14: "Encuentra las 4 diferencias" con las imágenes de Gemini de Alejandro (Papá Noel / Grinch).

Imagen B = la A con 4 cambios de color en zonas marcadas (máscara por color dentro de cada caja, bordes suaves).
Escribe public/marryto/material/dic-santa-B.jpg y dic-grinch-B.jpg y la composición A|B (dif-santa.jpg, dif-grinch.jpg).

    python3 scripts/marryto/diferencias_dic.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

RAIZ = Path(__file__).resolve().parents[2]
M = RAIZ / "public/marryto/material"


def hsv(a):
    return np.asarray(Image.fromarray(a.astype(np.uint8)).convert("HSV")).astype(np.float32)


def aplicar(a, caja, mascara, nuevo):
    x0, y0, x1, y1 = caja
    reg = a[y0:y1, x0:x1]
    m = mascara(reg, hsv(reg)).astype(np.float32)
    m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.5))) / 255
    reg[:] = reg * (1 - m[..., None]) + nuevo(reg) * m[..., None]


def gris(reg, k=1.05):  # oro → plata
    l = reg.mean(2, keepdims=True)
    return np.clip(np.repeat(l, 3, 2) * k, 0, 255)


def teñir(color, fuerza=1.0):
    c = np.array(color, np.float32)
    def f(reg):
        l = reg.mean(2, keepdims=True) / 255
        return np.clip(c * (0.35 + 0.9 * l) * fuerza, 0, 255)
    return f


def amarillo(reg, h):
    return (h[..., 0] > 20) & (h[..., 0] < 50) & (h[..., 1] > 90) & (h[..., 2] > 90)


def blanco(reg, h):
    return (h[..., 1] < 60) & (h[..., 2] > 150)


def santa():
    a = np.asarray(Image.open(M / "dic-santa.jpg").convert("RGB")).astype(np.float32)
    aplicar(a, (395, 1140, 540, 1264), amarillo, gris)                               # 1 hebilla dorada → plateada
    aplicar(a, (90, 10, 175, 100), amarillo, teñir((90, 170, 255)))                  # 2 estrella del árbol → azul
    aplicar(a, (95, 290, 255, 450), blanco, teñir((120, 225, 130)))                  # 3 pompón blanco → verde
    aplicar(a, (635, 400, 700, 475), lambda r, h: (h[..., 1] > 80) & (h[..., 2] > 80) & (r[..., 1] > r[..., 0]),
            teñir((255, 80, 200)))                                                     # 4 espiral verde → rosa
    return a


def grinch():
    a = np.asarray(Image.open(M / "dic-grinch.jpg").convert("RGB")).astype(np.float32)
    aplicar(a, (350, 552, 404, 598), lambda r, h: (r[..., 1] > r[..., 0] * 1.1) & (h[..., 2] < 135) & (h[..., 1] > 120),
            teñir((235, 40, 40), 1.25))                                               # 1 nariz verde oscuro → roja
    aplicar(a, (660, 465, 810, 605), blanco, teñir((255, 215, 70)))                  # 2 pompón blanco → amarillo
    aplicar(a, (603, 580, 640, 630), lambda r, h: (h[..., 1] < 70) & (h[..., 2] > 90), teñir((255, 200, 70)))  # 3 arete plata → oro
    # 4 el papel rojo del regalo de la derecha → azul
    aplicar(a, (700, 615, 848, 790), lambda r, h: ((h[..., 0] < 12) | (h[..., 0] > 240)) & (h[..., 1] > 110) & (h[..., 2] > 60),
            teñir((40, 90, 230), 1.1))
    return a


def main():
    for nombre, fn in (("santa", santa), ("grinch", grinch)):
        A = Image.open(M / f"dic-{nombre}.jpg").convert("RGB")
        B = Image.fromarray(np.clip(fn(), 0, 255).astype(np.uint8))
        B.save(M / f"dic-{nombre}-B.jpg", quality=95)
        # A | B como el ejemplo: dos paneles con borde azul claro sobre fondo azul con estrellas (lo pone Remotion);
        # aquí la tira simple de 1080 de ancho
        w = 520
        h = round(A.height * w / A.width)
        tira = Image.new("RGB", (1080, h + 40), (93, 200, 245))
        for k, im in enumerate((A, B)):
            tira.paste(im.resize((w, h), Image.LANCZOS), (13 + k * (w + 14), 20))
        tira.save(M / f"dif-{nombre}.jpg", quality=95)
        print(nombre, tira.size)


if __name__ == "__main__":
    main()
