"""Material de Marryto diciembre 121–129 (22-dic).

Imágenes recortadas de la miniatura del Short (1080×1920), sin el título, ampliadas a 1000 px de ancho:
- c121 (carpeta "120-121") ZBBv74itOUQ "Cuántos 19 hay?" (Lamine Yamal con el cartel de 19)
- 122-123 OxePOZHzjPY "Cuántos 7 hay?" (cartel de 7)
- 126-127 q7dsuI3VkJs "Toca 2 veces y cierra los ojos un 80%" (calle desde arriba)
- 128-129 if317pXi_og "Toca 2 veces y cierra los ojos al 80%" (edificios con ojo de pez)
- 124-125 kBO0aFIzMPU perros: el Doc pide "Haz una imagen nueva" → pendiente (Gemini).

    python3 scripts/marryto/material_dic121.py
"""
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parents[2]
PUB = RAIZ / "public/marryto"
MAT = PUB / "material"

RECORTES = {
    "121": ("ZBBv74itOUQ", (146, 52, 936, 720)),
    "122-123": ("OxePOZHzjPY", (66, 44, 1016, 752)),
    "126-127": ("q7dsuI3VkJs", (208, 70, 870, 676)),
    "128-129": ("if317pXi_og", (230, 36, 850, 542)),
}


def recortes():
    for par, (sid, caja) in RECORTES.items():
        im = Image.open(PUB / "shorts" / f"{sid}-oardefault.jpg").convert("RGB").crop(caja)
        im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS)
        im.save(MAT / f"dic-{par}.jpg", quality=95)
        print(par, im.size)


if __name__ == "__main__":
    recortes()
