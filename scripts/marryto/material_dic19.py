"""Marryto diciembre 19–31 (6-dic): imágenes y videos de arriba, recortados de cada Short de ejemplo.

- 22-23: el VIDEO de arriba del Short (chicas de rosa, "I LOVE MOM DAD"), recortado sin el texto y sin bordes,
  ampliado con nitidez y en ida y vuelta para que dure lo que el nuestro sin salto (pedido de Alejandro).
- 24-25 (árbol de futbolistas) y 26-27 (ardilla/caballo): recorte de la miniatura 1080 del Short, sin el texto.
- 19: cartel "SI PU3DE5 L33R 3570…" de la miniatura y la composición Gamer / No Gamer (m19-comp.mp4) dentro de la
  zona segura (public/marryto/referencia/zona-segura.png).

    python3 scripts/marryto/material_dic19.py
"""
import subprocess
from pathlib import Path

from PIL import Image, ImageFilter

RAIZ = Path(__file__).resolve().parents[2]
P = RAIZ / "public/marryto"
M = P / "material"


def ff(*a):
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *a], check=True)


def recorte(short, caja, nombre, ancho=None):
    im = Image.open(P / f"shorts/{short}-oardefault.jpg").convert("RGB").crop(caja)
    if ancho and im.width < ancho:
        im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5, 60, 2))
    im.save(M / nombre, quality=95)
    print(nombre, im.size)


def main():
    # miniaturas 1215×2160 (oardefault): cajas medidas sobre la imagen real
    recorte("JGxWlSuSC1k", (180, 0, 1034, 612), "dic-24-25.jpg", 1000)   # árbol: sin "Toca 2 veces…"
    recorte("O_UPB4IIowY", (196, 42, 1018, 700), "dic-26-27.jpg", 1000)  # ardilla/caballo: sin el texto
    recorte("g7qiBD_AeLg", (150, 92, 930, 886), "dic-19-cartel.jpg", 1000)
    # 22-23: video de arriba del Short (720×1280): caja 93..626 × 58..408, ida y vuelta
    ej = P / "shorts/dic/ej22-23.mp4"
    ff("-i", str(ej), "-filter_complex",
       "[0:v]crop=533:350:93:58,scale=1080:-2:flags=lanczos,unsharp=5:5:0.8,fps=60,split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1[v]",
       "-map", "[v]", "-an", "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p", str(M / "dic-22-23.mp4"))
    print("dic-22-23.mp4")
    composicion_19()


def composicion_19():
    """Arriba el cartel sobre su propia foto desenfocada; abajo Gamer (Milan, se ríe) | No Gamer (amarilla,
    frustrado), 7,83 s. Zona segura: cartel de y 250 a 715; las etiquetas (Remotion) a y≈742, por encima de 778,
    porque "No Gamer" queda a la derecha (de 778 para abajo la derecha la tapan los botones)."""
    prox = P / "proxies/vd19.mp4"
    cartel = Image.open(M / "dic-19-cartel.jpg")
    alto = 465
    ancho = round(cartel.width * alto / cartel.height)
    fondo = cartel.resize((1080, round(cartel.height * 1080 / cartel.width))).crop((0, 100, 1080, 885))
    fondo = fondo.filter(ImageFilter.GaussianBlur(40)).point(lambda c: int(c * 0.45))
    fondo.paste(cartel.resize((ancho, alto), Image.LANCZOS), ((1080 - ancho) // 2, 250))
    fondo.save(M / "dic-19-arriba.png")
    d = 7.83
    # su video al 72 % (en el bruto está muy cerca) y recortado a cada mitad (540 × 1135), la cara centrada
    ff("-loop", "1", "-i", str(M / "dic-19-arriba.png"),
       "-ss", "0.6", "-t", str(d), "-i", str(prox), "-ss", "16.0", "-t", str(d), "-i", str(prox), "-filter_complex",
       "[1:v]scale=778:1382,crop=540:1135:104:247,setpts=PTS-STARTPTS[g];[2:v]scale=778:1382,crop=540:1135:133:247,setpts=PTS-STARTPTS[n];"
       "[g][n]hstack=2[ab];[0:v][ab]vstack=2,fps=60,format=yuv420p[v]",
       "-map", "[v]", "-t", str(d), "-an", "-c:v", "libx264", "-crf", "15", "-preset", "fast", str(M / "m19-comp.mp4"))
    print("m19-comp.mp4")

if __name__ == "__main__":
    main()
