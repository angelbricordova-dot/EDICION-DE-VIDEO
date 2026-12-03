"""Mac4nthony · prueba "el peor amigo": su grabación montada como el Short de referencia (v2, 1-dic).

Correcciones de Alejandro (1-dic): cada plano dura lo que dura SU actuación de la frase (el texto no cambia antes de
que termine de actuarla), el texto sale cuando ya está hablando, nunca se ve cuando se coloca, se acomoda o va a la
cámara; al principio solo ellos dos "peleándose" de broma bajo el título; zoom in / zoom out en los cambios de plano
como la referencia; la campana del instituto; el final ya sorprendido.

Su grabación (IMG_8830.MOV, 1080×1920 30 fps, sin sonido: actúa en silencio). Tramos medidos con boca.py
(apertura de la boca cuadro a cuadro) y revisados a ojo. Recorte con Robust Video Matting sobre los fondos de Gemini.
Zooms medidos en la referencia (ORB entre el primer y el último cuadro de cada plano). Música "Dancin (Krono Remix)"
desde 76,30 s, seguida. Campana: extraída de la referencia (29,2–31,7 s) quitando la canción con una máscara espectral.

    python3 scripts/mac4nthony/montaje.py   → out/mac4nthony/el-peor-amigo.mp4 (1080×1920, 30 fps)
"""
import subprocess
from pathlib import Path

import numpy as np
import onnxruntime as ort
from PIL import Image, ImageFilter

RAIZ = Path(__file__).resolve().parents[2]
P = RAIZ / "public/mac4nthony"
OUT = RAIZ / "out/mac4nthony"
V = Path("/mnt/user-data/uploads/0f8615df-bb7d-4a37-be07-4bff7267e047/IMG_8830.MOV")
W, H, FPS = 1080, 1920, 30
SR = 48000
MUSICA_DESDE = 76.30

DUR = 53.4  # lo mismo que el reel de referencia
# v7 (3-dic): "más dinámico": cada plano empieza YA hablando (boca abierta a ≤0,05 s del corte, medido con boca.json);
# el "Si" del pasillo es más corto (se giraba a la cámara) y el cartel "Día de resultados" entra antes
# 2-dic (3ª corrección): dura EXACTAMENTE lo del reel, con sus 27 cortes en el mismo segundo. Cada toma entra cuando
# él ya va a hablar (~0,2–0,3 s antes de abrir la boca, medido con boca.py y revisado a ojo) y, si su frase es algo
# más larga que el plano del reel, se acelera un poco (vel ≤ 1,25: sin sonido no se nota) para que quepa entera.
# (desde, hasta en el video = cortes del reel, tipo, fondo/texto, segundo de su grabación, velocidad, zoom (ini, fin))
PLANOS = [
    (0.00, 1.47, "toma", "cuarto", 8.55, 1.0, (1.0, 1.0)),         # él "peleando" de broma
    (1.47, 2.80, "toma", "cuarto-amigo", 116.32, 1.0, (1.0, 1.0)),  # el amigo (v6: sin el arranque agachado de cuando empieza a grabar)
    (2.80, 4.70, "toma", "cuarto", 15.70, 1.0, (1.11, 1.0)),       # él deja de jugar y se queda raro, callado (toma 2)
    (4.70, 6.10, "toma", "cuarto-amigo", 123.40, 1.0, (1.0, 1.0)),       # amigo: ¿Qué pasa?
    (6.10, 10.20, "toma", "cuarto", 26.45, 1.098, (1.0, 1.08)),  # v6: acaba en 30,95 (luego se acerca a la cámara)      # él (toma 3): cara de dolor "me acabo de acordar" / habla "tenemos un examen"
    (10.20, 11.90, "toma", "cuarto-amigo", 128.40, 1.0, (1.0, 1.07)),    # amigo: ¿Y qué?
    (11.90, 14.40, "toma", "cuarto", 40.90, 1.15, (1.08, 1.0)),   # él (toma 5): Mmm (mano en la barbilla) / ¿No deberíamos…?
    (14.40, 16.67, "toma", "cuarto-amigo", 133.52, 1.0, (1.0, 1.08)),    # amigo: Yo no voy a estudiar
    (16.67, 17.97, "toma", "cuarto", 35.95, 1.0, (1.0, 1.0)),      # él (toma 4): ¿En serio? (ojos muy abiertos)
    (17.97, 19.50, "toma", "cuarto-amigo", 139.35, 1.0, (1.0, 1.0)),     # amigo: Si bro
    (19.50, 21.73, "toma", "cuarto", 47.65, 1.0, (1.0, 1.0)),      # él: Entonces yo tampoco voy a estudiar
    (21.73, 23.60, "toma", "cuarto-amigo", 145.00, 1.0, (1.0, 1.09)),    # amigo: ¡Esa es!
    (23.60, 24.93, "negro", "1 semana después...", None, 1.0, None),
    (24.93, 27.53, "toma", "pasillo", 55.88, 1.0, (1.0, 1.0)),     # él: no he estudiado
    (27.53, 29.20, "toma", "pasillo-amigo", 153.78, 1.0, (1.0, 1.0)),    # amigo: Yo tampoco
    (29.20, 31.67, "toma", "pasillo", 65.40, 1.0, (1.08, 1.0)),    # él: Vamos (campana)
    (31.67, 32.50, "toma", "pasillo-amigo", 159.37, 1.0, (1.0, 1.08)),  # amigo: Si (v6: acaba antes de girarse a la cámara)
    (32.50, 33.90, "negro", "Día de resultados", None, 1.0, None),
    (33.90, 37.30, "toma", "aula-alumnos", 77.65, 1.0, (1.0, 1.0)),    # él: me voy a sacar un 0 tremendo
    (37.30, 40.10, "toma", "aula-amigo", 168.62, 1.21, (1.0, 1.0)),  # amigo: Umm… si, yo igual
    (40.10, 43.07, "toma", "aula-pizarra", 192.98, 1.3, (1.0, 1.0)),  # profesor: Vale clase, sentaros / Este es el tuyo
    (43.07, 44.03, "toma", "aula-alumnos", 88.00, 1.0, (1.025, 1.0)),  # él recibe el examen
    (44.03, 45.07, "examen", None, None, 1.0, None),
    (45.07, 46.50, "toma", "aula-alumnos", 91.05, 1.0, (1.0, 1.035)),  # él: Lo sabía
    (46.50, 48.07, "toma", "aula-alumnos", 96.70, 1.25, (1.035, 1.07)),  # él: Bro ¿que has sacado?
    (48.07, 50.60, "toma", "aula-amigo", 177.65, 1.19, (1.0, 1.0)),  # amigo: Umm… he sacado un 10
    (50.60, 51.33, "toma", "aula-alumnos", 104.40, 1.0, (1.0, 1.0)),   # él lo mira
    (51.33, DUR, "cara", "aula-alumnos", 105.70, 1.0, (1.95, 1.33)),   # zoom de golpe: ya sorprendido
]
CAMPANA = 29.25  # en el plano "Vamos", como el reel (29,3–31,4 s)
TITULO = "*Yo jugando con mi\\Namigo*"
# textos en los segundos del reel; los que dependen de su boca, en el segundo en que él empieza a decirlos
TEXTOS = [
    (0.00, 3.50, TITULO, None),
    (4.70, 5.00, "", "Amigo:"),
    (5.00, 6.10, "“¿Qué pasa?”", "Amigo:"),
    (6.10, 7.88, "“Bro, me acabo de\\Nacordar...”", None),
    (7.88, 10.20, "“tenemos un examen\\Nla semana que viene”", None),
    (10.20, 11.90, "“¿Y qué?”", None),
    (11.90, 12.51, "“Mmm”", None),
    (12.51, 14.40, "“¿No deberíamos\\Nempezar a estudiar?”", None),
    (14.40, 16.67, "“Yo no voy a estudiar”", None),
    (16.67, 17.97, "“¿En serio?”", None),
    (17.97, 19.50, "“Si bro”", None),
    (19.50, 21.73, "“Entonces yo tampoco\\Nvoy a estudiar”", None),
    (21.73, 23.00, "“¡Esa es!”", None),
    (24.93, 27.53, "“Bro, no he estudiado\\Npara este examen”", None),
    (27.53, 29.20, "“Yo tampoco”", None),
    (29.50, 31.67, "“Vamos”", None),
    (31.67, 32.50, "“Si”", None),
    (33.90, 37.30, "“Bro, me voy a sacar\\Nun 0 tremendo”", None),
    (37.30, 40.10, "“Umm... si, yo igual”", None),
    (40.10, 41.80, "“Vale clase, sentaros”", "Profesor:"),
    (41.80, 43.07, "“Este es el tuyo”", "Profesor:"),
    (45.07, 46.50, "“Lo sabía”", None),
    (46.50, 48.07, "“Bro ¿que has sacado?”", None),
    (48.07, 50.60, "“Umm... he sacado un 10”", None),
]


def fondo(nombre):
    ruta = P / "fondos" / f"{nombre}.jpg"
    if not ruta.exists():  # v6: contraplano del amigo (Gemini) aún sin llegar → el mismo sitio en espejo (solo prueba)
        base = nombre.replace("-amigo", "").replace("aula", "aula-alumnos") if nombre == "aula-amigo" else nombre.replace("-amigo", "")
        print("  falta", ruta.name, "→ espejo de", base)
        im = Image.open(P / "fondos" / f"{base}.jpg").convert("RGB").transpose(Image.FLIP_LEFT_RIGHT)
    else:
        im = Image.open(ruta).convert("RGB")
    esc = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(3.0))  # v6: profundidad de campo de móvil
    return np.asarray(im).astype(np.float32) / 255


def leer_toma(ss, n):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ss:.3f}", "-i", str(V), "-frames:v", str(n), "-vf", f"scale={W}:{H},fps={FPS}",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    if len(f) < n:
        f = np.concatenate([f, np.repeat(f[-1:], n - len(f), 0)])
    return f


def suave(x):
    return x * x * (3 - 2 * x)


def zoom(im, z, cx, cy):
    z = max(1.0, z)
    cw, ch = W / z, H / z
    x0 = min(max(cx - cw / 2, 0), W - cw)
    y0 = min(max(cy - ch / 2, 0), H - ch)
    return im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))


def tiempos():
    return [(a, round(b * FPS) - round(a * FPS)) for a, b, *_ in PLANOS], DUR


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
    for a, b, tipo, tx, *_ in PLANOS:
        if tipo == "negro":  # cartel con el leve acercamiento del reel
            ms = int((b - a) * 1000)
            ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},Cartel,,0,0,0,,{{\\pos(540,960)\\t(0,{ms},\\fscx116\\fscy116)}}{tx}")
    for a, b, tx, et in TEXTOS:
        y = 400 if "\\N" in tx else 420
        if et:
            ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},Etiqueta,,0,0,0,,{{\\pos(540,270)}}{et}")
            y = 440
        if not tx:
            continue
        larga = max(len(x) for x in tx.split("\\N"))
        fs = min(92, int(1000 / (0.56 * larga)))
        estilo = "Caja" if tx == TITULO else "Comillas"
        ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},{estilo},,0,0,0,,{{\\pos(540,{y})\\fs{fs}}}{tx}")
    ruta.write_text(cab + "\n".join(ev) + "\n")
    return DUR


def campana():
    """La campana del instituto de la referencia (29,2–31,7 s), sin la canción: máscara espectral."""
    def leer(p, ss, t):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-t", str(t), "-i", str(p), "-vn", "-ac", "1", "-ar", str(SR),
                              "-f", "f32le", "-"], capture_output=True, check=True).stdout
        return np.frombuffer(raw, np.float32)
    a, dur = 29.15, 2.6
    r = leer(P / "material/referencia.mp4", a, dur)
    m = leer(P / "material/dancin.mp3", MUSICA_DESDE + a, dur)[:len(r)]
    n, hop = 2048, 512
    win = np.hanning(n)
    def stft(x):
        x = np.pad(x, (n, n))
        return np.array([np.fft.rfft(x[i:i + n] * win) for i in range(0, len(x) - n, hop)])
    R, M = stft(r), stft(m)
    g = np.median(np.abs(R)) / (np.median(np.abs(M)) + 1e-9)
    mask = np.clip((np.abs(R) - 2.0 * g * np.abs(M)) / (np.abs(R) + 1e-9), 0, 1)
    f = np.fft.rfftfreq(n, 1 / SR)
    mask[:, f < 700] = 0
    Y = R * mask
    out = np.zeros(len(r) + 2 * n)
    for k, fr in enumerate(Y):
        out[k * hop:k * hop + n] += np.fft.irfft(fr) * win
    out = out[n:n + len(r)]
    fd = int(0.08 * SR)
    out[:fd] *= np.linspace(0, 1, fd)
    out[-fd * 3:] *= np.linspace(1, 0, fd * 3)
    return (out / (np.abs(out).max() + 1e-9) * 0.5).astype(np.float32)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    s = ort.InferenceSession(str(P / "modelos/rvm_mobilenetv3_fp32.onnx"), providers=["CPUExecutionProvider"])
    fondos = {}
    tmp = P / "_video.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", str(tmp)],
                           stdin=subprocess.PIPE)
    tt, total = tiempos()
    rng = np.random.default_rng(7)  # v6: grano fino común a todos los planos (une recorte y fondo)
    grano = [rng.normal(0, 0.012, (H, W, 1)).astype(np.float32) for _ in range(6)]
    for (t0, n), (_, _, tipo, fnd, a, vel, zm) in zip(tt, PLANOS):
        if tipo == "negro":
            for _ in range(n):
                enc.stdin.write(np.zeros((H, W, 3), np.uint8).tobytes())
        elif tipo == "examen":
            im = Image.open(P / "fondos/examen.jpg").convert("RGB")
            for k in range(n):
                z = 1.55 + 0.25 * suave(k / max(1, n - 1))
                cw, ch = im.width / z, im.width / z * H / W
                cx, cy = 0.73 * im.width, 0.665 * im.height
                x0 = min(max(cx - cw / 2, 0), im.width - cw)
                y0 = min(max(cy - ch / 2, 0), im.height - ch)
                enc.stdin.write(np.asarray(im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))).tobytes())
        else:
            if fnd not in fondos:
                fondos[fnd] = fondo(fnd)
            bg = fondos[fnd]
            pre = 15  # medio segundo antes para que el recorte se estabilice (no se ve)
            todos = leer_toma(a - pre / FPS, pre + int(np.ceil(n * vel)) + 2)
            fr = [todos[k] for k in range(pre)] + [todos[min(len(todos) - 1, pre + round(k * vel))] for k in range(n)]
            rec = [np.zeros([1, 1, 1, 1], np.float32)] * 4
            dr = np.array([0.25], np.float32)
            for k, f in enumerate(fr):
                x = (f.astype(np.float32) / 255).transpose(2, 0, 1)[None]
                fgr, pha, *rec = s.run(None, {"src": x, "r1i": rec[0], "r2i": rec[1], "r3i": rec[2], "r4i": rec[3], "downsample_ratio": dr})
                if k < pre:
                    continue
                al = pha[0, 0][..., None]
                fg = fgr[0].transpose(1, 2, 0)
                if k == pre:  # v6: su luz (pared amarilla) llevada un poco hacia la del fondo
                    m = al[..., 0] > 0.9
                    gan = np.clip((bg.reshape(-1, 3).mean(0) / (fg[m].mean(0) + 1e-6)) ** 0.35, 0.85, 1.15) if m.any() else np.ones(3)
                    gan = (gan / gan.mean()).astype(np.float32)  # solo el tono, no el brillo
                fg = fg * gan
                o = fg * al + bg * (1 - al)
                # v6: "light wrap": el borde recoge la luz del fondo para que no parezca pegado
                borde = al * (1 - np.asarray(Image.fromarray((al[..., 0] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6)), np.float32)[..., None] / 255)
                o = o + (bg - o) * np.clip(borde * 1.6, 0, 0.55)
                o = o + grano[k % len(grano)]
                im = Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8))
                u = (k - pre) / max(1, n - 1)
                if tipo == "cara":  # zoom de golpe a la cara que se abre rápido y se asienta
                    z = zm[1] + (zm[0] - zm[1]) * (1 - suave(min(1, u * 2.2)))
                else:
                    z = zm[0] + (zm[1] - zm[0]) * suave(u)
                if abs(z - 1) > 1e-3:
                    ys = np.nonzero(pha[0, 0].max(1) > 0.5)[0]
                    top = ys.min() if len(ys) else 300
                    cols = np.nonzero(pha[0, 0][top:top + 300].max(0) > 0.5)[0]
                    cx = cols.mean() if len(cols) else W / 2
                    cy = top + (300 if tipo == "cara" else 520)
                    im = zoom(im, z, cx, cy)
                enc.stdin.write(np.asarray(im).tobytes())
        print(f"{t0:5.2f}s {tipo:6s} {fnd or ''} {a} ×{vel}", flush=True)
    enc.stdin.close()
    enc.wait()
    total = ass(P / "textos.ass")
    # sonido: la canción seguida + la campana en el plano "Vamos"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(MUSICA_DESDE), "-t", str(total), "-i", str(P / "material/dancin.mp3"),
                          "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    mus = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    c = campana()
    i0 = int(CAMPANA * SR)
    mus[i0:i0 + len(c)] += np.stack([c, c], 1)[: len(mus) - i0] * 0.9
    fd = int(0.25 * SR)
    mus[-fd:] *= np.linspace(1, 0, fd)[:, None]
    tmpa = P / "_audio.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "loudnorm=I=-14:TP=-1.5",
                    "-ar", str(SR), str(tmpa)], input=mus.tobytes(), check=True)
    destino = OUT / "el-peor-amigo.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-i", str(tmpa), "-map", "0:v", "-map", "1:a",
                    "-vf", f"subtitles={P / 'textos.ass'}:fontsdir={P / 'fuentes'}", "-c:v", "libx264", "-preset", "slow",
                    "-crf", "19", "-maxrate", "10M", "-bufsize", "20M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", "-movflags", "+faststart", str(destino)], check=True)
    tmp.unlink()
    tmpa.unlink()
    print("listo", destino, round(total, 2), "s")


if __name__ == "__main__":
    main()
