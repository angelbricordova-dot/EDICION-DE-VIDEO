"""Isma rCastro · "El próximo álbum de Bad Bunny es The Rock" (4-dic): guion de tiempos + mezcla.

Escenas ancladas a las palabras de su voz (whisper, `public/isma/palabras.json`), estilo de sus referencias: cortes
rápidos entre su cara y el material a pantalla completa, subtítulo de una palabra en mayúsculas (Anton) con las
palabras clave en color, título gigante "THE ROCK" con golpe. Remotion lee src/isma/guion.json; la mezcla
(voz + efectos de Mixkit, −14 LUFS) va a public/isma/mezcla.wav.

    python3 scripts/isma/guion.py <transcripcion.json>
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts/comun"))
from sintesis import SR, Mezcla  # noqa: E402

P = RAIZ / "public/isma"
DUR = 21.8
ROJO, AMARILLO = "#FF2E3B", "#FFD21F"
CLAVE = {"bad bunny": ROJO, "benito": ROJO, "benito?": ROJO, "pruebas": AMARILLO, "teoría.": AMARILLO, "look": AMARILLO,
         "gorra,": AMARILLO, "historia": AMARILLO, "contexto.": AMARILLO, "álbum": AMARILLO, "proyecto": AMARILLO}

ESCENAS = [
    {"tipo": "cara", "ini": 0.0, "fin": 1.54, "zoom": [1.14, 1.04]},
    {"tipo": "cara", "ini": 1.54, "fin": 3.02, "zoom": [1.26, 1.18]},                      # corte con zoom: "ni se los quería adelantar"
    {"tipo": "tarjeta", "ini": 3.02, "fin": 5.10, "img": "benito-gorra.jpg", "ancho": 1000},               # "el próximo álbum de Bad Bunny"
    {"tipo": "rock", "ini": 5.10, "fin": 6.92, "img": "concierto-soda.jpg", "the": 5.86, "rock": 6.30},
    {"tipo": "cara", "ini": 6.92, "fin": 8.04, "zoom": [1.0, 1.06]},
    {"tipo": "tarjeta", "ini": 8.04, "fin": 10.8, "img": "img3.jpg", "ancho": 880},          # "las pruebas suficientes"
    {"tipo": "cara", "ini": 10.8, "fin": 12.14, "zoom": [1.2, 1.12]},
    {"tipo": "cubrir", "ini": 12.14, "fin": 15.0, "img": "img2.jpg", "zoom": [1.0, 1.22], "origen": "52% 50%"},  # nuevo look
    {"tipo": "tarjeta", "ini": 15.0, "fin": 16.38, "img": "gorra-cerca.jpg", "ancho": 790},  # "con esta gorra"
    {"tipo": "historias", "ini": 16.38, "fin": 18.7,
     "tarjetas": [["historia-soda.jpg", 16.38], ["historia-pixies.jpg", 16.9], ["historia-witt.jpg", 17.55]]},
    {"tipo": "cara", "ini": 18.7, "fin": DUR, "zoom": [1.04, 1.14]},                       # "¿qué esperas…?"
]
# efectos (pocos y que se entiendan): barrido al entrar el material, golpe en ROCK, pop en cada historia
SFX = [("barrido-2", 3.0, 0.32), ("barrido-1", 8.0, 0.3), ("barrido-2", 12.1, 0.28), ("aire-1", 14.98, 0.25),
       ("pop-1", 5.86, 0.35), ("golpe-2", 6.28, 0.6), ("pop-2", 16.38, 0.3), ("pop-2", 16.9, 0.3), ("pop-2", 17.55, 0.3)]


def leer(ruta):
    x = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ruta), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(x, np.float32).astype(np.float64)


def main():
    tr = json.load(open(sys.argv[1]))
    pal = [[w[0].strip(), w[1], w[2]] for s in tr for w in s["w"]]
    palabras = []
    i = 0
    while i < len(pal):
        p, a, b = pal[i]
        if p.lower() == "bad" and i + 1 < len(pal):  # "BAD BUNNY" junto
            p, b = "Bad Bunny", pal[i + 1][2]
            i += 1
        if p.lower() in ("the", "rock."):  # lo dice el título gigante
            i += 1
            continue
        palabras.append({"p": p.strip(".,¿?").upper(), "ini": round(a, 2), "fin": round(b, 2), "color": CLAVE.get(p.lower(), "#fff")})
        i += 1
    (RAIZ / "src/isma/guion.json").write_text(json.dumps({"duracion": DUR, "escenas": ESCENAS, "palabras": palabras}, ensure_ascii=False, indent=1))
    m = Mezcla(DUR)
    voz = leer(P / "voz.wav")
    m.poner(0, voz, 1.0)
    for nombre, t, g in SFX:
        m.poner(t, leer(RAIZ / f"public/comun/sfx/mixkit/{nombre}.mp3"), g)
    m.masterizar(P / "mezcla.wav")
    print(len(palabras), "palabras")


if __name__ == "__main__":
    main()
