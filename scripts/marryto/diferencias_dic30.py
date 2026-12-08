"""Marryto diciembre 30–31: "Encuentra las 3 diferencias" con las imágenes de Gemini de Alejandro (8-dic).

- 30 (toma del Milan): Marryto de duende de Navidad con regalos (material/orig/dif-duende-gemini2.jpg).
- 31 (toma amarilla): Marryto en la playa con un coco (material/orig/dif-playa-gemini2.jpg).
La imagen B es la A con 2 cambios: el título dice 3 y SIEMPRE hay una menos (regla de Fernando, 3-dic).
Como el Short ktB4uUw49J4: A | B lado a lado, sin fondo (PNG transparente: entre las dos se ve su video), dentro de la
zona segura (986 px de ancho en total).

    python3 scripts/marryto/diferencias_dic30.py
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from diferencias_dic import aplicar, gris, teñir  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
M = RAIZ / "public/marryto/material"
PANEL, HUECO = 486, 14


def dorado(reg, h):
    return (h[..., 0] > 18) & (h[..., 0] < 48) & (h[..., 1] > 80) & (h[..., 2] > 80)


def duende(a):
    aplicar(a, (238, 400, 308, 470), dorado, gris)  # 1 cascabel del gorro: dorado → plateado
    aplicar(a, (598, 688, 770, 930), dorado, teñir((170, 80, 230), 1.1))  # 2 cinta amarilla del regalo de la derecha → morada
    return a


def playa(a):
    aplicar(a, (290, 785, 680, 880), lambda r, h: ((h[..., 0] < 14) | (h[..., 0] > 235)) & (h[..., 1] > 110) & (h[..., 2] > 125),
            teñir((40, 95, 225), 1.15))  # 1 letras "emestudios": rojas → azules
    # 2 pajita del coco: blanca → rosa. La pajita es una línea fina: máscara = su trazo (dibujado a mano) ∩ color claro
    traza = Image.new("L", (a.shape[1], a.shape[0]), 0)
    ImageDraw.Draw(traza).line([(296, 692), (258, 705), (247, 714), (238, 735), (210, 802)], fill=255, width=18, joint="curve")
    t = np.asarray(traza) > 0
    paja = lambda r, h, t=t: t[680:810, 200:310] & (h[..., 1] < 120) & (h[..., 2] > 100)
    aplicar(a, (200, 680, 310, 810), paja, teñir((255, 105, 180), 1.05))
    return a


def main():
    for nombre, fn in (("duende", duende), ("playa", playa)):
        A = Image.open(M / f"orig/dif-{nombre}-gemini2.jpg").convert("RGB")
        A.save(M / f"dif-{nombre}-A.jpg", quality=95)
        B = Image.fromarray(np.clip(fn(np.asarray(A).astype(np.float32).copy()), 0, 255).astype(np.uint8))
        B.save(M / f"dif-{nombre}-B.jpg", quality=95)
        alto = round(A.height * PANEL / A.width)
        tira = Image.new("RGBA", (2 * PANEL + HUECO, alto), (0, 0, 0, 0))
        for k, im in enumerate((A, B)):
            tira.paste(im.resize((PANEL, alto), Image.LANCZOS), (k * (PANEL + HUECO), 0))
        tira.save(M / f"dif-{nombre}.png")
        # 8-dic (2.ª): "más grandes y juntas arriba con un borde azul" (como el Short de 13-14): marco azul de 14 px
        b = 14
        w = (1080 - 3 * b) // 2
        h = round(A.height * w / A.width)
        marco = Image.new("RGB", (1080, h + 2 * b), (93, 200, 245))
        for k, im in enumerate((A, B)):
            marco.paste(im.resize((w, h), Image.LANCZOS), (b + k * (w + b), b))
        marco.save(M / f"dif-{nombre}-marco.png")
        print(nombre, tira.size)


if __name__ == "__main__":
    main()
