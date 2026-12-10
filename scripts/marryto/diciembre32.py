"""Marryto diciembre 32–50 (9-dic): config en videos.json (claves d32…d50).

Reglas de la tanda anterior (docs/marryto.md, 9-dic y 10-dic) que se aplican desde el principio:
- Imagen sobre una banda de color hasta su borde de abajo (10-dic, Marryto: "fondo blanco o negro… con todos en general";
  Alejandro: 24–27 "mejor gris / negro") y su video bajado debajo, con 70 px de aire entre el título y su frente.
- Márgenes de Marryto: ≥ 100 px a los lados y la imagen desde y 190; el título apenas pisa el borde de la imagen
  (como el 26, "así mejor los títulos") y nunca se achica.
- Empieza ya con la cara de video y acaba antes de que vaya a apagar la cámara o cambie de camiseta.
  10-dic: 34, 37, 40, 42–48 acababan aún con el gesto de ir a la cámara → 0,5–1 s antes; 41 empieza ya tocando la cámara.
- Reacción completa con cámara rápida (≤ 1,6x) dentro de la canción del Short: 32-33, 36-37, 40–47 AGUA limpia desde
  30,126 s (coincidencia 0,94–0,95); 34-35 y 38-39 Celular do vovô desde 16,859 s (0,96); 48-49 y 50 llevan una canción
  que no tenemos: su propio audio (48-49 en bucle, dura 5,4 s).
- 50: sketch "Lo que hacen mis primos pequeños…": su parte y, en un golpe de la música, el clip del hipopótamo y el
  cocodrilo del Short (con su título tapado); la música va apagada (paso bajo) hasta el corte y ahí "rompe" entera
  (instrucciones: "que la canción rompa en la transición, ponlo con letras que se vean bien").

    python3 scripts/marryto/material_dic32.py && python3 scripts/marryto/diciembre32.py
"""
import json
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from diciembre19 import AGUA, VOVO, base, enlazar  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
P = RAIZ / "public/marryto"
SHORT = {"32-33": "CmM4Ylrg7wk", "34-35": "SC6CQiSp_G4", "36-37": "gH3i50JfbPI", "38-39": "wGDJaYP7TCw", "40-41": "rxcz2EQForI",
         "42-43": "Hjv5TqMAEyY", "44-45": "JbOqHcz1k3Q", "46-47": "0Gr-1iJXdSw", "48-49": "KIy-Y5M-_eM", "50": "8KvNgcVfT9Y"}
PROPIO48 = ("marryto/audio/md48-49.mp3", 0.0)
SUPER = ("marryto/audio/canciones/super-funk.mp3", 26.084)  # 10-dic: la canción completa que mandó (= Short 48-49, coincidencia 0,94)
DOS = "Toca 2 veces\nsi ves 2 personas"
OJOS80 = "Toca 2 veces y\ncierra los ojos al 80%"
OJOS_UN = "Toca 2 veces y\ncierra los ojos un 80%"
# clave: (par, título, (desde, hasta) del bruto, duración, canción). A = primera toma del bruto, B = la segunda.
VIDEOS = {
    "d32": ("32-33", DOS, (0.5, 11.0), 7.31, AGUA),        # amarilla: mano en la barbilla → sorpresa → sonríe
    "d33": ("32-33", DOS, (13.5, 24.2), 7.31, AGUA),       # Milan: ya inclinado; acaba antes de levantarse (24,5)
    "d34": ("34-35", OJOS80, (1.0, 10.6), 7.03, VOVO),     # Milan: ya sonriendo; corazón con las manos
    "d35": ("34-35", OJOS80, (14.0, 25.2), 7.03, VOVO),    # amarilla: ya sentado de frente (12–13,5 se da la vuelta)
    "d36": ("36-37", DOS, (2.0, 10.3), 7.31, AGUA),        # amarilla: ya con la cara de "oh"
    "d37": ("36-37", DOS, (11.5, 22.3), 7.31, AGUA),       # Milan: manos juntas → manos en la cabeza
    "d38": ("38-39", "Toca 2 veces y\nagita el móvil", (2.6, 12.2), 7.03, VOVO),   # Milan: empieza ya riéndose con el móvil (11-dic: antes se veía empezar la reacción)
    "d39": ("38-39", "Toca 2 veces y\nagita el móvil", (17.4, 27.3), 7.03, VOVO),  # amarilla: empieza con la cara de sorpresa ya puesta (11-dic)
    "d40": ("40-41", OJOS_UN, (1.0, 11.1), 7.31, AGUA),    # amarilla
    "d41": ("40-41", OJOS_UN, (15.2, 24.6), 7.31, AGUA),   # Milan: mano en la barbilla
    "d42": ("42-43", DOS, (2.0, 12.6), 7.31, AGUA),        # Milan: mirando arriba
    "d43": ("42-43", DOS, (16.2, 24.1), 7.31, AGUA),       # amarilla: ya sorprendido (16,0 aún se está girando)
    "d44": ("44-45", "Toca 2 veces\nen el más listo", (1.0, 9.9), 7.31, AGUA),   # amarilla: mano en la cabeza, cuenta 1-2-3-4
    "d45": ("44-45", "Toca 2 veces\nen el más listo", (12.5, 23.3), 7.31, AGUA),  # Milan: barbilla, mira arriba
    "d46": ("46-47", OJOS_UN, (0.5, 11.5), 7.31, AGUA),    # Milan
    "d47": ("46-47", OJOS_UN, (13.0, 23.4), 7.31, AGUA),   # amarilla
    "d48": ("48-49", OJOS80, (0.5, 11.4), 7.31, SUPER),  # amarilla: con el móvil
    "d49": ("48-49", OJOS80, (13.6, 25.2), 7.31, SUPER),  # Milan
}
# ancho de la imagen (px): grande como en 24–27 (~600–670 px de alto); desde y 190, centrada; el título pisa SOLAPE px su borde
ANCHO = {"32-33": 700, "34-35": 680, "36-37": 680, "38-39": 700, "40-41": 760, "42-43": 860, "44-45": 720, "46-47": 820, "48-49": 880}
ARRIBA = 190
SOLAPE = 20
TAM = 64
TAM_PAR = {"34-35": 56, "40-41": 56, "46-47": 56, "48-49": 56}  # "cierra los ojos al 80%" en una línea
FONDO = "#262526"  # gris casi negro (10-dic, Alejandro)
FONDO_PAR = {"38-39": "#fff"}  # 11-dic, Marryto: blanco para más contraste
SEP = 70
TITULO50 = "Lo que hacen mis\nprimos pequeños\ncuando me ven en\nlugar de saludar"
CORTE50 = 3.8  # golpe fuerte de la música del Short (3,8 s): ahí entra el clip


def ff(*a):
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *a], check=True)


def aspecto(par):
    from PIL import Image
    im = Image.open(P / f"material/dic-{par}.jpg")
    return im.height / im.width


def material50():
    """Clip del Short (su corte es en 3,483 s; desde 3,52 para que no se cuele ni un cuadro del chico, 10-dic) a 60 fps y su música apagada hasta el corte nuestro y entera después."""
    ej = P / "shorts/dic/ej50.mp4"
    ff("-ss", "3.52", "-i", str(ej), "-t", "3.7", "-an", "-vf", "scale=1080:1920,fps=60", "-c:v", "libx264", "-crf", "15",
       "-preset", "fast", "-pix_fmt", "yuv420p", str(P / "material/d50-clip.mp4"))
    c = CORTE50
    ff("-i", str(ej), "-filter_complex",
       f"[0:a]asplit[a][b];[a]atrim=0:{c},lowpass=f=450,lowpass=f=450,volume=1.6,afade=t=in:d=0.05[x];"
       f"[b]atrim={c},asetpts=PTS-STARTPTS[y];[x][y]concat=n=2:v=0:a=1",
       "-c:a", "libmp3lame", "-q:a", "2", str(P / "audio/md50-rompe.mp3"))


def main():
    ruta = RAIZ / "src/marryto/videos.json"
    d = json.loads(ruta.read_text())
    previos = {k: d.get(k, {}) for k in list(VIDEOS) + ["d50"]}
    for clave, (par, titulo, (desde, hasta), dur, cancion) in VIDEOS.items():
        if enlazar(clave, par) is False or not (P / f"material/dic-{par}.jpg").exists():
            print(clave, "falta material")
            continue
        v = base("19", desde, hasta, dur, cancion, titulo)
        v["short"] = SHORT[par]
        if cancion is PROPIO48:
            v["audioBucle"] = True
        tam = TAM_PAR.get(par, TAM)
        asp = aspecto(par)
        ancho = ANCHO[par]
        alto = round(ancho * asp)
        texto_y = ARRIBA + alto - SOLAPE
        v.update({"desplazar": True, "fondoArriba": FONDO_PAR.get(par, FONDO), "separacion": SEP, "imagen": f"marryto/material/dic-{par}.jpg",
                  "caja": [(1080 - ancho) // 2, ARRIBA, ancho], "imgAspecto": round(asp, 4), "textoY": texto_y, "textoTam": tam,
                  "textoMargen": [60, 60]})
        if previos[clave].get("frenteY") and previos[clave].get("inicio") == desde:
            v.update({k: previos[clave][k] for k in ("frenteY", "ojosY", "ojosX")})
        d[clave] = v
        print(clave, f"{desde}–{hasta} a {v['velocidad']}x = {dur} s", "imagen", ancho, ARRIBA, "→", ARRIBA + alto,
              "texto", texto_y, "→", round(texto_y + 2 * tam * 1.18), "frente", v.get("frenteY"))
    # 50: sketch. Su parte (se da la vuelta, saluda "no, no", se encoge de hombros) hasta el golpe de 3,8 s y el clip
    enlazar("d50", "50")
    material50()
    v = base("19", 2.6, 2.6 + CORTE50, 7.38, ("marryto/audio/md50-rompe.mp3", 0.0), TITULO50)
    v.update({"short": SHORT["50"], "velocidad": 1, "sinImagen": True, "videoFijo": True, "textoY": 230, "textoTam": 66,
              "textoMargen": [100, 100], "audio": None,
              "outro": {"desde": CORTE50, "dur": round(7.38 - CORTE50, 2), "video": "marryto/material/d50-clip.mp4",
                        "audioTodo": "marryto/audio/md50-rompe.mp3",
                        "tapar": [{"t": 0, "x": 130, "y": 150, "w": 820, "h": 430}],
                        "letras": [{"t": 0, "y": 230 + round(4 * 66 * 1.18 / 2), "texto": TITULO50, "tam": 66}]}})
    d["d50"] = v
    ruta.write_text(json.dumps(d, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
