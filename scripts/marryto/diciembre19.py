"""Marryto diciembre 19–31 (6-dic): config en videos.json (claves d19…d31) y proxies por video.

Reglas que se aplican (docs/marryto.md, lista de control):
- ZONA SEGURA nueva (audio de Fernando, 5-dic; public/marryto/referencia/zona-segura.png): todo entre x 48–1034 e
  y 244–1428, y de y 778 hacia abajo solo hasta x 882. La imagen empieza en y 244–260 y acaba hacia y 780–840.
- 8-dic: el encaje se copia del Short original (ENCAJE): sin relleno desenfocado y, salvo 20-21, sin fondo blanco.
- Reacción completa con cámara rápida (≤ 1,6x) y el video acaba en una pausa de la canción.
- Música = la del Short: 22–29 AGUA limpia desde 30,126 s; 30–31 Celular do vovô desde 16,859 s; 19–21 la del
  Short 19 ("Llegó Kevin White…"), que es la del 20-21 pero más larga.
- 19 (Gamer / No Gamer) es una composición de video (material_dic19.py → m19-comp.mp4) con las etiquetas encima.

    python3 scripts/marryto/diciembre19.py
"""
import json
import os
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parents[2]
P = RAIZ / "public/marryto"
ARRIBA, LIMITE_Y, ANCHO_ABAJO = 260, 778, 684  # zona segura
SEP_PELO = 130
TAM = 64
AGUA = ("marryto/audio/canciones/agua-nivelada.mp3", 30.126)
VOVO = ("marryto/audio/canciones/grandpas-cell-phone.mp3", 16.859)
KEVIN = ("marryto/audio/canciones/kevin-wai.mp3", 10.091)  # 8-dic: la canción completa que mandó (= audio del Short 19, coincidencia 0,94)
# clave: (par, imagen, título, (desde, hasta) del bruto, duración = pausa de la canción, canción)
VIDEOS = {
    "d20": ("20-21", "dic-20-21.jpg", "Toca doble en\nel mejor", (2.5, 11.7), 6.85, KEVIN),  # 9-dic: empieza ya tocándose la sien (sin el cambio de cara)
    "d21": ("20-21", "dic-20-21.jpg", "Toca doble en\nel mejor", (14.45, 22.9), 6.85, KEVIN),  # 9-dic: ya con la mano en la barbilla
    "d22": ("22-23", "dic-22-23.mp4", "Toca 2 veces y\ncierra los ojos al 80%", (3.5, 12.6), 5.99, AGUA),
    "d23": ("22-23", "dic-22-23.mp4", "Toca 2 veces y\ncierra los ojos al 80%", (16.35, 24.9), 7.31, AGUA),  # 8-dic: en 16,0 aún tiene la mano delante; al final mira abajo y va a apagar
    "d24": ("24-25", "dic-24-25.jpg", "Toca 2 veces\nen el más listo", (1.7, 12.0), 7.31, AGUA),  # 8-dic: ya apuntando arriba; antes de ir a apagar  # 12,5: ya sale la toma del Milan
    "d25": ("24-25", "dic-24-25.jpg", "Toca 2 veces\nen el más listo", (13.2, 23.9), 7.31, AGUA),  # 8-dic: antes de ir a apagar; 9-dic: empieza más tarde
    "d26": ("26-27", "dic-26-27.jpg", "Toca 2 veces\ny gira el móvil", (2.7, 14.2), 7.31, AGUA),
    "d27": ("26-27", "dic-26-27.jpg", "Toca 2 veces\ny gira el móvil", (19.6, 30.6), 7.31, AGUA),  # 9-dic: ya con la cara de sorpresa
    "d30": ("30-31", "dif-duende-marco.png", "Encuentra las\n3 diferencias", (14.5, 25.0), 7.03, VOVO),
    "d31": ("30-31", "dif-playa-marco.png", "Encuentra las\n3 diferencias", (38.5, 46.6), 7.03, VOVO),
}
SHORT = {"19": "g7qiBD_AeLg", "20-21": "zwbJX78eHpk", "22-23": "T4kOGRNheys", "24-25": "JGxWlSuSC1k", "26-27": "O_UPB4IIowY",
         "28-29": "y3qSBbqqluI", "30-31": "ktB4uUw49J4"}
# 8-dic (Alejandro: "encájalo como el video original"): cuánto mide la imagen en cada par, copiado del Short
#   "ancha": como el Short 20-21, la foto casi a todo el ancho con su borde blanco y su video debajo (sin hueco)
#   ancho en px: como 22-27, su video a pantalla completa SIN moverlo y la imagen flotando encima, sin fondo; el
#   texto pisa el borde de abajo de la imagen (como en el Short) y nunca le llega a los ojos
ENCAJE = {"20-21": "ancha", "22-23": (790, 260), "24-25": (720, 180, 0), "26-27": (700, 190, 25), "30-31": "marco"}  # (ancho, arriba[, solape])
# 9-dic (Marryto, grabación del chat): márgenes reales ≈ 100 px a los lados y ≈ 190 arriba ("NO esto" al recuadro estrecho de
# 135 / 270); el texto NO pisa la imagen (24-25: debajo, "no se ve la mano del 4"; 26-27: solo 25 px) y no se achica
# ("más pequeño no"): la imagen sube. solape = px que el texto pisa la imagen (sin él, el texto acaba 40 px por debajo)
# 8-dic (2.ª): 26-27 un pelín más arriba (a Marryto no le gusta que le tapen tanto el pelo); 30-31 "marco": A | B grandes
# juntas arriba con borde azul (como el Short de 13-14) y su video bajado lo justo para no taparle el pelo ni la cara
AZUL = "#5DC8F5"
ARRIBA_ANCHA, ANCHO_ANCHA, SEP_ANCHA = 200, 900, 70  # 9-dic (Marryto): "un toque más de espacio de izquierda a derecha, que no esté al
# límite; no pasa nada si se ve el fondo blanco" (la de 30 px de borde se salía de la zona segura)
# 10-dic (Alejandro): 24-27 mejor con el fondo gris oscuro / negro en vez de blanco
FONDO_PAR = {"24-25": "#262526", "26-27": "#262526"}
SOBRE_TEXTO = 40  # el texto acaba 40 px por debajo de la imagen (en el Short 20-50 px)
TAM_PAR = {"22-23": 56}  # "cierra los ojos al 80%" en una línea sin entrar en los botones de la derecha
# 28-29: pastillas del color de su camiseta (Doc: "pon los colores dependiendo el color de la camiseta")
# 9-dic: 28 acaba en 9,1 (en 9,3 ya se acerca a apagar la cámara) y su letra negra lleva borde blanco
PASTILLAS = {"d28": ((1.5, 9.1), "#FFD21F", "#111"), "d29": ((12.0, 20.6), "#D7191F", "#fff")}
BORDE = {"d28": "#fff"}


# como el Short (Mano/Pie arriba … Frente), cada una en la zona segura y sin taparle la cara (frente ≈ 820–835,
# cara de x ≈ 360 a 720, barbilla ≈ 1250): a la derecha solo por encima de y 778 o por debajo de la barbilla
FICHAS = [{"texto": "Mano", "y": 470, "izq": 80}, {"texto": "Pie", "y": 470, "der": 80}, {"texto": "Codo", "y": 700, "izq": 110},
          {"texto": "Nariz", "y": 650, "der": 110}, {"texto": "Rodilla", "y": 940, "izq": 80}, {"texto": "Frente", "y": 1180, "izq": 110},
          {"texto": "Barbilla", "y": 1320, "der": 220}]


def enlazar(clave, par):
    prox = P / f"proxies/v{clave}.mp4"
    if not (P / f"proxies/vd{par}.mp4").exists():
        print(clave, "falta el bruto", par)
        return False
    if not prox.exists():
        os.link(P / f"proxies/vd{par}.mp4", prox)


def aspecto(nombre):
    if nombre.endswith(".mp4"):
        return 710 / 1080  # dic-22-23.mp4 es 1080×710
    im = Image.open(P / "material" / nombre)
    return im.height / im.width


def base(par, desde, hasta, dur, cancion, titulo):
    return {"estilo": "superpuesto", "short": SHORT[par], "rojo": "", "recorte": [0, 0, 1080, 1920], "bajar": 0, "desplazar": False,
            "separacion": SEP_PELO, "inicio": desde, "fin": hasta, "duracion": dur, "velocidad": round((hasta - desde) / dur, 3),
            "titulo": titulo, "sinTexto": not titulo, "audio": cancion[0], "audioDesde": cancion[1], "audioBucle": False,
            "coco": True, "caraX": 540, "caraY": 900, "caraAncho": 300, "textoTam": TAM, "zoomMax": 1}


def main():
    ruta = RAIZ / "src/marryto/videos.json"
    d = json.loads(ruta.read_text())
    previos = {k: d.get(k, {}) for k in list(VIDEOS) + list(PASTILLAS) + ["d19"]}
    for clave, (par, img, titulo, (desde, hasta), dur, cancion) in VIDEOS.items():
        if not (P / "material" / img).exists():
            print(clave, "falta", img)
            continue
        if enlazar(clave, par) is False:
            continue
        asp = aspecto(img)
        v = base(par, desde, hasta, dur, cancion, titulo)
        tam = TAM_PAR.get(par, TAM)
        lineas = titulo.count("\n") + 1
        alto_texto = lineas * tam * 1.18
        if ENCAJE[par] == "marco":
            ancho, arriba = 1080, 0
            alto = round(ancho * asp)
            texto_y = alto + 16
            v.update({"desplazar": True, "fondoArriba": AZUL, "separacion": SEP_ANCHA})
        elif ENCAJE[par] == "ancha":
            ancho, arriba = ANCHO_ANCHA, ARRIBA_ANCHA
            alto = round(ancho * asp)
            texto_y = arriba + alto + 12
            # banda blanca (el borde blanco de la foto, como en el Short) y su video justo debajo de la foto
            v.update({"desplazar": True, "fondoArriba": "#fff", "separacion": SEP_ANCHA})
        else:
            ancho, arriba, *solape = ENCAJE[par]
            alto = round(ancho * asp)
            texto_y = round(arriba + alto + SOBRE_TEXTO - alto_texto) if not solape else arriba + alto - solape[0] + (8 if solape[0] == 0 else 0)
            # 10-dic (Marryto: "prefiero que pongas el fondo en blanco o en negro, para que se vea mejor el vídeo… con todos
            # en general"): banda blanca hasta el final de la imagen, como el 20 aprobado, y su video bajado debajo
            v.update({"desplazar": True, "fondoArriba": FONDO_PAR.get(par, "#fff"), "separacion": SEP_ANCHA})
        v.update({"imagen": f"marryto/material/{img}", "caja": [(1080 - ancho) // 2, arriba, ancho], "imgAspecto": round(asp, 4),
                  "textoY": texto_y, "textoTam": tam, "textoMargen": [60, 60]})
        fin = texto_y + alto_texto
        frente = previos[clave].get("frenteY")
        if frente:
            v.update(frenteY=frente, ojosY=previos[clave]["ojosY"], ojosX=previos[clave]["ojosX"])
        d[clave] = v
        print(clave, par, f"{desde}–{hasta} a {v['velocidad']}x = {dur} s", img, ancho, "imagen", arriba, "→", arriba + alto, "texto", texto_y, "→", round(fin),
              "ojos", v.get("ojosY"))
    for clave, ((desde, hasta), fondo, color) in PASTILLAS.items():
        enlazar(clave, "28-29")
        v = base("28-29", desde, hasta, 7.31, AGUA, "Dale like a este\nvídeo sin usar:")
        v.update({"sinImagen": True, "textoY": 262, "textoMargen": [80, 80], "pastillasFondo": fondo, "pastillasColor": color, "fichas": FICHAS})
        if clave in BORDE:
            v["pastillasBorde"] = BORDE[clave]
        for k in ("frenteY", "ojosY", "ojosX"):
            if k in previos[clave]:
                v[k] = previos[clave][k]
        d[clave] = v
        print(clave, f"{desde}–{hasta} a {v['velocidad']}x")
    # 19: Gamer (Milan, se ríe) | No Gamer (amarilla, frustrado) debajo del cartel, como el Short; 7,83 s = el Short entero
    enlazar("d19", "19")
    d["d19"] = {"estilo": "superpuesto", "short": SHORT["19"], "rojo": "", "recorte": [0, 0, 1080, 1920], "bajar": 0, "desplazar": False,
                "separacion": 40, "caraX": 540, "caraY": 900, "caraAncho": 300, "sinTexto": True, "sinImagen": True, "coco": True,
                "inicio": 0.6, "fin": 8.43, "duracion": 7.83, "titulo": "",
                "outro": {"desde": 0, "dur": 7.83, "video": "marryto/material/m19-comp.mp4", "audioTodo": "marryto/audio/md19.mp3",
                          "letras": [{"t": 0, "y": 1108, "x": 270, "texto": "Gamer", "tam": 62}, {"t": 0, "y": 1108, "x": 705, "texto": "No Gamer", "tam": 62}]}}
    ruta.write_text(json.dumps(d, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
