"""Marryto diciembre 67–80 (12-dic): config en videos.json (claves d67…d80).

Igual que 51–66 (diciembre51.py): imagen sobre banda desde y 190, título Cocogoose pisando 20 px y su video debajo.
- **No se ve NUNCA cómo empieza a reaccionar ni el final**: tramos elegidos con hojas a 2 cuadros/s y revisados a 5.
- 69-70, Doc "YO: 100%": tabla del cerebro redibujada con un círculo rojo en "M = 100%" y título "Yo: 100%".
- 73-74, Doc "NO HAGAS LA MISMA IMAGEN, pero parecida": escena propia en vectores (escena_seis_73.html → captura),
  un chico con el cartel de nueves 6 en un paseo de playa y más 6 escondidos (globo, torre, velero, caseta, señal…).

    python3 scripts/marryto/material_dic67.py && python3 scripts/marryto/diciembre67.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from diciembre19 import AGUA, VOVO, base, enlazar  # noqa: E402,F401

RAIZ = Path(__file__).resolve().parents[2]
P = RAIZ / "public/marryto"
SHORT = {"67-68": "T0hC0gYi8aU", "69-70": "5xyUCDh7crU", "71-72": "3m0fCt11na0", "73-74": "AZOP7cxRkJg",
         "75-76": "L0vS_A7XSe4", "77-78": "ZCM_gpSH-j8", "79-80": "ObC-cJLWQ3A"}
# canciones (buscar_cancion.py + whisper, 12-dic, .rar de Alejandro): 73-74 y 75-76 Celular do vovô (0,96);
# 71-72, 77-78 y 79-80 la de "uno, dos, tres… soba que soba" (la misma del 65-66, que es la más larga);
# 67-68 y 69-70 canciones que no tenemos → audio del propio Short (solo música), subido a −11 LUFS (venían a −14/−16)
SOBA = ("marryto/audio/md65-66.mp3", 0.0)
CANCION = {"73-74": VOVO, "75-76": VOVO, "71-72": SOBA, "77-78": SOBA, "79-80": SOBA,
           "67-68": ("marryto/audio/md67-68-nivel.mp3", 0.0), "69-70": ("marryto/audio/md69-70-nivel.mp3", 0.0)}
DUR = {"73-74": 7.03, "75-76": 7.03, "71-72": 6.73, "77-78": 6.73, "79-80": 6.73, "67-68": 5.48, "69-70": 5.17}
ZOOM = {}
MINE = "Si eres un jugador de\nMinecraft de verdad,\nencuentra el error.\nSolo 1% puede"
CIEN = "Yo: 100%"
GIRA = "Toca 2 veces y\ngira tu teléfono"
SEIS = "Cuántos 6 hay?\nYo veo 13"
OJOS = "Toca 2 veces y cierra\nlos ojos un 80%"
DINERO = "X: Quieres dinero??\nYo:"
ULTIMO = "Toca 2 veces y encuentra\nel último objeto"
# primera toma: roja en 67-68/73-74/77-78; amarilla en 69-70/71-72/75-76/79-80
VIDEOS = {
    "d67": ("67-68", MINE, (2.0, 9.3)),       # roja: ya con los ojos cerrados de listo, cara de listo, cuenta con las manos
    "d68": ("67-68", MINE, (12.0, 18.0)),     # amarilla: dedos en la sien, señala, se ríe
    "d69": ("69-70", CIEN, (0.9, 8.6)),       # amarilla: se señala la cabeza, presume
    "d70": ("69-70", CIEN, (10.4, 17.4)),     # roja: dedos en las sienes, presume
    "d71": ("71-72", GIRA, (2.6, 10.6)),      # amarilla: ya girando el móvil → 😮 mano en la cara
    "d72": ("71-72", GIRA, (13.0, 23.7)),     # roja: gira el móvil, se tapa la cara, grita
    "d73": ("73-74", SEIS, (1.5, 9.6)),       # roja: manos abiertas, cuenta, sonríe
    "d74": ("73-74", SEIS, (11.4, 19.8)),     # amarilla: dedos arriba, cuenta con los dedos
    "d75": ("75-76", OJOS, (0.6, 10.4)),      # amarilla: mano en la barbilla, entrecierra, 😮, señala
    "d76": ("75-76", OJOS, (13.9, 22.4)),     # roja: barbilla, ojos entrecerrados, grita
    "d77": ("77-78", DINERO, (1.4, 9.8)),     # roja: pensando, "shh", sonrisa forzada
    "d78": ("77-78", DINERO, (11.0, 21.2)),   # amarilla: pensando, grita, piensa, sonrisa forzada
    "d79": ("79-80", ULTIMO, (0.6, 9.8)),     # amarilla: barbilla, cuenta con los dedos, puños
    "d80": ("79-80", ULTIMO, (11.0, 20.8)),   # roja: barbilla, dedos en la cara, cuenta, sonríe
}
ANCHO = {"67-68": 600, "69-70": 640, "71-72": 880, "73-74": 640, "75-76": 760, "77-78": 880, "79-80": 720}
ARRIBA = 190
SOLAPE = 20
TAM = 64
TAM_PAR = {}
FONDO = "#262526"
FONDO_PAR = {}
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
        if par not in CANCION:
            print(clave, "AVISO: canción provisional (AGUA) hasta tener el Short")
        v = base("19", desde, hasta, dur, cancion, titulo)
        v["short"] = SHORT[par]
        if v["velocidad"] > VEL_MAX:
            print(clave, "AVISO velocidad", v["velocidad"])
        tam = TAM_PAR.get(par, TAM)
        asp = aspecto(par)
        ancho = ANCHO[par]
        alto = round(ancho * asp)
        texto_y = ARRIBA + alto - SOLAPE
        v.update({"desplazar": True, "fondoArriba": FONDO_PAR.get(par, FONDO), "separacion": SEP,
                  "imagen": f"marryto/material/dic-{par}.jpg", "caja": [(1080 - ancho) // 2, ARRIBA, ancho],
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
