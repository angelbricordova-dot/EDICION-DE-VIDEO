"""Marryto diciembre 95–104 (17-dic): imágenes de los Shorts (miniatura vertical de YouTube, recortada sin su título).

    python3 scripts/marryto/material_dic95.py && python3 scripts/marryto/diciembre95.py
"""
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parents[2]
PUB = RAIZ / "public/marryto"
MAT = PUB / "material"

# caja en coordenadas de la miniatura (1080 de ancho; la de 103-104 es de 720)
RECORTES = {
    "95-96": ("CpF3k0LYzdM", (40, 12, 1045, 872)),     # "¿Cuál es el tuyo?" meses
    "97-98": ("qNsGh_0QU1g", (50, 80, 1058, 872)),     # "¿Puedes encontrar el error?" días
    "101-102": ("0CCzhg_kyy8", (132, 152, 948, 758)),  # árbol: Trump, chico, MrBeast, Nicki (sin su título)
    "103-104": ("DN8Ix6dHhGk", (135, 28, 585, 418)),   # chica con helado y ochos (sin "Cuantos 8 veis?")
}

RELLENO_ABAJO = {"95-96": 70}  # "Diciembre – … cariñosos" quedaba bajo el título


def recortes():
    for par, (vid, caja) in RECORTES.items():
        im = Image.open(PUB / "shorts" / f"{vid}-oardefault.jpg").convert("RGB")
        im = im.crop(caja)
        if par in RELLENO_ABAJO:  # margen del color del fondo para que el título no tape la última línea
            r = RELLENO_ABAJO[par]
            fondo = im.getpixel((im.width // 2, im.height - 3))
            nueva = Image.new("RGB", (im.width, im.height + r), fondo)
            nueva.paste(im, (0, 0))
            im = nueva
        if im.width < 1000:
            im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS)
        im.save(MAT / f"dic-{par}.jpg", quality=95)
        print(par, im.size)


def propias():
    """99-100: la foto en alta que mandó Alejandro (19-dic) en vez del recorte de la miniatura."""
    im = Image.open(MAT / "orig/dic-99-100-hd.jpg").convert("RGB")
    im.save(MAT / "dic-99-100.jpg", quality=95)
    print("99-100", im.size)


if __name__ == "__main__":
    recortes()
    propias()
