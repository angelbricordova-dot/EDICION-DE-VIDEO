"""Marryto diciembre 51–66 (11-dic): config en videos.json (claves d51…d66).

Mismo formato que 32–49 (diciembre32.py): imagen sobre una banda de color desde y 190, márgenes ≥ 100 px, título
en Cocogoose pisando 20 px su borde y su video bajado debajo. Reglas que se aplican desde el principio:
- **No se ve NUNCA cómo empieza a reaccionar ni el final** (11-dic, Marryto, lo repite desde el día 1): cada tramo
  empieza con la cara ya en pleno gesto y acaba antes de que relaje la cara o vaya a apagar la cámara (medido a 5 cuadros/s).
- Fondo de la banda: gris #262526 detrás de imágenes claras; blanco detrás de las oscuras (38-39, 11-dic: "ponlo en
  blanco para que haga más contraste").
- Reacción completa con cámara rápida (≤ 1,6x) dentro de la canción del Short.
- 51-52: el ejemplo es un Short del propio Marryto ("Lee esto"); Doc: en el 1. "Mamá" → PAPÁ y letras de otro color.
- 65-66: el bruto trae 4 tomas; se usan las que cuentan las diferencias (2.ª morada y 2.ª roja).

    python3 scripts/marryto/material_dic51.py && python3 scripts/marryto/diciembre51.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from diciembre19 import AGUA, VOVO, base, enlazar  # noqa: E402,F401

RAIZ = Path(__file__).resolve().parents[2]
P = RAIZ / "public/marryto"
SHORT = {"51-52": "LgDrdzHpzMk", "53-54": "dTRoYpQkG7w", "55-56": "yyozLR8WzZo", "57-58": "CJWBhchq9g0",
         "59-60": "iV3YcuwPEVw", "61-62": "_4d2AUzfYiA", "63-64": "2Zhp_aQWDz4", "65-66": "kwQbUsQMJlQ"}
# canción de cada Short (buscar_cancion.py, 11-dic con el .rar de Alejandro): 51-52 y 61-62 Celular do vovô (0,96),
# 59-60 AGUA (0,94); el resto son canciones que no tenemos → el audio del propio Short (es solo música).
# 63-64 y 65-66 llevan la misma ("uno, dos, tres… soba que soba"). 16-dic: 63-64 con la canción completa (la mandó
# Alejandro, empieza igual que el Short), 8,0 s: acaba en el hueco tras "echa un balón" (la regla de 8 s máximo).
PROPIO = {par: (f"marryto/audio/md{par}.mp3", 0.0) for par in ("53-54", "55-56", "65-66")}
CANCION = {"51-52": VOVO, "61-62": VOVO, "59-60": AGUA, **PROPIO, "57-58": ("marryto/audio/md57-58-nivel.mp3", 0.0)}  # 57-58 venía bajo (−16 LUFS): subido a −11
CANCION["63-64"] = ("marryto/audio/canciones/soba-que-soba.mp3", 0.0)
# 63: en el bruto la cara normal llega hasta 2,2 s y relaja en 9,8 s → 7,4 s (hueco de la canción tras el primer "balón")
DUR_CLAVE = {"d63": 7.4}
DUR = {"51-52": 7.03, "61-62": 7.03, "59-60": 7.31, "53-54": 5.38, "55-56": 6.24, "57-58": 5.15, "63-64": 8.0, "65-66": 6.73}
# 53-54, Doc "Atento al zoom": en el Short la cámara hace un zoom in suave y progresivo (medido con ORB sobre la pared:
# ×1,0 → ×1,3–1,4 en 5 s). 12-dic, Alejandro: "va haciendo un zoom in smooth progresivo, solo hiciste un zoom y ya" →
# su video de ×1,15 a ×1,6 durante todo el video, anclado en los ojos (proxy 1800×3200 del 4K para que no pierda nitidez)
ZOOM = {"53-54": (1.15, 1.6)}
CARGADOR = "Toca 2 veces y mira\npor el agujero del cargador"
AGITA = "Toca 2 veces y\nagita el móvil"
OBJETIVO = "Toca 2 veces y\nencuentra el\núltimo objetivo"  # 14-dic: en 2 líneas largas se cortaba al subirlo a YT
DIF = "Encuentra las\n4 diferencias"
# clave: (par, título, (desde, hasta) del bruto). Primera toma = morada (Vikings) salvo 55-56/59-60/63-64 (roja primero).
VIDEOS = {
    "d51": ("51-52", "", (1.2, 8.2)),             # morada: mano en la barbilla, cuenta, sorpresa, señala
    "d52": ("51-52", "", (12.6, 22.6)),           # roja: ya con la sorpresa (hasta 12,4 cara normal) → corazón → manos juntas
    "d53": ("53-54", "El profesor:", (2.9, 10.0)),     # morada: 12-dic, ya con la cara 😯 y las dos manos a los lados de la cabeza
    "d54": ("53-54", "El profesor:", (14.0, 22.6)),    # roja: ya con las manos en la cabeza (cabe a 1,6x en 5,38 s)
    "d55": ("55-56", "Yo viendo 3:", (2.4, 10.6)),     # roja: ya contando con los dedos
    "d56": ("55-56", "Yo viendo 3:", (14.4, 23.7)),    # morada: cabeza ladeada, cuenta, mueca
    "d57": ("57-58", "", (0.4, 8.6)),             # morada: con la gorra, se la quita (lo esconde en el pelo)
    "d58": ("57-58", "", (11.0, 19.2)),           # roja: cara de pillo, "shh", se encoge de hombros
    "d59": ("59-60", CARGADOR, (4.0, 12.4)),      # roja: ya mirando por el agujero
    "d60": ("59-60", CARGADOR, (18.0, 27.9)),     # morada: mirando → sorpresa → grito
    "d61": ("61-62", AGITA, (1.4, 9.8)),          # morada: ya sonriendo al móvil, lo agita
    "d62": ("61-62", AGITA, (12.6, 21.5)),        # roja: desde la cara de sorpresa
    "d63": ("63-64", OBJETIVO, (2.25, 9.65)),     # roja: mano a la barbilla, cuenta con los dedos, 😮 (16-dic: 7,4 s a 1x)
    "d64": ("63-64", OBJETIVO, (13.6, 21.6)),     # morada: desde el grito, toques, cuenta, mano abierta (16-dic: 8 s a 1x)
    "d65": ("65-66", DIF, (10.2, 18.7)),          # morada (2.ª toma): cuenta 1-2-3-4
    "d66": ("65-66", DIF, (37.8, 45.8)),          # roja (2.ª toma): cuenta y manos a la cabeza
}
ANCHO = {"51-52": 580, "53-54": 880, "55-56": 760, "57-58": 640, "59-60": 700, "61-62": 660, "63-64": 760, "65-66": 880}
# 14-dic: lo que pide Marryto en el bruto (65 jugando a la Play en un sofá / 66 abrazado a una chica pelirroja), imágenes de
# Gemini de Alejandro con 3 diferencias (diferencias_dic65.py); una imagen distinta para cada video
IMAGEN_CLAVE = {"d65": "dic-65.jpg", "d66": "dic-66.jpg"}
ARRIBA = 190
SOLAPE = 20
TAM = 64
TAM_PAR = {"59-60": 56}
FONDO = "#262526"
FONDO_PAR = {"61-62": "#fff", "65-66": "#fff"}  # 61-62 imagen oscura (Luffy); 65-66 pedido por Alejandro (14-dic)
SEP = 70
VEL_MAX = 1.6


def aspecto(img):
    from PIL import Image
    im = Image.open(P / f"material/{img}")
    return im.height / im.width


def main():
    ruta = RAIZ / "src/marryto/videos.json"
    d = json.loads(ruta.read_text())
    for clave, (par, titulo, (desde, hasta)) in VIDEOS.items():
        img = IMAGEN_CLAVE.get(clave, f"dic-{par}.jpg")
        if enlazar(clave, par) is False or not (P / f"material/{img}").exists():
            print(clave, "falta material")
            continue
        cancion = CANCION.get(par, AGUA)
        dur = DUR_CLAVE.get(clave, DUR.get(par, 7.31))
        if par not in CANCION:
            print(clave, "AVISO: canción provisional (AGUA) hasta tener el Short")
        v = base("19", desde, hasta, dur, cancion, titulo)
        v["short"] = SHORT[par]
        if v["velocidad"] > VEL_MAX:
            print(clave, "AVISO velocidad", v["velocidad"])
        tam = TAM_PAR.get(par, TAM)
        asp = aspecto(img)
        ancho = ANCHO[par]
        alto = round(ancho * asp)
        texto_y = ARRIBA + alto - SOLAPE
        v.update({"desplazar": True, "fondoArriba": FONDO_PAR.get(par, FONDO), "separacion": SEP,
                  "imagen": f"marryto/material/{img}", "caja": [(1080 - ancho) // 2, ARRIBA, ancho],
                  "imgAspecto": round(asp, 4), "textoY": texto_y, "textoTam": tam, "textoMargen": [60, 60]})
        if par in ZOOM:
            v.update({"zoomProg": list(ZOOM[par]), "proxyHD": True})
        previo = d.get(clave, {})
        if previo.get("frenteY") and previo.get("inicio") == desde:
            v.update({k: previo[k] for k in ("frenteY", "ojosY", "ojosX")})
        d[clave] = v
        print(clave, f"{desde}–{hasta} a {v['velocidad']}x = {dur} s", "imagen", ancho, "→", ARRIBA + alto,
              "frente", v.get("frenteY"))
    ruta.write_text(json.dumps(d, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
