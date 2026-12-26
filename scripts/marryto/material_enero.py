"""Marryto enero: imágenes que hago yo (las demás son de Gemini, de Alejandro → material/ene-<n>.jpg).

- 5: el cuadro negro de texto del Short ("Di azul 5 veces…") rehecho en HD con Inter.
- 12: la ilusión del campo de té ("cierra los ojos al 80 %") con más calidad: promedio de 40 cuadros del Short (quita el
  ruido de compresión), recorte sin el título que lo pisa abajo, ampliado ×2 con Lanczos y enfoque suave.

    python3 scripts/marryto/material_enero.py
"""
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = Path(__file__).resolve().parents[2]
M = RAIZ / "public/marryto/material"
SH = RAIZ / "public/marryto/shorts/ene"
INTER = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"


def texto_azul():
    lineas = ['Di “azul” 5 veces', 'Deletrea “azul” 5 veces', 'Dale like mientras dices “azul”',
              'Sígueme mientras dices “azul”', 'Comenta “azul”', 'Comparte mientras dices “azul”',
              'Ahora, ¿De qué color es una manzana?']
    f = ImageFont.truetype(INTER, 50)
    alto_l, mx, my = 74, 44, 34
    ancho = max(f.getbbox(t)[2] for t in lineas) + 2 * mx
    im = Image.new("RGB", (ancho, alto_l * len(lineas) + 2 * my - 14), "black")
    d = ImageDraw.Draw(im)
    for i, t in enumerate(lineas):
        d.text((mx, my + i * alto_l), t, font=f, fill="white")
    im.save(M / "ene-5.jpg", quality=95)
    print("5", im.size)


def campo_te():
    x0, y0, x1, y1 = 114, 100, 934, 648  # imagen del Short sin el título (que la pisa desde y≈655)
    w, h = x1 - x0, y1 - y0
    crudo = subprocess.run(["ffmpeg", "-v", "error", "-ss", "0.3", "-t", "2.7", "-i", str(SH / "ej12.mp4"), "-vf",
                            f"crop={w}:{h}:{x0}:{y0},fps=15", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           capture_output=True, check=True).stdout
    fr = np.frombuffer(crudo, np.uint8).reshape(-1, h, w, 3).astype(np.float32)
    media = np.median(fr, axis=0).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(media).resize((w * 2, h * 2), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=2.2, percent=90, threshold=2))
    im.save(M / "ene-12.jpg", quality=95)
    print("12", im.size, "de", len(fr), "cuadros")


if __name__ == "__main__":
    texto_azul()
    campo_te()
