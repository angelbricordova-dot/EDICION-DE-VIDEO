"""Monólogo "el miedo a no ser suficiente" (IMG_4154): copia exacta del estilo del reel de referencia (30-nov).

Referencia (public/monologo/material/referencia.mp4, 720×1280, 58,4 s), medida:
- Vertical 9:16 con el plano horizontal en una franja central (filas 353–878 de 1280 → 1080×788 en y=530 sobre
  1920), arriba y abajo negro. Tono oscuro, cálido y contrastado.
- Subtítulos de una palabra (o dos si la primera es corta: "a tener,", "tú no", "Y entonces"), amarillo #E0B72E,
  sans negrita (Montserrat 700), pequeños, con sombra suave, al lado de la persona; cambian con cada palabra.
- Música: "Present" seguida desde 63,75 s, sin ducking, ~4–5 dB por debajo de la voz. −14 LUFS.

    python3 scripts/monologo/montaje.py   → out/monologo/monologo.mp4 (1080×1920, 30 fps)
"""
import json
import re
import subprocess
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
P = RAIZ / "public/monologo"
OUT = RAIZ / "out/monologo"
SR = 48000
INI = 4.85  # su toma: empieza a hablar en 5,0 s ("Creo…")
MUSICA_DESDE = 63.75  # donde la usa la referencia
W, H = 1080, 1920
BANDA_Y, BANDA_H = 530, 788
CROP_X = 237  # recorte 986×720 de su plano 1280×720, centrado en su cara (x≈730)
TEXTO_X, TEXTO_Y = 845, 860
# como la referencia: "a tener,", "no tiene", "la vida", "tú no", "para darle", "tu mayor", "Y entonces", "un buen",
# "tus sueños", "a su lado", "está bien", "que el", "O preguntarle"; pero "Es", "de", "Cuando" van solas
CORTAS = {"a", "la", "el", "un", "una", "y", "o", "tú", "tu", "tus", "que", "no", "su", "para", "está", "mi"}


def palabras():
    d = json.loads((P / "transcripcion.json").read_text())
    ws = [[w.strip(), a - INI, b - INI] for s in d for w, a, b, p in s["w"] if w.strip()]
    # "Deja de ir" → "dejas ir" (lo que dice de verdad, como en la referencia)
    for i in range(len(ws) - 1):
        if ws[i][0] == "Deja" and ws[i + 1][0] == "de":
            ws[i][0] = "Dejas"
            ws[i + 1][0] = ""
        if ws[i][0] == "parezca":
            ws[i][0] = "aparezca"
    ws = [w for w in ws if w[0]]
    # puntuación y mayúsculas de la referencia (mismo guion): se alinean las palabras y se copian
    import difflib
    ref = [w.strip() for s in json.loads((P / "transcripcion-referencia.json").read_text()) for w, *_ in s["w"] if w.strip()]
    base = lambda x: re.sub(r"[^\wáéíóúñü]", "", x.lower())
    sm = difflib.SequenceMatcher(a=[base(w[0]) for w in ws], b=[base(x) for x in ref], autojunk=False)
    for tag, i0, i1, j0, j1 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i1 - i0):
                ws[i0 + k][0] = ref[j0 + k]
    if ws and ws[0][0][0].islower():
        ws[0][0] = ws[0][0][0].upper() + ws[0][0][1:]
    return ws


def grupos(ws):
    """Una palabra por cartel; si es corta se une a la siguiente (como "a tener," o "Y entonces")."""
    out, i = [], 0
    while i < len(ws):
        g = [ws[i]]
        while (g[-1][0].lower().strip(",.?¿") in CORTAS and not re.search(r"[,.?]$", g[-1][0]) and i + 1 < len(ws)
               and len(g) < 2):
            i += 1
            g.append(ws[i])
        out.append((" ".join(x[0] for x in g), g[0][1], g[-1][2]))
        i += 1
    return out


def ass(ruta, carteles, dur):
    def ts(x):
        x = max(0.0, x)
        return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
    cab = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Palabra,Montserrat Thin,50,&H002EB7E0,&H002EB7E0,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,0,1.6,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    for k, (tx, a, b) in enumerate(carteles):
        fin = carteles[k + 1][1] if k + 1 < len(carteles) else min(dur, b + 0.6)
        ev.append(f"Dialogue: 0,{ts(a)},{ts(fin)},Palabra,,0,0,0,,{{\\pos({TEXTO_X},{TEXTO_Y})}}{tx}")
    ruta.write_text(cab + "\n".join(ev) + "\n")


def leer(ruta, ss=0.0, t=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(ss), "-i", str(ruta)] + (["-t", str(t)] if t else []) + \
          ["-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def db(x):
    return 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-9)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    ws = palabras()
    dur = round(ws[-1][2] + 0.45, 2)  # como la referencia: acaba nada más terminar de hablar
    carteles = grupos(ws)
    ass(P / "palabras.ass", carteles, dur)
    print(len(carteles), "carteles · duración", dur, "s")
    # sonido: su voz limpia + "Present" seguida desde 63,75 s, ~4,5 dB por debajo de la voz, sin ducking
    voz_wav = P / "_voz.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(INI), "-t", str(dur), "-i", str(P / "material/IMG_4154.MOV"),
                    "-map", "0:a:0", "-af", "highpass=f=80,afftdn=nf=-30,acompressor=threshold=-24dB:ratio=3:attack=8:release=120:makeup=3",
                    "-ac", "2", "-ar", str(SR), str(voz_wav)], check=True)
    voz = leer(voz_wav)
    voz_wav.unlink()
    n = len(voz)
    mus = leer(P / "material/Present_4.mp3", MUSICA_DESDE, dur + 1)[:n]
    mus = np.pad(mus, ((0, n - len(mus)), (0, 0)))
    # nivel de su voz cuando habla
    habla = np.concatenate([voz[int(a * SR):int(b * SR)] for _, a, b in ws if b > a])
    g = 10 ** ((db(habla) - 4.5 - db(mus)) / 20)
    x = voz + mus * g
    f = int(0.03 * SR)
    x[:f] *= np.linspace(0, 1, f)[:, None]
    f = int(0.6 * SR)
    x[-f:] *= np.linspace(1, 0, f)[:, None]
    tmp = P / "_mezcla.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", str(tmp)],
                   input=x.astype(np.float32).tobytes(), check=True)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(tmp), "-af", "loudnorm=I=-14:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    mezcla = P / "mezcla.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-af",
                    f"volume={-14 - float(m['input_i']):.2f}dB,alimiter=limit=0.84:level=false", str(mezcla)], check=True)
    tmp.unlink()
    # imagen: franja 1080×788 en negro, tono oscuro cálido como la referencia, palabras encima
    subs = str(P / "palabras.ass")
    vf = (f"crop=986:720:{CROP_X}:0,scale=1080:{BANDA_H}:flags=lanczos,"
          "eq=contrast=1.08:brightness=0.0:saturation=0.9:gamma=1.04,"
          "colorbalance=rs=0.05:gs=0.01:bs=-0.06:rm=0.03:bm=-0.03,"
          "vignette=angle=PI/5,"
          f"pad={W}:{H}:0:{BANDA_Y}:black,setsar=1,"
          f"subtitles={subs}:fontsdir={P / 'fuentes'},format=yuv420p")
    destino = OUT / "monologo.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(INI), "-t", str(dur), "-i", str(P / "material/IMG_4154.MOV"),
                    "-i", str(mezcla), "-map", "0:v:0", "-map", "1:a", "-vf", vf, "-r", "30",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-maxrate", "12M", "-bufsize", "24M",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(destino)], check=True)
    print("listo", destino)


if __name__ == "__main__":
    main()
