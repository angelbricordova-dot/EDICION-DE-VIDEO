"""Marryto diciembre 105–120 (21-dic): config en videos.json (claves d105…d120).

Igual que 95–104 (diciembre95.py): imagen sobre la banda (blanca el 1.º de cada par, negra el 2.º), título Cocogoose
pisando 20 px y su video debajo; tramos a 1x medidos a 5 cuadros/s; 8 s justos cuando la canción y la reacción lo dan.
Formatos distintos (copiados del Short):
- 111-112 "Ingrese el código": su video a pantalla completa (quieto), título arriba y los números 1–9 encima (`capa`).
  Doc: "el codigo que sea 2247".
- 113-114 "Solo los hombres entenderán 😭": su video a pantalla completa con el título (señala, chitón, saluda) y al
  golpe, los aviones Invierno/Verano (`outro`), como el Short.

    python3 scripts/marryto/material_dic105.py && python3 scripts/marryto/diciembre105.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from diciembre19 import base, enlazar  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
P = RAIZ / "public/marryto"
SHORT = {"105-106": "RIvrcT76GzA", "107-108": "Yo_k8mfuE40", "109-110": "EZXTUD-7UA4", "111-112": "MuvFfZSNmlw",
         "113-114": "3v2bb9xuEg8", "115-116": "JRp1iXp-DEk", "117-118": "5My41Lf87Yk", "119-120": "f2sV0CNt3H4"}
# canciones (.rar de Alejandro, 21-dic; buscar_cancion.py + whisper + espectro):
# - 105-106, 117-118, 119-120: "Soba que soba" desde el 0,0 s (0,94–0,98) → la completa, 8,0 s.
# - 107-108 y 115-116: "y entiende, entiende corazón" (0,97–0,99); la versión más larga es la del Short 107-108 (6,8 s).
# - 111-112 (22-dic, la mandó Alejandro): "Dreamcore" (sped up) desde el 55,85 s (0,94) → md111-112-dreamcore.mp3;
#   111 acaba en el punto más bajo (7,3 s); 112 en 6,7 s (empieza cuando ya sube la mano).
# - 109-110 (instrumental) y 113-114 ("You Spin Me Round"): su propio audio, solo música, a −11 LUFS.
SOBA8 = ("marryto/audio/canciones/soba-que-soba.mp3", 0.0)
CORAZON = ("marryto/audio/md107-108-nivel.mp3", 0.0)
CANCION = {"105-106": SOBA8, "117-118": SOBA8, "119-120": SOBA8, "107-108": CORAZON, "115-116": CORAZON,
           "109-110": ("marryto/audio/md109-110-nivel.mp3", 0.0), "111-112": ("marryto/audio/md111-112-dreamcore.mp3", 0.0),
           "113-114": ("marryto/audio/md113-114-nivel.mp3", 0.0)}
DUR = {"105-106": 8.0, "117-118": 8.0, "119-120": 8.0, "107-108": 6.8, "115-116": 6.8, "109-110": 6.17,
       "111-112": 7.3, "113-114": 7.05}
DUR_CLAVE = {"d112": 6.7, "d119": 6.9, "d115": 6.65}
DIF = "Encuentra las\n4 diferencias"
OJOS = "Toca 2 veces y cierra\nlos ojos al 80%"
OBJETO = "Toca 2 veces para\nencontrar el 5º objeto"  # 23-dic (Fernando): "pon 5º objeto que hay 5"
GIRA = "Toca 2 veces y\ngira el móvil 🔄"
TOMATES = "Cuántas fresas hay?"  # 22-dic: antes tomates; Alejandro pidió fresas (fresas_119.mjs)
CODIGO = "Ingrese el código\n2247"
HOMBRES = "Solo los hombres\nentenderán 😭"
# (par, título, (desde, hasta de la reacción limpia en el bruto)); el tramo final sale de la duración de la canción
VIDEOS = {
    "d105": ("105-106", "", (1.8, 9.8)),  # 21-dic: acaba en la sonrisa grande, antes de relajarla  # roja: mano en la barbilla mirando arriba, cuenta, 😮, señala sonriendo
    "d106": ("105-106", "", (13.6, 21.6)),       # Inter: piensa, cuenta con los dedos, 😮, señala con las dos manos
    "d107": ("107-108", DIF, (9.2, 18.0)),       # 22-dic: en 18,1 relaja la cara → acaba en 18,0  # Inter (habla hasta 8,1): cuenta los dedos, 😮 con la mano abierta
    "d108": ("107-108", DIF, (29.4, 38.6)),      # roja (habla hasta 28,2): ✌️ pensando, 😮 con la mano abierta
    "d109": ("109-110", OJOS, (2.65, 8.82)),     # 23-dic (Fernando): que se vea el doble toque; empieza al subir la mano (2,7)      # Inter: entorna los ojos, 😮, señala sonriendo
    "d110": ("109-110", OJOS, (12.6, 18.77)),    # 23-dic (Fernando): que se vea el doble toque (mano en 13,3)  # roja: entorna los ojos, 😮, puños sonriendo
    "d111": ("111-112", CODIGO, (1.1, 8.4)),     # Inter: señala arriba con las dos manos, manos, brazos, puños
    "d112": ("111-112", CODIGO, (10.35, 17.05)),  # 22-dic: empezaba antes de tiempo → desde que sube la mano  # roja: señala arriba, manos, se encoge
    "d113": ("113-114", HOMBRES, (1.65, 5.25)),  # 22-dic: acaba cuando la palma tapa la cámara (5,22)  # roja: señala arriba, chitón, saluda con la mano
    "d114": ("113-114", HOMBRES, (9.85, 13.45)),  # 22-dic: la palma tapa la cámara en 13,45  # Inter: señala arriba con las dos manos, chitón, mano abierta
    "d115": ("115-116", OBJETO, (3.3, 9.95)),    # 22-dic: en 10,1 va a apagar la cámara → acaba en 9,95  # Inter: barbilla, señala la pantalla, 😮, saluda sonriendo
    "d116": ("115-116", OBJETO, (11.6, 20.3)),   # roja: dedo en la sien, barbilla, señala, 😮, sonrisa
    "d117": ("117-118", GIRA, (1.6, 9.6)),       # roja: móvil a la cara y lo gira, 😮, se tapa la frente
    "d118": ("117-118", GIRA, (14.3, 22.3)),     # Inter: gira el móvil, ojos abiertos, sonrisa
    "d119": ("119-120", TOMATES, (0.3, 7.2)),    # 23-dic: desde 7,4 se acerca a la cámara → acaba en 7,2  # Inter: barbilla, cuenta con los dedos, manos, sonrisa
    "d120": ("119-120", TOMATES, (10.5, 18.5)),  # roja: mano en la mejilla, ✌️, manos, 😮, sonrisa
}
# 113-114: su parte dura 3,6 s y acaba con la palma tapando la cámara, como el Short (allí la palma tapa en 3,5 s y
# los aviones entran en 3,65 s); luego los aviones a todo el ancho, como en el Short, hasta el final de la música
CORTE_HOMBRES = 3.6
# 107-108 (22-dic): una imagen para cada video, A|B lado a lado (diferencias_dic107.py, fondo del color de su banda)
IMAGEN_CLAVE = {"d107": "dic-107.jpg", "d108": "dic-108.jpg"}
ANCHO = {"105-106": 580, "107-108": 920, "109-110": 900, "115-116": 780, "117-118": 860, "119-120": 820}
ARRIBA = 190
SOLAPE = 20
SOLAPE_PAR = {"115-116": -30}  # 22-dic: imagen entera; el título va debajo para no tapar la etiqueta "gafas"
TAM = 64
# 23-dic (Fernando): "el fondo negro oscuro no, hazlo como antes que era más grisáceo" → #262526 (el gris de 24-49);
# y si la imagen es blanca, la banda clara lleva un color pálido para que contraste (105 rosa, 115 amarillo)
BLANCO, NEGRO = "#fff", "#262526"
CLARO_CLAVE = {"d105": "#FFD9D6", "d115": "#FFF2B3"}


def fondo(clave, par):
    """18-dic (Fernando): en cada par, el primer video con la banda de arriba BLANCA y el segundo NEGRA."""
    if clave in CLARO_CLAVE:
        return CLARO_CLAVE[clave]
    return BLANCO if clave[1:] == par.split("-")[0] else NEGRO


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
        especial = par in ("111-112", "113-114")
        img = IMAGEN_CLAVE.get(clave, f"dic-{par}.jpg")
        if not especial and not (P / "material" / img).exists():
            print(clave, "falta la imagen", img)
            continue
        parte = CORTE_HOMBRES if par == "113-114" else dur
        if parte > hasta - desde + 0.01:
            print(clave, f"AVISO: la canción ({parte} s) es más larga que la reacción limpia ({hasta - desde:.2f} s)")
        desde = round(hasta - parte, 3)  # se queda el final de la reacción (el remate)
        v = base("19", desde, hasta, dur, cancion, titulo)
        v["short"] = SHORT[par]
        previo = d.get(clave, {})
        if par == "111-112":
            v.update({"velocidad": 1, "sinImagen": True, "videoFijo": True, "textoY": 240, "textoTam": 66,
                      "textoMargen": [100, 100], "capa": "marryto/material/dic-111-112-numeros.png"})
        elif par == "113-114":
            v.update({"velocidad": 1, "sinImagen": True, "videoFijo": True, "textoY": 250, "textoTam": 72,
                      "textoMargen": [100, 100], "audio": None,
                      "outro": {"desde": CORTE_HOMBRES, "dur": round(dur - CORTE_HOMBRES, 2), "audioTodo": cancion[0],
                                "fotos": [{"src": "marryto/material/dic-113-114-aviones.png", "t": 0, "texto": "",
                                           "asp": round(1920 / 1080, 4)}]}})
        else:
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
