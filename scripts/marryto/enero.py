"""Marryto enero 1–12 (26-dic): brutos de diciembre reciclados EN ESPEJO (claves e1…e12 en videos.json).

Pedido de Fernando (audios del 25-dic): no graba brutos nuevos; cada video de enero reutiliza una toma de diciembre
invertida izquierda↔derecha (proxy `proxies/ve<n>.mp4` = hflip de la toma), con la imagen del Short de la instrucción
rehecha (Gemini de Alejandro; 5 y 12 en material_enero.py), otra banda de color pálido que la que tuvo y camisetas
alternas (nunca el mismo color dos seguidos). Shorts en `public/marryto/shorts/ene/ej<n>.mp4` (.rar de Alejandro).

    python3 scripts/marryto/material_enero.py && python3 scripts/marryto/enero.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from diciembre19 import base  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
P = RAIZ / "public/marryto"
SHORT = {1: "-Wf3b2bmsIE", 2: "O21vyeyZkVU", 3: "dNXcsT2UCTk", 4: "r_gAG6jGViI", 5: "oN-Do9FwhGY", 6: "WRdIZGM9OSo",
         7: "_okMycWlv3k", 8: "4BFPSwG5MJQ", 9: "qy8eWECSYRw", 10: "EV_81WM-tYw", 11: "oCTxTTlbOAg", 12: "VPsY4HGSEaw",
         13: "wC-dlurv50c", 14: "C3OXYrQvu0I", 15: "Z-Uvin2BXrE", 16: "K9NHeis4W6c"}
# Música: la del Short cuando es música y da para ≥ 5,9 s (1, 3, 4, 5, nivelada a −11 LUFS); "Soba que soba" (8, 9, 10,
# buscar_cancion.py 0,94); 2 = super-funk desde 26,084 s, 6 = grandpas desde 16,859 s, 12 = agua desde 30,126 s, recortadas y
# niveladas a −11 LUFS (me<n>-nivel.mp3); los Shorts de 2, 6, 7, 11 y 12 duran 3–4,9 s → canción completa de la biblioteca.
CANCION = {1: ("marryto/audio/me1-nivel.mp3", 0.0), 2: ("marryto/audio/me2-nivel.mp3", 0.0),
           3: ("marryto/audio/me3-nivel.mp3", 0.0), 4: ("marryto/audio/me4-nivel.mp3", 0.0),
           5: ("marryto/audio/me5-nivel.mp3", 0.0), 6: ("marryto/audio/me6-nivel.mp3", 0.0),
           7: ("marryto/audio/md111-112-dreamcore.mp3", 0.0), 8: ("marryto/audio/canciones/soba-que-soba.mp3", 0.0),
           9: ("marryto/audio/canciones/soba-que-soba.mp3", 0.0), 10: ("marryto/audio/canciones/soba-que-soba.mp3", 0.0),
           11: ("marryto/audio/md124-125-nivel.mp3", 0.0), 12: ("marryto/audio/me12-nivel.mp3", 0.0),
           # 13–16 (30-dic, con los Shorts): 13 y 15 = "Soba que soba" desde 0 (buscar_cancion 0,95); 16 = su propia
           # canción (5,2 s, nivelada a −11,4 → el video dura 5,2); 14: el Short dura 3,8 s y su música no está en la
           # biblioteca → dreamcore (como el 7, también "4º objeto")
           13: ("marryto/audio/canciones/soba-que-soba.mp3", 0.0), 14: ("marryto/audio/md111-112-dreamcore.mp3", 0.0),
           15: ("marryto/audio/canciones/soba-que-soba.mp3", 0.0), 16: ("marryto/audio/me16-nivel.mp3", 0.0)}
OBJ = "Toca 2 veces para\nencontrar el 4º objeto"
PERSONAS = "Toca 2 veces si\nves 2 personas"
# n: (toma de diciembre, camiseta, título, (desde, hasta) en el bruto, duración, banda)
VIDEOS = {
    1: ("d64", "morada", OBJ, (13.6, 19.5), 5.9, "#D6E9FF"),
    2: ("d79", "amarilla", OBJ, (1.8, 9.8), 8.0, "#FFD9D6"),
    3: ("d81", "negra", "Toca 2 veces para\nadivinar la respuesta", (2.5, 8.75), 6.25, "#FFF2B3"),
    4: ("d63", "granate", "Toca 2 veces y encuentra\nel 4º objetivo", (1.65, 7.6), 5.95, "#D4F5E4"),
    5: ("d91", "azul", "Yo: dije Rosa🤨", (1.2, 7.5), 6.3, "#E6DEFF"),
    6: ("d32", "amarilla", PERSONAS, (3.0, 11.0), 8.0, "#FFE3C2"),
    7: ("d116", "Inter", "Toca 2 veces y\nencuentra el 4º objeto", (13.5, 20.3), 6.8, "#FFD9D6"),
    8: ("d85", "negra", "Cuántos patitos hay?", (1.9, 8.63), 6.73, "#D6E9FF"),
    9: ("d121", "roja", "Cuántos 19 hay?\nYo veo 15", (1.4, 9.4), 8.0, "#D4F5E4"),  # 27-dic: hay 14 → "Yo veo 15"
    10: ("d123", "Inter", "Cuántos 7 hay?\nYo veo 17", (11.1, 19.1), 8.0, "#FFF2B3"),  # 28-dic: hay 16 (cartel 9, marcador, bandera, camiseta, 2 en su bufanda, bufanda de la valla, balón)
    11: ("d33", "Milan", PERSONAS, (13.5, 19.6), 6.1, "#D6E9FF"),  # desde 19,8 gira la cabeza
    12: ("d48", "amarilla", "Toca 2 veces y cierra\nlos ojos al 80%", (1.9, 9.9), 8.0, "#FFD9D6"),
    # 13–16 (29-dic): tomas no usadas en enero, camisetas alternas (12 amarilla → azul, roja, Inter, Milan)
    13: ("d86", "azul", "Cuántos 7 hay?\nYo veo 14", (12.6, 19.33), 6.73, "#E6DEFF"),  # hay 13: cartel 9, camiseta, cuadro, bolsa, caja
    14: ("d80", "roja", "Toca 2 veces y encuentra\nel 4º objeto", (12.69, 20.69), 8.0, "#D6E9FF"),  # sin manzana en la imagen
    15: ("d119", "Inter", "Cuántos 10 hay?\nYo veo 13", (0.3, 7.2), 6.9, "#FFF2B3"),  # hay 12: cartel 9, tienda, bolsa, trofeo
    16: ("d30", "Milan", "Encuentra las\n4 diferencias", (17.0, 22.2), 5.2, "#FFE3C2"),  # imagen: diferencias_ene16.py (3 cambios)
}
# 27-dic (Fernando): imágenes de cerca y más grandes → 2, 9 a 940 y 7 a 900 (su columna acaba en x 882)
ANCHO = {1: 820, 4: 820, 7: 900, 5: 900, 12: 860, 2: 940, 9: 940, 13: 940, 14: 820, 15: 940, 16: 986}  # 1, 4, 7: la columna de objetos a la derecha dentro de la zona segura (x ≤ 882 bajo y 778)
ANCHO_DEF = 860
ARRIBA, SOLAPE, TAM, SEP = 190, 20, 64, 70
SOLAPE_N = {1: -10, 4: -10, 14: -10}  # 27-dic: la última etiqueta de la columna llega abajo del todo → el título no la pisa


def aspecto(img):
    from PIL import Image
    im = Image.open(P / "material" / img)
    return im.height / im.width


def main():
    ruta = RAIZ / "src/marryto/videos.json"
    d = json.loads(ruta.read_text())
    for n, (toma, camiseta, titulo, (desde, hasta), dur, banda) in VIDEOS.items():
        clave = f"e{n}"
        img = f"ene-{n}.jpg"
        if not (P / f"proxies/v{clave}.mp4").exists() or not (P / "material" / img).exists():
            print(clave, "falta el proxy en espejo o la imagen")
            continue
        hasta = round(desde + dur, 3)
        SHORT_TMP = {"19": SHORT[n]}
        import diciembre19
        diciembre19.SHORT.update(SHORT_TMP)
        v = base("19", desde, hasta, dur, CANCION[n], titulo)
        asp = aspecto(img)
        ancho = ANCHO.get(n, ANCHO_DEF)
        alto = round(ancho * asp)
        v.update({"espejo": True, "tomaDiciembre": toma, "camiseta": camiseta, "desplazar": True, "fondoArriba": banda,
                  "separacion": SEP, "imagen": f"marryto/material/{img}", "caja": [(1080 - ancho) // 2, ARRIBA, ancho],
                  "imgAspecto": round(asp, 4), "textoY": ARRIBA + alto - SOLAPE_N.get(n, SOLAPE), "textoTam": TAM, "textoMargen": [60, 60]})
        previo = d.get(clave, {})
        if previo.get("frenteY") and previo.get("inicio") == desde:
            v.update({k: previo[k] for k in ("frenteY", "ojosY", "ojosX")})
        d[clave] = v
        print(clave, toma, camiseta, f"{desde}–{hasta} = {dur} s", "frente", v.get("frenteY"))
    ruta.write_text(json.dumps(d, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
