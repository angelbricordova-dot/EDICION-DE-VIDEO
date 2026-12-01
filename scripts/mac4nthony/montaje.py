"""Mac4nthony · prueba "el peor amigo": copia al 100 % del Short de referencia con su grabación (30-nov).

Su grabación (IMG_8830.MOV, 1080×1920 30 fps, sin sonido, 19 tomas pegadas) no tiene croma: se le recorta con
Robust Video Matting (RVM, onnx) y se pone sobre los fondos que hizo Alejandro con Gemini (public/mac4nthony/fondos).
Tiempos, textos y cortes = los de la referencia (medidos a 0,5 s). Música: "Dancin (Krono Remix)" desde 76,30 s,
seguida, como la referencia.

Personajes en su grabación: él = camiseta negra (0–110 s), el amigo = sudadera azul con gafas (110–183,7 s),
el profesor = americana negra (183,7–201 s).

    python3 scripts/mac4nthony/montaje.py   → out/mac4nthony/el-peor-amigo.mp4 (1080×1920, 30 fps)
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import onnxruntime as ort
from PIL import Image, ImageFilter

RAIZ = Path(__file__).resolve().parents[2]
P = RAIZ / "public/mac4nthony"
OUT = RAIZ / "out/mac4nthony"
V = Path("/mnt/user-data/uploads/0f8615df-bb7d-4a37-be07-4bff7267e047/IMG_8830.MOV")
W, H, FPS = 1080, 1920, 30
MUSICA_DESDE = 76.30
DUR = 53.4

# (desde, hasta en el video, qué, fondo u opciones, segundo de su grabación)
# 1-dic: cada toma arranca cuando empieza a mover la boca (boca.py; el texto sale justo al hablar), sin las partes
# en las que se acomoda o va a la cámara.
PLANOS = [
    (0.0, 1.2, "toma", "cuarto", 7.4),       # él jugando
    (1.2, 2.3, "toma", "cuarto", 111.4),     # el amigo jugando
    (2.3, 3.5, "toma", "cuarto", 10.0),       # él jugando
    (3.5, 4.4, "toma", "cuarto", 12.6),       # él se gira
    (4.4, 6.0, "toma", "cuarto", 123.5),     # amigo: ¿Qué pasa?
    (6.0, 10.0, "toma", "cuarto", 15.1),     # él: me acabo de acordar… examen
    (10.0, 12.0, "toma", "cuarto", 127.2),   # amigo: ¿Y qué?
    (12.0, 12.5, "toma", "cuarto", 39.9),    # él: Mmm (mano en la barbilla)
    (12.5, 14.5, "toma", "cuarto", 26.4),    # él: ¿No deberíamos empezar a estudiar?
    (14.5, 16.5, "toma", "cuarto", 132.9),   # amigo: Yo no voy a estudiar
    (16.5, 18.0, "toma", "cuarto", 34.2),    # él: ¿En serio?
    (18.0, 19.5, "toma", "cuarto", 139.1),   # amigo: Si bro
    (19.5, 21.5, "toma", "cuarto", 47.8),    # él: Entonces yo tampoco voy a estudiar
    (21.5, 23.5, "toma", "cuarto", 146.6),   # amigo: ¡Esa es!
    (23.5, 24.9, "negro", "1 semana después...", None),
    (24.9, 27.5, "toma", "pasillo", 56.5),   # él (con la mochila): no he estudiado
    (27.5, 29.0, "toma", "pasillo", 153.8),  # amigo: Yo tampoco
    (29.0, 31.5, "toma", "pasillo", 65.8),   # él: Vamos
    (31.5, 33.0, "toma", "pasillo", 159.3),  # amigo: Si
    (33.0, 34.5, "negro", "Día de resultados", None),
    (34.5, 37.5, "toma", "aula-alumnos", 77.6),   # él: me voy a sacar un 0 tremendo
    (37.5, 40.0, "toma", "aula-alumnos", 168.4),  # amigo: Umm… si, yo igual
    (40.0, 42.0, "toma", "aula-pizarra", 187.2),  # profesor: Vale clase, sentaros
    (42.0, 43.0, "toma", "aula-pizarra", 195.6),  # profesor: Este es el tuyo
    (43.0, 44.0, "toma", "aula-alumnos", 88.2),   # él recibe el examen
    (44.0, 45.0, "examen", None, None),           # el 0/10
    (45.0, 46.5, "toma", "aula-alumnos", 90.5),   # él: Lo sabía
    (46.5, 48.0, "toma", "aula-alumnos", 96.9),   # él: Bro ¿que has sacado?
    (48.0, 50.5, "toma", "aula-alumnos", 178.8),  # amigo: Umm… he sacado un 10
    (50.5, 51.5, "toma", "aula-alumnos", 102.4),  # él reacciona
    (51.5, DUR, "zoom", "aula-alumnos", 104.0),   # zoom de golpe a su cara
]
# textos (iguales a la referencia, con sus comillas y su ortografía): (desde, hasta, texto, etiqueta, estilo)
TEXTOS = [
    (0.0, 3.5, "*Yo jugando con mi\\Namigo*", None, "caja"),
    (4.5, 5.0, "", "Amigo:", "comillas"),
    (5.0, 6.0, "“¿Qué pasa?”", "Amigo:", "comillas"),
    (6.0, 8.0, "“Bro, me acabo de\\Nacordar...”", None, "comillas"),
    (8.0, 10.0, "“tenemos un examen\\Nla semana que viene”", None, "comillas"),
    (11.0, 12.0, "“¿Y qué?”", None, "comillas"),
    (12.0, 12.5, "“Mmm”", None, "comillas"),
    (12.5, 14.5, "“¿No deberíamos\\Nempezar a estudiar?”", None, "comillas"),
    (15.0, 16.5, "“Yo no voy a estudiar”", None, "comillas"),
    (16.5, 18.0, "“¿En serio?”", None, "comillas"),
    (18.0, 19.5, "“Si bro”", None, "comillas"),
    (19.5, 21.5, "“Entonces yo tampoco\\Nvoy a estudiar”", None, "comillas"),
    (21.5, 23.0, "“¡Esa es!”", None, "comillas"),
    (24.9, 27.5, "“Bro, no he estudiado\\Npara este examen”", None, "comillas"),
    (27.5, 29.0, "“Yo tampoco”", None, "comillas"),
    (29.5, 31.5, "“Vamos”", None, "comillas"),
    (31.5, 33.0, "“Si”", None, "comillas"),
    (34.5, 37.5, "“Bro, me voy a sacar\\Nun 0 tremendo”", None, "comillas"),
    (37.5, 40.0, "“Umm... si, yo igual”", None, "comillas"),
    (40.0, 42.0, "“Vale clase, sentaros”", "Profesor:", "comillas"),
    (42.0, 43.0, "“Este es el tuyo”", "Profesor:", "comillas"),
    (45.5, 46.5, "“Lo sabía”", None, "comillas"),
    (46.5, 48.0, "“Bro ¿que has sacado?”", None, "comillas"),
    (48.0, 50.5, "“Umm... he sacado un 10”", None, "comillas"),
]


def fondo(nombre):
    im = Image.open(P / "fondos" / f"{nombre}.jpg").convert("RGB")
    esc = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(1.2))  # un pelo suave, como un móvil enfocando a la persona
    return np.asarray(im).astype(np.float32) / 255


def leer_toma(ss, n):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ss:.3f}", "-i", str(V), "-frames:v", str(n), "-vf", f"scale={W}:{H},fps={FPS}",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    if len(f) < n:
        f = np.concatenate([f, np.repeat(f[-1:], n - len(f), 0)])
    return f


def ass(ruta):
    def ts(x):
        return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
    cab = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Comillas,Montserrat Thin SemiBold,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,7,0,5,60,60,0,1
Style: Caja,Montserrat Thin SemiBold,90,&H00000000,&H00000000,&H00FFFFFF,&H00FFFFFF,0,0,0,0,100,100,0,0,3,20,0,5,60,60,0,1
Style: Etiqueta,Montserrat Thin SemiBold,84,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,3,18,0,5,60,60,0,1
Style: Cartel,Montserrat Thin SemiBold,90,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    for a, b, tx, et, est in TEXTOS:
        y = 400 if "\\N" in tx else 420
        if et:
            ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},Etiqueta,,0,0,0,,{{\\pos(540,270)}}{et}")
            y = 440
        larga = max(len(x) for x in tx.split("\\N")) if tx else 1
        fs = min(92, int(1000 / (0.56 * larga)))  # las frases largas, más pequeñas para que quepan (como la referencia)
        ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},{'Caja' if est == 'caja' else 'Comillas'},,0,0,0,,{{\\pos(540,{y})\\fs{fs}}}{tx}")
    for a, b, tipo, tx, _ in PLANOS:
        if tipo == "negro":
            ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},Cartel,,0,0,0,,{{\\pos(540,960)}}{tx}")
    ruta.write_text(cab + "\n".join(ev) + "\n")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    s = ort.InferenceSession(str(P / "modelos/rvm_mobilenetv3_fp32.onnx"), providers=["CPUExecutionProvider"])
    fondos = {}
    tmp = P / "_video.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", str(tmp)],
                           stdin=subprocess.PIPE)
    hechos = 0
    for a, b, tipo, fnd, src in PLANOS:
        n = round(b * FPS) - round(a * FPS)
        if tipo == "negro":
            for _ in range(n):
                enc.stdin.write(np.zeros((H, W, 3), np.uint8).tobytes())
        elif tipo == "examen":
            im = Image.open(P / "fondos/examen.jpg").convert("RGB")
            for k in range(n):
                z = 1.55 + 0.25 * (1 - (1 - k / max(1, n - 1)) ** 3)  # entra cerca y sigue acercándose al 0/10
                cw, ch = im.width / z, im.width / z * H / W
                cx, cy = 0.73 * im.width, 0.665 * im.height
                x0 = min(max(cx - cw / 2, 0), im.width - cw)
                y0 = min(max(cy - ch / 2, 0), im.height - ch)
                box = (x0, y0, x0 + cw, y0 + ch)
                enc.stdin.write(np.asarray(im.resize((W, H), Image.LANCZOS, box=box)).tobytes())
        else:
            if fnd not in fondos:
                fondos[fnd] = fondo(fnd)
            bg = fondos[fnd]
            pre = 15  # medio segundo antes para que el recorte se estabilice
            fr = leer_toma(src - pre / FPS, n + pre)
            rec = [np.zeros([1, 1, 1, 1], np.float32)] * 4
            dr = np.array([0.25], np.float32)
            for k, f in enumerate(fr):
                x = (f.astype(np.float32) / 255).transpose(2, 0, 1)[None]
                fgr, pha, *rec = s.run(None, {"src": x, "r1i": rec[0], "r2i": rec[1], "r3i": rec[2], "r4i": rec[3], "downsample_ratio": dr})
                if k < pre:
                    continue
                al = pha[0, 0][..., None]
                fg = fgr[0].transpose(1, 2, 0)
                o = fg * al + bg * (1 - al)
                if tipo == "zoom":  # zoom de golpe a la cara: centro en la cabeza
                    ys = np.nonzero(pha[0, 0].max(1) > 0.5)[0]
                    top = ys.min() if len(ys) else 300
                    cols = np.nonzero(pha[0, 0][top:top + 300].max(0) > 0.5)[0]
                    cx = cols.mean() if len(cols) else W / 2
                    cy = top + 260
                    z = 1.9
                    cw, ch = W / z, H / z
                    x0 = min(max(cx - cw / 2, 0), W - cw)
                    y0 = min(max(cy - ch * 0.42, 0), H - ch)
                    o = np.asarray(Image.fromarray((o * 255).astype(np.uint8)).resize((W, H), Image.LANCZOS,
                                                                                    box=(x0, y0, x0 + cw, y0 + ch))).astype(np.float32) / 255
                enc.stdin.write((np.clip(o, 0, 1) * 255).astype(np.uint8).tobytes())
        hechos += n
        print(f"{a:5.1f}–{b:5.1f} {tipo:6s} {fnd or ''} ({hechos} cuadros)", flush=True)
    enc.stdin.close()
    enc.wait()
    ass(P / "textos.ass")
    musica = P / "_musica.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(MUSICA_DESDE), "-t", str(DUR), "-i", str(P / "material/dancin.mp3"),
                    "-af", f"afade=t=out:st={DUR - 0.25}:d=0.25,loudnorm=I=-14:TP=-1.5", "-ar", "48000", str(musica)], check=True)
    destino = OUT / "el-peor-amigo.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-i", str(musica), "-map", "0:v", "-map", "1:a",
                    "-vf", f"subtitles={P / 'textos.ass'}:fontsdir={P / 'fuentes'}", "-c:v", "libx264", "-preset", "slow",
                    "-crf", "19", "-maxrate", "10M", "-bufsize", "20M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", "-movflags", "+faststart", str(destino)], check=True)
    tmp.unlink()
    musica.unlink()
    print("listo", destino)


if __name__ == "__main__":
    main()
