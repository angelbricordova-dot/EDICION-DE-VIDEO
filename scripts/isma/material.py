"""Isma rCastro · Bad Bunny "The Rock" (4-dic): material para Remotion a partir de lo que mandó.

- Recorta las historias de los collages (img1 = 1200 px, img3 = 1080 px; 2 columnas × 4 filas) y arma tarjetas de
  historia (cabecera con la canción + foto del concierto) → public/isma/material/<nombre>.jpg
- Video de Isma (576×1024, comprimido) → proxy 1080×1920 30 fps con Lanczos y un poco de nitidez.
- Voz: paso alto, reducción de ruido suave, compresión; el masterizado final lo hace la mezcla.

    python3 scripts/isma/material.py
"""
import subprocess
from pathlib import Path

from PIL import Image, ImageFilter

RAIZ = Path(__file__).resolve().parents[2]
P = RAIZ / "public/isma"
M = P / "material"


def celda(im, col, fila):
    w, h = im.width // 2, im.height // 4
    return im.crop((col * w, fila * h, (col + 1) * w, (fila + 1) * h))


def tarjeta(arriba, abajo, nombre):
    w = max(arriba.width, abajo.width)
    a = arriba.resize((w, round(arriba.height * w / arriba.width)), Image.LANCZOS)
    b = abajo.resize((w, round(abajo.height * w / abajo.width)), Image.LANCZOS)
    t = Image.new("RGB", (w, a.height + b.height))
    t.paste(a, (0, 0))
    t.paste(b, (0, a.height))
    t = t.resize((t.width * 2, t.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    t.save(M / f"{nombre}.jpg", quality=94)
    return t.size


def main():
    i1 = Image.open(M / "img1.jpg").convert("RGB")
    i3 = Image.open(M / "img3.jpg").convert("RGB")
    print("soda", tarjeta(celda(i1, 0, 0), celda(i1, 0, 1), "historia-soda"))        # Soda Stereo · En la ciudad de la furia
    print("witt", tarjeta(celda(i1, 1, 0), celda(i1, 1, 1), "historia-witt"))        # Joachim Witt · Goldener Reiter
    print("pixies", tarjeta(celda(i3, 1, 2), celda(i3, 1, 3), "historia-pixies"))    # Pixies · Where Is My Mind?
    for nombre, (im, c, f) in {"concierto-soda": (i1, 0, 1), "concierto-witt": (i1, 1, 1), "concierto-pixies": (i3, 1, 3)}.items():
        x = celda(im, c, f)
        x.resize((x.width * 2, x.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2)).save(M / f"{nombre}.jpg", quality=94)
    gorra = celda(i1, 0, 2)                                                            # Benito con la gorra azul y traje
    gorra.resize((gorra.width * 2, gorra.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2)).save(M / "benito-gorra.jpg", quality=94)
    web = celda(i1, 0, 3)                                                              # im-with-the-band.com
    web.resize((web.width * 2, web.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2)).save(M / "web-band.jpg", quality=94)
    i4 = Image.open(M / "img4.jpg").convert("RGB")
    i4.crop((600, 0, i4.width, i4.height)).save(M / "gorra-cerca.jpg", quality=95)    # "I'm with The Band"
    # proxy y voz
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(P / "bruto.mp4"), "-vf",
                    "scale=1080:1920:flags=lanczos,unsharp=5:5:0.6:5:5:0.0,eq=contrast=1.04:saturation=1.08", "-r", "30",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-an", str(P / "proxy.mp4")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(P / "bruto.mp4"), "-vn", "-af",
                    "highpass=f=80,afftdn=nf=-30,acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=4dB",
                    "-ar", "48000", "-ac", "1", str(P / "voz.wav")], check=True)
    print("proxy y voz listos")


if __name__ == "__main__":
    main()
