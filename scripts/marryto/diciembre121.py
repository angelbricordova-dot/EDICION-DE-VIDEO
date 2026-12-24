"""Marryto diciembre 121–129 (22-dic): config en videos.json (claves d121, d121b, d122…d129).

Igual que 105–120 (diciembre105.py): imagen sobre la banda (blanca la 1.ª toma de cada bruto, negra la 2.ª), título
Cocogoose pisando 20 px y su video debajo; tramos a 1x medidos a 4–10 cuadros/s; 8 s cuando canción y reacción lo dan.
- Carpeta "120-121" (Short ZBBv74itOUQ, 2 tomas): la roja es el 121 (banda blanca) y la Inter un extra "121b" (negra).
- 124-125: imagen nueva de Gemini (Alejandro) con 9 perros; el título dice 10 (siempre uno más).

    python3 scripts/marryto/material_dic121.py && python3 scripts/marryto/diciembre121.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from diciembre19 import base, enlazar  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
P = RAIZ / "public/marryto"
SHORT = {"c121": "ZBBv74itOUQ", "122-123": "OxePOZHzjPY", "124-125": "kBO0aFIzMPU", "126-127": "q7dsuI3VkJs",
         "128-129": "if317pXi_og"}
# canciones (.rar de Alejandro, 22-dic; buscar_cancion.py):
# - 121, 122-123, 126-127, 128-129: "Soba que soba" desde el 0,0 s (0,94–0,96) → la completa, hasta 8 s.
# - 124-125: "Dame hombro" (Kevin Wai) desde el 10,09 s (0,92) → la completa, hasta 8 s.
SOBA = ("marryto/audio/canciones/soba-que-soba.mp3", 0.0)
KEVIN = ("marryto/audio/md124-125-nivel.mp3", 0.0)  # kevin-wai.mp3 desde 10,091 s, nivelada a −11 LUFS (venía a −7,8)
CANCION = {"c121": SOBA, "122-123": SOBA, "124-125": KEVIN, "126-127": SOBA, "128-129": SOBA}
DUR = {"c121": 8.0, "122-123": 8.0, "124-125": 8.0, "126-127": 8.0, "128-129": 8.0}
DUR_CLAVE = {"d122": 6.3, "d124": 6.75, "d126": 7.55, "d128": 7.2, "d129": 7.0}
DIECINUEVE = "Cuántos 19 hay?"
SIETE = "Cuántos 7 hay?"
PERROS = "Yo veo 10 perros\nY tú?"
OJOS_UN = "Toca 2 veces y cierra\nlos ojos un 80%"
OJOS_AL = "Toca 2 veces y cierra\nlos ojos al 80%"
# (par, título, (desde, hasta de la reacción limpia en el bruto)); se queda el final (el remate)
VIDEOS = {
    "d121": ("c121", DIECINUEVE, (1.4, 9.4)),       # roja: dedo en la sien, cuenta con las manos, manos a la cabeza, 😮
    "d121b": ("c121", DIECINUEVE, (13.4, 21.4)),    # Inter (extra): manos a la cara, cuenta, 😮, sonrisa grande
    "d122": ("122-123", SIETE, (1.0, 7.3)),        # 23-dic: sin el arranque ni cuando la para        # Inter: mira arriba, cuenta con los dedos, 😮, sonrisa
    "d123": ("122-123", SIETE, (11.1, 19.1)),       # roja: dedos en la sien, cuenta, manos abiertas, 😮 (19,25 va a apagar)
    "d124": ("124-125", PERROS, (0.5, 7.25)),       # roja: mano en la barbilla, manos abiertas, señala (7,5 cara normal)
    "d125": ("124-125", PERROS, (8.9, 16.9)),       # Inter: manos juntas, manos abiertas, 😮 (17,0 va a apagar)
    "d126": ("126-127", OJOS_UN, (1.4, 8.95)),      # Inter: toca la pantalla, ojos entornados, 😮, señala sonriendo
    "d127": ("126-127", OJOS_UN, (10.0, 18.0)),     # roja: barbilla, toca, ojos entornados, 😮, señala sonriendo
    "d128": ("128-129", OJOS_AL, (1.4, 8.6)),       # empieza ya ladeando la cabeza (antes, cara normal)  # roja: se acerca, toca, ojos entornados, 😮, señala sonriendo
    "d129": ("128-129", OJOS_AL, (10.25, 17.25)),   # 24-dic: desde 17,3 se acerca a apagar la cámara    # empieza con la mano ya en la barbilla  # Inter: barbilla, toca, ojos entornados, 😮, sonrisa
}
IMAGEN_CLAVE = {"d121": "dic-121.jpg", "d121b": "dic-121.jpg"}
ANCHO = {"c121": 700, "122-123": 800, "124-125": 880, "126-127": 660, "128-129": 740}
ARRIBA = 190
SOLAPE = 20
SOLAPE_PAR = {}
TAM = 64
BLANCO, NEGRO = "#fff", "#262526"  # 23-dic (Fernando): negro → gris como antes
PRIMERA = {"d121", "d122", "d124", "d126", "d128"}  # 1.ª toma de cada bruto → banda blanca


def fondo(clave, par):
    """18-dic (Fernando): en cada par, el primer video con la banda de arriba BLANCA y el segundo NEGRA."""
    return BLANCO if clave in PRIMERA else NEGRO


SEP = 70


def aspecto(img):
    from PIL import Image
    im = Image.open(P / "material" / img)
    return im.height / im.width


def main():
    ruta = RAIZ / "src/marryto/videos.json"
    d = json.loads(ruta.read_text())
    for clave, (par, titulo, (desde, hasta)) in VIDEOS.items():
        if enlazar(clave, par) is False:
            continue
        cancion, dur = CANCION[par], DUR_CLAVE.get(clave, DUR[par])
        img = IMAGEN_CLAVE.get(clave, f"dic-{par}.jpg")
        if not (P / "material" / img).exists():
            print(clave, "falta la imagen", img)
            continue
        parte = dur
        if parte > hasta - desde + 0.01:
            print(clave, f"AVISO: la canción ({parte} s) es más larga que la reacción limpia ({hasta - desde:.2f} s)")
        desde = round(hasta - parte, 3)  # se queda el final de la reacción (el remate)
        v = base("19", desde, hasta, dur, cancion, titulo)
        v["short"] = SHORT[par]
        previo = d.get(clave, {})
        if True:
            asp = aspecto(img)
            ancho = ANCHO[par]
            alto = round(ancho * asp)
            texto_y = ARRIBA + alto - SOLAPE_PAR.get(par, SOLAPE)
            v.update({"desplazar": True, "fondoArriba": fondo(clave, par), "separacion": SEP,
                      "imagen": f"marryto/material/{img}", "caja": [(1080 - ancho) // 2, ARRIBA, ancho],
                      "imgAspecto": round(asp, 4), "textoY": texto_y, "textoTam": TAM, "textoMargen": [60, 60]})
            if previo.get("frenteY") and previo.get("inicio") == desde:
                v.update({k: previo[k] for k in ("frenteY", "ojosY", "ojosX")})
        d[clave] = v
        print(clave, f"{desde}–{hasta} a 1x = {dur} s", "frente", v.get("frenteY"))
    ruta.write_text(json.dumps(d, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
