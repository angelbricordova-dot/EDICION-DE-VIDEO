"""Marryto diciembre 81–94 (15-dic): config en videos.json (claves d81…d94).

Igual que 67–80 (diciembre67.py): imagen sobre banda gris desde y 190, título Cocogoose pisando 20 px y su video debajo.
- Tramos a 1x (sin cámara rápida ni lenta, máx. 8 s), medidos a 5 cuadros/s: ni la cara normal del arranque ni el final.
- Brutos sin voz (whisper): no hay instrucciones habladas de Marryto en este lote.
- 91-92 y 93-94 sin título (va dentro de la imagen). 93-94 redibujada en HD (material_dic81.py, triangulos()).

    python3 scripts/marryto/material_dic81.py && python3 scripts/marryto/diciembre81.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from diciembre19 import AGUA, VOVO, base, enlazar  # noqa: E402,F401

RAIZ = Path(__file__).resolve().parents[2]
P = RAIZ / "public/marryto"
SHORT = {"81-82": "IQ0F3rRvPbg", "83-84": "EyMAYXDRbLg", "85-86": "4V0KKAuapfQ", "87-88": "4vcTq1Ht0so",
         "89-90": "0FAH60goB4A", "91-92": "rZJ1THPLevU", "93-94": "qO7cuGQTfTk"}
# canciones (whisper + espectro de los Shorts del .rar, 15-dic): dos canciones, solo música (sin voces):
# - "uno, dos, tres… saca la pista para bailar… soba que soba" (81-82, 85-86, 93-94): la misma del 65-66 (0,90 desde el
#   principio); 81-82 y 85-86 duran 4,1 y 3,7 s en su Short → la versión larga md65-66.mp3 (6,73 s) desde el inicio;
#   93-94 entra 0,66 s más tarde → su propio audio (5,77 s) para que la toma 93 no llegue al final de su reacción.
# - "y entiende, entiende corazón" (83-84, 87-88, 89-90, 91-92): la más larga es la del 89-90 (6,32 s; 83-84 empieza igual,
#   0,99) → md89-90.mp3 desde el inicio para los cuatro.
SOBA = ("marryto/audio/md65-66.mp3", 0.0)
CORAZON = ("marryto/audio/md89-90-nivel.mp3", 0.0)  # bajada 2,1 dB (venía a −8,9 LUFS)
CANCION = {"81-82": SOBA, "85-86": SOBA, "93-94": ("marryto/audio/md93-94.mp3", 0.0),
           "83-84": CORAZON, "87-88": CORAZON, "89-90": CORAZON, "91-92": CORAZON}
DUR = {"81-82": 6.73, "85-86": 6.73, "93-94": 5.77, "83-84": 6.32, "87-88": 6.32, "89-90": 6.32, "91-92": 6.32}
# 15-dic, Alejandro: "el 93 termina antes, haz que dure un poquito más" → la versión larga de su canción (6,73 s)
# y la toma desde 0,8 s (ya mirando arriba con la mano en la cara) hasta 7,53 s (la sonrisa de después de hablar).
CANCION_CLAVE = {"d93": (SOBA, 6.73)}
ZOOM = {}
LISTO = "Toca 2 veces\nen el más listo"
OJOS = "Toca 2 veces y cierra\nlos ojos al 80%"
SEIS = "Cuántos 6 hay?"
DINERO = "X: Quieres dinero??\nYo:"
VIDEOS = {
    "d81": ("81-82", LISTO, (2.5, 9.23)),     # negra: barbilla entrecerrando, cuenta con los dedos, grita, se encoge
    "d82": ("81-82", LISTO, (14.2, 20.93)),   # azul: mano en la barbilla pensando, se encoge, habla (antes de ir a la cámara)
    "d83": ("83-84", OJOS, (2.3, 8.62)),      # azul: va a dar los toques, entrecierra los ojos, grita, se ríe
    "d84": ("83-84", OJOS, (12.5, 18.82)),    # negra: toques, entrecierra, grita, se gira riendo
    "d85": ("85-86", SEIS, (1.9, 8.63)),      # negra: dedos a la cara contando, 😮 (acaba antes de la mueca de relajarse)
    "d86": ("85-86", SEIS, (12.6, 19.33)),    # azul: cuenta con los dedos, mueca, cara de susto
    "d87": ("87-88", DINERO, (2.8, 9.12)),    # azul: tras el primer grito, barbilla, grita, sonrisa forzada
    "d88": ("87-88", DINERO, (12.9, 19.22)),  # negra: barbilla, grita señalando, se acerca con cara de susto
    "d89": ("89-90", OJOS, (1.7, 8.02)),      # negra: se frota los ojos, entrecierra, grita, se ríe señalando
    "d90": ("89-90", OJOS, (12.0, 18.32)),    # azul: toque, se acerca entrecerrando, grita, se ríe
    "d91": ("91-92", "", (1.2, 7.52)),        # azul: barbilla mirando arriba, señala, mueca
    "d92": ("91-92", "", (10.0, 16.32)),      # negra: dedo arriba, manos a la cabeza, mueca
    "d93": ("93-94", "", (0.8, 7.53)),        # negra: mira arriba contando, manos, se encoge, habla, sonrisa
    "d94": ("93-94", "", (12.2, 17.97)),      # azul: dedos en la boca contando, mueca de nervios
}
SINCRO = {}
ANCHO = {"81-82": 800, "83-84": 880, "85-86": 800, "87-88": 880, "89-90": 880, "91-92": 880, "93-94": 800}
ARRIBA = 190
SOLAPE = 20
TAM = 64
TAM_PAR = {}
FONDO = "#262526"
FONDO_PAR = {"83-84": "#fff", "85-86": "#fff"}  # 15-dic, Alejandro: fondo blanco en 83–86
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
