"""Marryto diciembre 81–94 (15-dic): imágenes de los Shorts (miniatura vertical de YouTube, recortada sin su título).

    python3 scripts/marryto/material_dic81.py && python3 scripts/marryto/diciembre81.py
"""
import shutil
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parents[2]
PUB = RAIZ / "public/marryto"
MAT = PUB / "material"

# caja en coordenadas de la miniatura llevada a 1080 de ancho
RECORTES = {
    "81-82": ("IQ0F3rRvPbg", (135, 55, 945, 650)),   # árbol de futbolistas (sin "Toca 2 veces en el más listo")
    "83-84": ("EyMAYXDRbLg", (106, 106, 973, 575)),  # gatitos en el sofá
    "85-86": ("4V0KKAuapfQ", (111, 77, 969, 714)),   # Lamine Yamal con el cartel de 6
    "89-90": ("0FAH60goB4A", (120, 77, 960, 525)),    # TE AMO con palmeras
    "91-92": ("rZJ1THPLevU", (140, 52, 940, 580)),    # ¿Puedes encontrar el ERROR?
}


def recortes():
    for par, (vid, caja) in RECORTES.items():
        im = Image.open(PUB / "shorts" / f"{vid}-oardefault.jpg").convert("RGB")
        im = im.resize((1080, round(im.height * 1080 / im.width)), Image.LANCZOS).crop(caja)
        if im.width < 1000:
            im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS)
        im.save(MAT / f"dic-{par}.jpg", quality=95)
        print(par, im.size)


def dinero():
    """87-88: el mismo cartel "Responde sin usar" que 77-78."""
    shutil.copy(MAT / "dic-77-78.jpg", MAT / "dic-87-88.jpg")
    print("87-88 (= 77-78)")


if __name__ == "__main__":
    recortes()
    dinero()
