"""Marryto diciembre 95–104 (17-dic): config en videos.json (claves d95…d104).

Igual que 81–94 (diciembre81.py): imagen sobre banda gris desde y 190, título Cocogoose pisando 20 px y su video debajo.
- Tramos a 1x (sin cámara rápida ni lenta), medidos a 5 cuadros/s: ni la cara normal del arranque ni el final.
- **8 s justos** cuando la reacción da para ello (16-dic: "que dure 8 segundos máximo" = 8 s, no menos); si no, lo que
  dé la reacción limpia y la canción acaba en un hueco.
- 99-100 "gira el móvil": empieza cuando ya está girando el teléfono (como pidió en el 72).

    python3 scripts/marryto/material_dic95.py && python3 scripts/marryto/diciembre95.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from diciembre19 import AGUA, VOVO, base, enlazar  # noqa: E402,F401

RAIZ = Path(__file__).resolve().parents[2]
P = RAIZ / "public/marryto"
SHORT = {"95-96": "CpF3k0LYzdM", "97-98": "qNsGh_0QU1g", "99-100": "3Lbh-41IpOY", "101-102": "0CCzhg_kyy8",
         "103-104": "DN8Ix6dHhGk"}
# canciones (.rar de Alejandro, 18-dic; buscar_cancion.py + whisper + espectro):
# - 99-100 y 101-102: "Soba que soba" desde el 0,0 s (0,94) → la completa, 8,0 s (acaba en el hueco tras "echa un balón").
# - 103-104: "y entiende, entiende corazón" desde el inicio; su Short es la versión más larga que tenemos (6,50 s).
# - 95-96 y 97-98: canciones instrumentales que no tenemos completas → el audio de su propio Short (solo música).
# Los tres a −11 LUFS (-nivel). Si Alejandro manda las canciones completas, pasar a 8 s.
SOBA8 = ("marryto/audio/canciones/soba-que-soba.mp3", 0.0)
CANCION = {"99-100": SOBA8, "101-102": SOBA8, "95-96": ("marryto/audio/md95-96-nivel.mp3", 0.0),
           "97-98": ("marryto/audio/md97-98-nivel.mp3", 0.0), "103-104": ("marryto/audio/md103-104-nivel.mp3", 0.0)}
DUR = {"99-100": 8.0, "101-102": 8.0, "95-96": 6.05, "97-98": 6.1, "103-104": 6.5}
# 102: su reacción limpia dura 7,35 s (antes de 11,05 cara normal, después de 18,4 va a apagar) → la canción hasta el
# hueco tras el primer "echa un balón" (7,4 s), como el 63 en su primera versión.
CANCION_CLAVE = {"d102": (SOBA8, 7.35)}
ZOOM = {}
TUYO = "¿Cuál es el TUYO?"
ERROR = "Toca dos veces\ny encuentra\nel ERROR 🙄"  # 3 líneas: cabe en la zona segura
GIRA = "Toca 2 veces y\ngira el móvil 🔄"  # partido así para la zona segura
LISTO = "Toca 2 veces\nen el más listo"
OCHOS = "Cuántos 8 veis?"
# (par, título, (desde, hasta de la reacción limpia en el bruto)); el tramo final sale de la duración de la canción
VIDEOS = {
    "d95": ("95-96", TUYO, (1.4, 9.4)),        # amarilla: dedos arriba pensando, barbilla, chasquido, sonrisa chula
    "d96": ("95-96", TUYO, (11.8, 19.0)),      # roja: dedos arriba, barbilla, se encoge, 😮, mira arriba con el dedo (19,2 ya mira a la cámara)
    "d97": ("97-98", ERROR, (1.0, 7.9)),  # 19-dic: acaba en la sonrisa forzada, antes de ir a apagar       # roja: manos arriba pensando, dedos a la cara, 😮, sonrisa forzada
    "d98": ("97-98", ERROR, (10.3, 18.3)),     # amarilla: barbilla, cabeza ladeada, pensando, sonrisa forzada
    "d99": ("99-100", GIRA, (1.0, 9.0)),       # amarilla: ya girando el móvil, 😮, señala, se ríe
    "d100": ("99-100", GIRA, (11.0, 19.0)),    # roja: girando el móvil, ojos abiertos, lo gira otra vez, mueca, sonríe
    "d101": ("101-102", LISTO, (1.5, 9.5)),    # roja: dedo en la sien, pensando, señala, ✌️ sonriendo
    "d102": ("101-102", LISTO, (11.05, 18.4)),  # 19-dic: acaba con el puño y la sonrisa, antes de ir a apagar  # amarilla: barbilla, ojos arriba, cuenta 3 dedos, sonríe
    "d103": ("103-104", OCHOS, (0.8, 8.1)),  # 19-dic: acaba en la sonrisa, antes de ir a apagar    # amarilla: barbilla, cuenta con los dedos, 😮, sonrisa
    "d104": ("103-104", OCHOS, (10.4, 18.4)),  # roja: cuenta con los dedos, ojos abiertos, grita con las manos
}
SINCRO = {}
ANCHO = {"95-96": 820, "97-98": 820, "99-100": 800, "101-102": 880, "103-104": 760}
ARRIBA = 190
SOLAPE = 20
TAM = 64
TAM_PAR = {}
FONDO = "#262526"
FONDO_PAR = {}
# 18-dic, Fernando (por Alejandro): "a partir de ahora haz uno con el fondo blanco y otro con el fondo negro" → en cada
# par, el primer video (una camiseta) con la banda de arriba BLANCA y el segundo (la otra camiseta) NEGRA.
BLANCO, NEGRO = "#fff", "#000"


def fondo(clave, par):
    return BLANCO if clave[1:] == par.split("-")[0] else NEGRO
SEP = 70
VEL_MAX = 1.6


def aspecto(par):
    from PIL import Image
    im = Image.open(P / f"material/dic-{par}.jpg")
    return im.height / im.width


def main():
    ruta = RAIZ / "src/marryto/videos.json"
    d = json.loads(ruta.read_text())
    for clave, (par, titulo, (desde, hasta)) in VIDEOS.items():
        if enlazar(clave, par) is False or not (P / f"material/dic-{par}.jpg").exists():
            print(clave, "falta material")
            continue
        cancion = CANCION.get(par, AGUA)
        dur = DUR.get(par, 7.31)
        if clave in CANCION_CLAVE:
            cancion, dur = CANCION_CLAVE[clave]
        if par not in CANCION:
            print(clave, "falta la canción")
            continue
        if dur > hasta - desde + 0.01:
            print(clave, f"AVISO: la canción ({dur} s) es más larga que la reacción limpia ({hasta - desde:.2f} s)")
        desde = round(hasta - dur, 3)  # si la canción es más corta, se queda el final de la reacción (el remate)
        v = base("19", desde, hasta, dur, cancion, titulo)
        v["short"] = SHORT[par]
        if v["velocidad"] > VEL_MAX:
            print(clave, "AVISO velocidad", v["velocidad"])
        tam = TAM_PAR.get(par, TAM)
        asp = aspecto(par)
        ancho = ANCHO[par]
        alto = round(ancho * asp)
        texto_y = ARRIBA + alto - SOLAPE
        v.update({"desplazar": True, "fondoArriba": fondo(clave, par), "separacion": SEP,
                  "imagen": f"marryto/material/dic-{par}.jpg", "caja": [(1080 - ancho) // 2, ARRIBA, ancho],
                  "imgAspecto": round(asp, 4), "textoY": texto_y, "textoTam": tam, "textoMargen": [60, 60]})
        if par in ZOOM:
            v.update({"zoomProg": list(ZOOM[par]), "proxyHD": True})
        if clave in SINCRO:
            pts = SINCRO[clave] + [(dur, hasta)]
            tomas = []
            for (t0, b0), (t1, b1) in zip(pts, pts[1:]):
                f0, f1 = round(t0 * 60), round(t1 * 60)
                tomas.append({"desde": b0, "dur": round((f1 - f0) / 60, 4), "vel": round((b1 - b0) / (t1 - t0), 3)})
            v["tomas"] = tomas
            print(clave, "tramos", [(x["desde"], x["dur"], x["vel"]) for x in tomas])
        previo = d.get(clave, {})
        if previo.get("frenteY") and previo.get("inicio") == desde:
            v.update({k: previo[k] for k in ("frenteY", "ojosY", "ojosX")})
        d[clave] = v
        print(clave, f"{desde}–{hasta} a {v['velocidad']}x = {dur} s", "imagen", ancho, "→", ARRIBA + alto,
              "frente", v.get("frenteY"))
    ruta.write_text(json.dumps(d, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
