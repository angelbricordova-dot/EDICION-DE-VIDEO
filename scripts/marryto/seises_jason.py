"""73-74 (14-dic): imagen de Jason (Gemini, de Alejandro) → quita 6 hasta dejar 12 (el título dice "Yo veo 13":
el título siempre dice uno más de lo que hay). Quedan: los 9 del cartel + señal + buzón + valla publicitaria.
Se borran con inpainting (OpenCV Telea) los de la casa rosa, la torre, los coches y las matrículas.

    python3 scripts/marryto/seises_jason.py   (→ material/orig/dic-73-74-base.jpg, luego material_dic67.py)
"""
from pathlib import Path

import cv2
import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
ORIG = RAIZ / "public/marryto/material/orig"
# (x0, y0, x1, y1, "claro" = número claro sobre fondo oscuro / "oscuro" = número oscuro sobre fondo claro)
CAJAS = [
    (0, 250, 42, 338, "claro"),     # casa rosa
    (268, 310, 307, 362, "claro"),  # torre
    (216, 530, 247, 562, "claro"),  # capó del coche amarillo
    (172, 628, 221, 654, "oscuro"),  # matrícula del amarillo
    (698, 505, 727, 535, "claro"),  # coche negro
    (840, 508, 867, 537, "claro"),  # coche blanco
    (843, 660, 874, 694, "claro"),  # coche morado
    (816, 752, 895, 801, "oscuro"),  # matrícula del morado (ROCKSTAR 66666)
]


def main():
    im = cv2.imread(str(ORIG / "dic-73-74-jason.jpg"))
    gris = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(int)
    m = np.zeros(gris.shape, np.uint8)
    placas = []
    for x0, y0, x1, y1, modo in CAJAS:
        if modo == "oscuro":  # matrícula: se rellena del blanco de la placa y se escribe VICE (sin números)
            placas.append((x0, y0, x1, y1))
            continue
        g = gris[y0:y1, x0:x1]
        med = np.median(g)
        sel = g > med + 35 if modo == "claro" else g < med - 35
        m[y0:y1, x0:x1][sel] = 255
    m = cv2.dilate(m, np.ones((5, 5), np.uint8), iterations=2)
    out = cv2.inpaint(im, m, 7, cv2.INPAINT_TELEA)
    from PIL import Image, ImageDraw, ImageFont
    pil = Image.fromarray(cv2.cvtColor(out, cv2.COLOR_BGR2RGB))
    d = ImageDraw.Draw(pil)
    for x0, y0, x1, y1 in placas:
        caja = np.array(pil.crop((x0, y0, x1, y1))).reshape(-1, 3)
        claro = caja[caja.sum(1) > np.percentile(caja.sum(1), 60)]
        color = tuple(int(c) for c in np.median(claro, 0))
        d.rectangle((x0 + 3, y0 + 3, x1 - 3, y1 - 3), fill=color)
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", int((y1 - y0) * 0.55))
        d.text(((x0 + x1) / 2, (y0 + y1) / 2), "VICE", font=f, fill=(30, 40, 90), anchor="mm")
    out = cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
    cv2.imwrite(str(ORIG / "dic-73-74-base.jpg"), out, [cv2.IMWRITE_JPEG_QUALITY, 96])
    print("73-74 base", out.shape[1], "x", out.shape[0])


if __name__ == "__main__":
    main()
