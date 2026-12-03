"""Marryto diciembre 1–18 (2-dic): config en videos.json (claves d1…d18), imágenes de arriba y proxies por video.

- Imagen de arriba: recorte a 1:1 de la miniatura 1080×1920 del Short (nítida); 13–14 las diferencias con las
  imágenes de Gemini (diferencias_dic.py).
- Tramo de cada toma elegido a ojo (hojas de 2 cuadros/s): empieza ya actuando, acaba antes de que se acerque a
  la cámara. Duración = la canción del Short (seguida, sin repetir ni empalmar).
- Música: el audio del propio Short (public/marryto/audio/md<par>.mp3).

    python3 scripts/marryto/diciembre.py
"""
import json
import os
import subprocess
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parents[2]
P = RAIZ / "public/marryto"
# par: (id del Short, recorte en la miniatura (x0,y0,x1,y1) o imagen propia, título bajo la imagen, tomas (inicio A, inicio B))
PARES = {
    "1-2": ("E1QRTHOriJ8", ("dic-1-2-titulo.png",) * 2, "Yo al darme cuenta:", (4.5, 19.8)),
    "3-4": ("Wwpvx3eFrdc", ("dic-3-4-alta.jpg",) * 2, "Toca 2 veces y cierra\nlos ojos al 80%", (1.5, 12.0)),  # 3-dic: 3 empieza ya con la cara puesta
    # 3-dic: la foto de la libreta venía cortada (NOTAR) → rehecha entera en HD (animales_dic.mjs) y con título
    "5-6": ("wZ1w7VpsrQk", ("dic-5-6-hd.png",) * 2, "Dale 2 Toques\npara encontrarlos", (0.6, 13.6)),  # 6: empieza ya riéndose
    "7-8": ("Yiw9PyNHMkQ", (205, 130, 875, 659), "", (2.0, 14.3)),
    "9-10": ("WHch06HaomA", (298, 60, 782, 713), "", (2.0, 15.6)),  # 10: la 2.ª vez que apunta arriba
    "11-12": ("_7ZFRxmGKio", ("dic-11-12-alta.jpg",) * 2, "Toca 2 veces y comprueba\nsi es 1 imagen o 2", (2.6, 12.0)),
    "13-14": ("FAWbjH6AZdY", ("dif-santa.jpg", "dif-grinch.jpg"), "Encuentra las 4 diferencias", (16.0, 35.0)),
    "15-16": ("WgMiK7XmRDw", (93, 69, 985, 572), "X: quieres dinero?\nYo: 😅", (1.4, 14.6)),
    "17-18": ("afXJpL7NKHU", (231, 80, 849, 659), "Toca 2 veces y gira 🔄\nel móvil", (4.4, 20.6)),
}

# pares con la imagen flotando (todos menos 13-14; 3-4 desde la 7.ª ronda con su foto en alta)
FLOTA = {"1-2", "3-4", "5-6", "7-8", "9-10", "11-12", "15-16", "17-18"}
SEP_PELO = 130  # frenteY mide la frente; el pelo sube 100–150 px más
# 2-dic (3.ª ronda): "la reacción está cortada al final": la reacción COMPLETA (de la hoja a 2 cuadros/s), en 5–7 s
# con cámara rápida (máx. 1,6x); si no cabe ni así, se deja completa aunque pase de 7 s. video: (desde, hasta, velocidad)
COMPLETA = {
    "d4": (13.45, 21.7, 1.38),  # 7.ª ronda: empieza ya tocando la cámara; 3-dic: 5,98 s para acabar en la pausa de AGUA
    "d7": (1.2, 11.6, 1.5), "d8": (13.9, 25.0, 1.6), "d10": (15.6, 23.6, 1.6), "d12": (12.4, 24.6, 1.6),
    "d15": (1.4, 11.2, 1.45), "d16": (14.0, 24.5, 1.6), "d17": (2.0, 10.2, 1.4), "d18": (16.8, 26.6, 1.6),
}
# 10: "que dure 5 segundos"; 17: sin el final en que va a la cámara a apagarla; 18: empieza tocando el móvil con los dedos.
# Canción completa original (la mandó él) para que no se repita: (archivo, segundo donde empieza lo del Short),
# medido con scripts/marryto/buscar_cancion.py (coincidencia 0,94–0,99, sin desfase)
CANCION = {
    "7-8": ("se-me-nota.mp3", 43.238), "11-12": ("grandpas-cell-phone.mp3", 16.859),
    "15-16": ("super-funk.mp3", 26.084), "17-18": ("agua-nivelada.mp3", 30.126),  # agua.mp3 suena 9 dB más bajo que el Short → copia nivelada
    # 3-dic: el audio del Short 3-4 trae las voces y el "AAAAHHH" de los de las instrucciones → la canción limpia (AGUA,
    # coincidencia 0,94); 5-6 y 13-14 también con la canción completa (Celular do vovô, 0,96) por si acaso
    "3-4": ("agua-nivelada.mp3", 30.126), "5-6": ("grandpas-cell-phone.mp3", 16.859), "13-14": ("grandpas-cell-phone.mp3", 16.859),
}
# duración para acabar en una pausa de la canción completa (huecos.py): AGUA 36,12 s → 5,99; Celular do vovô 22,78 → 5,92
DURA = {"3-4": 5.99, "5-6": 5.92, "13-14": 5.92}
# 3-dic: "la foto es muy pequeña, hazla más grande sin tapar nada; si tapas, baja": ancho de la imagen y su video bajado
# lo justo (bajarVideo) para que la frente quede a SEP_PELO del título; arriba, el mismo video desenfocado
GRANDE = {"3-4": 800, "5-6": 1000, "11-12": 1000, "17-18": 900}
TAM = {"11-12": 66}


def dur(ruta):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(ruta)],
                                capture_output=True, text=True).stdout)


def nivelar_agua():
    """agua.mp3 (la de noviembre) está a −18 LUFS y el Short a −9: copia +9,3 dB con limitador, sin tocar la original."""
    c = P / "audio/canciones"
    if not (c / "agua-nivelada.mp3").exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(c / "agua.mp3"), "-af", "volume=9.3dB,alimiter=limit=0.95:level=false",
                        "-b:a", "256k", str(c / "agua-nivelada.mp3")], check=True)


def main():
    nivelar_agua()
    ruta = RAIZ / "src/marryto/videos.json"
    d = json.loads(ruta.read_text())
    for par, (short, rec, titulo, inicios) in PARES.items():
        a, b = [int(x) for x in par.split("-")]
        cancion = P / f"audio/md{par}.mp3"
        dc = DURA.get(par) or round(dur(cancion) - 0.03, 2)
        for k, (n, ini) in enumerate(((a, inicios[0]), (b, inicios[1]))):
            clave = f"d{n}"
            prox = P / f"proxies/v{clave}.mp4"
            if not prox.exists():
                os.link(P / f"proxies/vd{par}.mp4", prox)  # enlace duro: no ocupa más disco
            if isinstance(rec[0], str):
                img = f"marryto/material/{rec[k]}"
                im = Image.open(P / "material" / rec[k])
            else:
                im = Image.open(P / f"shorts/{short}-oardefault.jpg").convert("RGB").crop(rec)
                im.save(P / f"material/dic-{par}.jpg", quality=95)
                img = f"marryto/material/dic-{par}.jpg"
            w, h = im.size
            ancho = GRANDE[par] if par in GRANDE else 1080 if par == "13-14" else (720 if h > w else 1000) if isinstance(rec[0], str) else min(1000, round(w * 1.25))
            x0 = (1080 - ancho) // 2
            asp = round(h / w, 4)
            y_txt = 30 + round(ancho * asp) + 20
            v = d.get(clave, {})
            v.update({
                "estilo": "superpuesto", "short": short, "rojo": "", "recorte": [0, 0, 1080, 1920], "bajar": 0,
                "desplazar": True, "separacion": 40, "inicio": ini, "fin": round(ini + dc, 2), "duracion": dc,
                "titulo": titulo, "sinTexto": not titulo, "audio": f"marryto/audio/md{par}.mp3", "audioDesde": 0,
                "imagen": img, "caja": [x0, 30 if ancho < 1080 else 0, ancho], "imgAspecto": asp, "textoY": y_txt,
                "textoTam": 72, "coco": True, "caraX": 540, "caraY": 900, "caraAncho": 300, "bajarVideo": 90,  # que no le tape el pelo
            })
            if par in FLOTA:
                # 2-dic: "no veo la necesidad de ponerle ese fondo blanco": la imagen flota sobre su video a pantalla
                # completa, como el Short; se encoge lo justo para quedar encima de su pelo
                v.update(desplazar=False, sinBanda=True, separacion=SEP_PELO, zoomMax=1)  # (1-2: ver abajo)
                v.pop("fondoArriba", None)
                v.pop("bajarVideo", None)
                if par in GRANDE and v.get("frenteY"):
                    tam = TAM.get(par, 72)
                    lineas = titulo.count("\n") + 1 if titulo else 0
                    bruto = max(30 + ancho * asp, (y_txt + lineas * tam * 1.12 + 8) if titulo else 0)
                    v["bajarVideo"] = max(0, round(bruto + SEP_PELO - v["frenteY"]))
            elif ancho < 1080:
                v["fondoArriba"] = "#fff"
            if clave in COMPLETA:
                desde, hasta, vel = COMPLETA[clave]
                durv = round((hasta - desde) / vel, 2)
                v.update(inicio=desde, fin=hasta, duracion=durv, velocidad=vel, audioBucle=durv > dc and par not in CANCION)
            else:
                v.pop("velocidad", None)
                v["audioBucle"] = False
            if par in CANCION:
                v.update(audio=f"marryto/audio/canciones/{CANCION[par][0]}", audioDesde=CANCION[par][1], audioBucle=False)
            d[clave] = v
            print(clave, par, f"{ini}–{v['fin']} ({dc} s)", img.split("/")[-1], ancho, asp)
    for n in ("d11", "d12"):
        d[n]["textoTam"] = TAM["11-12"]  # 3-dic: "las letras e imagen un poco más grandes" (antes 58)
    for n in ("d1", "d2"):
        # "la imagen más grande": un poco de zoom anclado arriba (su cara baja) y menos margen con el pelo
        d[n].update(zoomMax=1.15, separacion=60)
    for n in ("d13", "d14"):
        d[n]["bajarVideo"] = 130
    ruta.write_text(json.dumps(d, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
