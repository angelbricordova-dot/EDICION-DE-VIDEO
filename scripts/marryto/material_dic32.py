"""Marryto diciembre 32–49 (9-dic): imágenes de arriba recortadas de la miniatura de cada Short de ejemplo.

En los Shorts el título ("Toca 2 veces…") está quemado sobre la parte de abajo de la imagen desde el primer cuadro;
como muchas son ilusiones (palabra escondida, "2 personas"), no se puede recortar por encima del título sin perder la
ilusión: se detecta el título (relleno blanco con borde negro) y se rellena con inpainting (OpenCV Telea).

    python3 scripts/marryto/material_dic32.py
"""
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
from scipy import ndimage

RAIZ = Path(__file__).resolve().parents[2]
P = RAIZ / "public/marryto"
M = P / "material"

# par: (miniatura, caja de la imagen en la miniatura, filas del título dentro de la imagen (desde, hasta) o None)
IMAGENES = {
    "32-33": ("CmM4Ylrg7wk", (207, 44, 1005, 746), (660, 746)),
    "34-35": ("SC6CQiSp_G4", (250, 0, 962, 697), (600, 697)),
    "36-37": ("gH3i50JfbPI", (190, 57, 888, 702), (630, 702)),
    "38-39": ("wGDJaYP7TCw", (186, 70, 897, 697), None),
    "40-41": ("rxcz2EQForI", (92, 53, 986, 760), (690, 760)),
    "42-43": ("Hjv5TqMAEyY", (59, 144, 1020, 732), (600, 732)),
    "44-45": ("JbOqHcz1k3Q", (124, 48, 954, 742), (660, 742)),
    "46-47": ("0Gr-1iJXdSw", (101, 67, 977, 702), (630, 702)),
}


def mascara_titulo(a, y0, y1):
    """Letras blancas con borde negro entre las filas y0–y1 (coordenadas del recorte)."""
    h, w, _ = a.shape
    zona = np.zeros((h, w), bool)
    zona[y0:y1] = True
    blanco = (a.min(2) > 225) & zona
    negro = (a.max(2) < 70) & zona
    cerca_n = ndimage.binary_dilation(negro, iterations=5)
    cerca_b = ndimage.binary_dilation(blanco, iterations=5)
    letras = (blanco & cerca_n) | (negro & cerca_b)
    letras = ndimage.binary_closing(letras, iterations=2)
    # solo manchas grandes (las letras se tocan en una frase): fuera puntitos sueltos de la imagen
    lab, n = ndimage.label(ndimage.binary_dilation(letras, iterations=3))
    tam = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    keep = np.isin(lab, [i + 1 for i, t in enumerate(tam) if t > 400])
    return ndimage.binary_dilation(letras & keep, iterations=4)


def main():
    for par, (short, caja, titulo) in IMAGENES.items():
        im = Image.open(P / f"shorts/{short}-oardefault.jpg").convert("RGB")
        a = np.asarray(im.crop(caja)).copy()
        if titulo:
            m = mascara_titulo(a, titulo[0] - caja[1], titulo[1] - caja[1])
            a = cv2.inpaint(a, m.astype(np.uint8) * 255, 7, cv2.INPAINT_TELEA)
            Image.fromarray((m * 255).astype(np.uint8)).save(M / f"dic-{par}-mascara.png")
        out = Image.fromarray(a)
        if out.width < 1000:
            out = out.resize((1000, round(out.height * 1000 / out.width)), Image.LANCZOS)
        out.save(M / f"dic-{par}.jpg", quality=95)
        print(par, out.size)
    genio()
    # 10-dic: 46-47 con la foto en alta que mandó Alejandro (1206×832), en vez del recorte de la miniatura
    alta = M / "orig/dic-46-47-alta.jpg"
    if alta.exists():
        Image.open(alta).convert("RGB").save(M / "dic-46-47.jpg", quality=95)
        print("46-47 alta")


CREMA = (241, 239, 233)


def texto_mascara(lineas, fuente, ancho, alto, alto_letra, margen=40):
    """Cada línea estirada a todo el ancho (como el cartel del Short) y centrada en su mitad."""
    from PIL import ImageDraw, ImageFont
    m = Image.new("L", (ancho, alto), 0)
    for k, txt in enumerate(lineas):
        f = ImageFont.truetype(str(fuente), 400)
        l, t, r, b = f.getbbox(txt)
        sep = 22 if fuente.name == "bebas.ttf" else 0  # aire entre letras, como el cartel
        ancho_t = sum(f.getlength(c) + sep for c in txt) - sep
        capa = Image.new("L", (int(ancho_t) + 4, b - t), 0)
        x = 0
        for c in txt:
            ImageDraw.Draw(capa).text((x, -t), c, font=f, fill=255)
            x += f.getlength(c) + sep
        capa = capa.resize((ancho - 2 * margen, alto_letra), Image.LANCZOS)
        cy = alto * (k * 2 + 1) // (2 * len(lineas))
        m.paste(capa, (margen, cy - alto_letra // 2), capa)
    return np.asarray(m) > 127


def genio():
    """48-49: el cartel "SI LEES ESTO / HAS PERDIDO" (letras de 3 contornos) con "¡ERES UN / GENIO!" desenfocado debajo,
    redibujado en alta: en el Short el título le tapaba la fila de abajo y el inpainting la emborronaba."""
    from PIL import ImageFilter
    F = P / "fuentes"
    W, H = 1200, 606
    fondo = Image.new("RGB", (W, H), CREMA)
    oculto = texto_mascara(["¡ERES UN", "GENIO!"], F / "anton.ttf", W, H, 240, margen=170)
    sombra = Image.fromarray((oculto * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(11))
    gris = Image.new("RGB", (W, H), (45, 44, 43))
    fondo = Image.composite(gris, fondo, sombra.point(lambda v: int(min(255, v * 1.0))))
    letras = texto_mascara(["SI LEES ESTO", "HAS PERDIDO"], F / "bebas.ttf", W, H, 250)
    letras = ndimage.binary_dilation(letras, iterations=3)  # trazo grueso como el cartel (caben los 3 contornos)
    dentro = ndimage.distance_transform_edt(letras)
    fuera = ndimage.distance_transform_edt(~letras)
    a = np.asarray(fondo).astype(float)
    blanco = letras
    a[blanco] = a[blanco] * 0.8 + np.array(CREMA) * 0.2  # el interior de las letras deja ver poco la sombra
    linea = (~letras & (fuera < 2.0)) | (letras & (dentro < 2.0)) | (np.abs(dentro - 12) < 1.7) | (np.abs(dentro - 24) < 1.7)
    a[linea] = (20, 20, 20)
    out = Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.SMOOTH)
    out.save(M / "dic-48-49.jpg", quality=95)
    print("48-49", out.size)


if __name__ == "__main__":
    main()
