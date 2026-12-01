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

# Planos en orden: (tipo, fondo/texto, desde, hasta en su grabación, zoom (inicio, fin), textos, sfx)
# textos: [(segundos desde el inicio del plano, texto, etiqueta)] — cada texto dura hasta el siguiente o el fin del plano
TITULO = "*Yo jugando con mi\\Namigo*"
PLANOS = [
    ("toma", "cuarto", 8.0, 9.5, (1.0, 1.0), [(0, TITULO, None)], None),            # él "peleando" de broma
    ("toma", "cuarto", 115.6, 116.95, (1.0, 1.0), [(0, TITULO, None)], None),       # el amigo
    ("toma", "cuarto", 11.0, 12.9, (1.11, 1.0), [(0, TITULO, None)], None),         # él (zoom out como la ref.)
    ("toma", "cuarto", 123.4, 124.8, (1.0, 1.0), [(0, "“¿Qué pasa?”", "Amigo:")], None),
    ("toma", "cuarto", 16.75, 21.7, (1.0, 1.08), [(0, "“Bro, me acabo de\\Nacordar...”", None),
                                                  (2.45, "“tenemos un examen\\Nla semana que viene”", None)], None),
    ("toma", "cuarto", 128.1, 129.6, (1.0, 1.07), [(0, "“¿Y qué?”", None)], None),
    ("toma", "cuarto", 24.5, 29.9, (1.08, 1.0), [(0, "“Mmm”", None), (1.85, "“¿No deberíamos\\Nempezar a estudiar?”", None)], None),
    ("toma", "cuarto", 133.2, 135.6, (1.0, 1.08), [(0, "“Yo no voy a estudiar”", None)], None),
    ("toma", "cuarto", 34.1, 36.7, (1.0, 1.0), [(0, "“¿En serio?”", None)], None),
    ("toma", "cuarto", 139.1, 140.8, (1.0, 1.0), [(0, "“Si bro”", None)], None),
    ("toma", "cuarto", 47.4, 50.2, (1.0, 1.0), [(0, "“Entonces yo tampoco\\Nvoy a estudiar”", None)], None),
    ("toma", "cuarto", 145.0, 147.2, (1.0, 1.09), [(0, "“¡Esa es!”", None)], None),
    ("negro", "1 semana después...", 0, 1.35, None, [], None),
    ("toma", "pasillo", 55.6, 58.0, (1.0, 1.0), [(0, "“Bro, no he estudiado\\Npara este examen”", None)], None),
    ("toma", "pasillo", 153.5, 156.3, (1.0, 1.0), [(0, "“Yo tampoco”", None)], None),
    ("toma", "pasillo", 65.5, 68.0, (1.08, 1.0), [(0, "“Vamos”", None)], "campana"),
    ("toma", "pasillo", 159.2, 160.7, (1.0, 1.08), [(0, "“Si”", None)], None),
    ("negro", "Día de resultados", 0, 1.4, None, [], None),
    ("toma", "aula-alumnos", 77.4, 80.3, (1.0, 1.0), [(0, "“Bro, me voy a sacar\\Nun 0 tremendo”", None)], None),
    ("toma", "aula-alumnos", 168.4, 172.6, (1.0, 1.0), [(0, "“Umm... si, yo igual”", None)], None),
    ("toma", "aula-pizarra", 186.9, 188.8, (1.0, 1.0), [(0, "“Vale clase, sentaros”", "Profesor:")], None),
    ("toma", "aula-pizarra", 195.5, 197.0, (1.0, 1.0), [(0, "“Este es el tuyo”", "Profesor:")], None),
    ("toma", "aula-alumnos", 87.9, 89.1, (1.025, 1.0), [], None),          # él recibe el examen
    ("examen", None, 0, 1.05, None, [], None),                             # el 0/10
    ("toma", "aula-alumnos", 90.8, 92.0, (1.0, 1.04), [(0, "“Lo sabía”", None)], None),
    ("toma", "aula-alumnos", 96.6, 99.9, (1.0, 1.07), [(0, "“Bro ¿que has sacado?”", None)], None),
    ("toma", "aula-alumnos", 177.3, 180.6, (1.0, 1.0), [(0, "“Umm... he sacado un 10”", None)], None),
    ("toma", "aula-alumnos", 103.6, 104.4, (1.0, 1.0), [], None),         # él lo mira
    ("cara", "aula-alumnos", 105.7, 108.0, (1.95, 1.33), [], None),        # zoom de golpe: ya sorprendido
]


def fondo(nombre):
    im = Image.open(P / "fondos" / f"{nombre}.jpg").convert("RGB")
    esc = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(1.2))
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
    t, out = 0.0, []
    for p in PLANOS:
        n = round((p[3] - p[2]) * FPS)
        out.append((t, n))
        t += n / FPS
    return out, t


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
    tt, total = tiempos()
    # el título del principio es un solo texto que sigue mientras se alternan los planos de la pelea
    agrupados = []
    for (t0, n), p in zip(tt, PLANOS):
        fin = t0 + n / FPS
        textos = p[5]
        for k, (rel, tx, et) in enumerate(textos):
            a = t0 + rel
            b = t0 + textos[k + 1][0] if k + 1 < len(textos) else fin
            if agrupados and agrupados[-1][2] == tx and abs(agrupados[-1][1] - a) < 0.05:
                agrupados[-1][1] = b
            else:
                agrupados.append([a, b, tx, et])
        if p[0] == "negro":  # cartel con el leve acercamiento de la referencia
            ms = int(n / FPS * 1000)
            ev.append(f"Dialogue: 1,{ts(t0)},{ts(fin)},Cartel,,0,0,0,,{{\\pos(540,960)\\t(0,{ms},\\fscx116\\fscy116)}}{p[1]}")
    for a, b, tx, et in agrupados:
        y = 400 if "\\N" in tx else 420
        if et:
            ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},Etiqueta,,0,0,0,,{{\\pos(540,270)}}{et}")
            y = 440
        larga = max(len(x) for x in tx.split("\\N"))
        fs = min(92, int(1000 / (0.56 * larga)))
        estilo = "Caja" if tx == TITULO else "Comillas"
        ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},{estilo},,0,0,0,,{{\\pos(540,{y})\\fs{fs}}}{tx}")
    ruta.write_text(cab + "\n".join(ev) + "\n")
    return total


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
    for (t0, n), (tipo, fnd, a, b, zm, _, _) in zip(tt, PLANOS):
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
            fr = leer_toma(a - pre / FPS, n + pre)
            rec = [np.zeros([1, 1, 1, 1], np.float32)] * 4
            dr = np.array([0.25], np.float32)
            for k, f in enumerate(fr):
                x = (f.astype(np.float32) / 255).transpose(2, 0, 1)[None]
                fgr, pha, *rec = s.run(None, {"src": x, "r1i": rec[0], "r2i": rec[1], "r3i": rec[2], "r4i": rec[3], "downsample_ratio": dr})
                if k < pre:
                    continue
                al = pha[0, 0][..., None]
                o = fgr[0].transpose(1, 2, 0) * al + bg * (1 - al)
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
        print(f"{t0:5.2f}s {tipo:6s} {fnd or ''} {a}–{b}", flush=True)
    enc.stdin.close()
    enc.wait()
    total = ass(P / "textos.ass")
    # sonido: la canción seguida + la campana en el plano "Vamos"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(MUSICA_DESDE), "-t", str(total), "-i", str(P / "material/dancin.mp3"),
                          "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    mus = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    for (t0, n), p in zip(tt, PLANOS):
        if p[6] == "campana":
            c = campana()
            i0 = int((t0 + 0.1) * SR)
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
