"""Angélica · mezcla de "Considera los lirios" → public/angelica/mezcla.wav (−14 LUFS).

- 0–13 s: el primer audio de voz de ella, solo, sobre negro.
- Desde 13 s: la voz de Alejandro (01_voz/voz-en-off.mp3).
- Colchón suave (pad sintetizado aquí: acordes lentos de piano eléctrico/cuerdas, sin derechos) de 0:00 a 1:01 de la
  voz; en el mes difícil (1:04–1:40) casi silencio, una nota larga grave; desde el giro (1:40) vuelve muy suave.
- Desde 2:27 de la voz entra "Everything is romantic" (Alina Kay remix) y crece hasta el final.
- La música va 19 dB por debajo de la voz mientras habla y sube en las pausas largas y en la cola final.

    python3 scripts/angelica/mezcla.py
"""
import json
import subprocess
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
P = RAIZ / "public/angelica/paquete/paquete-video-mi-lirio"
SR = 48000
AP = 13.0


def leer(ruta, canales=2):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ruta), "-vn", "-ac", str(canales), "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, canales).copy()


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-9)


def pad(dur):
    """Acordes lentos (Dmaj9 – Bm7 – Gmaj7 – Asus4), 4 s cada uno, con ataque y caída suaves y un brillo arriba."""
    t = np.arange(int(dur * SR)) / SR
    acordes = [[50, 57, 62, 66, 69, 76], [47, 54, 62, 66, 69, 74], [43, 50, 59, 62, 66, 71], [45, 52, 57, 62, 64, 69]]
    x = np.zeros_like(t)
    L = 4.0
    for k in range(int(dur / L) + 1):
        notas = acordes[k % 4]
        i0 = int(k * L * SR)
        n = int((L + 2.0) * SR)
        tt = np.arange(n) / SR
        env = np.minimum(1, tt / 1.4) * np.exp(-np.maximum(0, tt - L) / 0.9) * (0.85 + 0.15 * np.cos(2 * np.pi * tt / L))
        s = np.zeros(n)
        for j, m in enumerate(notas):
            f = 440 * 2 ** ((m - 69) / 12)
            amp = 0.9 if j == 0 else 0.55
            s += amp * (np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(2 * np.pi * 2 * f * tt + 0.3) + 0.08 * np.sin(2 * np.pi * 3 * f * tt))
        s *= env
        x[i0:i0 + n] += s[: len(x) - i0]
    # vibrato lento de volumen y un poco de "aire"
    x *= 0.85 + 0.15 * np.sin(2 * np.pi * 0.07 * t)
    ruido = np.random.default_rng(3).normal(0, 1, len(t))
    ruido = np.convolve(ruido, np.ones(40) / 40, "same") * 0.02
    st = np.stack([x + ruido, np.roll(x, int(0.012 * SR)) + ruido], 1).astype(np.float32)
    return st / (np.abs(st).max() + 1e-9)


def nota_larga(dur):
    t = np.arange(int(dur * SR)) / SR
    f = 440 * 2 ** ((38 - 69) / 12)  # re grave
    x = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t)) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.1 * t))
    st = np.stack([x, x], 1).astype(np.float32)
    return st / (np.abs(st).max() + 1e-9)


def main():
    guion = json.loads((RAIZ / "src/angelica/guion.json").read_text())
    dur = guion["duracion"]
    n = int(dur * SR)
    out = np.zeros((n, 2), np.float32)
    # voz de Alejandro (limpia, del paquete)
    voz = leer(P / "01_voz/voz-en-off.mp3")
    i0 = int(AP * SR)
    out[i0:i0 + len(voz)] += voz[: n - i0]
    ref = rms_db(voz[np.abs(voz).max(1) > 0.02])
    # primer audio de ella, solo
    ella = leer(P / "03_musica/primer-audio-de-voz-de-ella.mp3")
    ella *= 10 ** ((ref - rms_db(ella[np.abs(ella).max(1) > 0.02])) / 20)
    j0 = int(0.3 * SR)
    out[j0:j0 + len(ella)] += ella[: i0 - j0]
    # música
    mus = np.zeros((n, 2), np.float32)
    def poner(x, desde, hasta, fi=1.5, fo=2.0):
        a, b = int(desde * SR), min(n, int(hasta * SR))
        y = x[: b - a].copy()
        k = int(fi * SR)
        y[:k] *= np.linspace(0, 1, k)[:, None]
        k = int(fo * SR)
        y[-k:] *= np.linspace(1, 0, k)[:, None]
        mus[a:a + len(y)] += y
    v = lambda s: AP + s  # segundo de la voz → segundo del video
    poner(pad(62), v(0.0), v(62.0), fi=3.0, fo=1.8)                 # colchón hasta "llegó este mes"
    poner(nota_larga(36) * 0.55, v(64.0), v(100.0), fi=3.0, fo=2.5)   # mes difícil: casi silencio
    poner(pad(48) * 0.8, v(99.5), v(147.6), fi=4.0, fo=1.2)           # el color vuelve
    cancion = leer(P / "03_musica/everything-is-romantic-alina-kay-remix.mp3")
    cancion *= 10 ** ((rms_db(pad(10)) - rms_db(cancion)) / 20)       # mismo nivel de base que el colchón
    poner(cancion, v(147.18), dur, fi=1.2, fo=4.0)
    # ganancia de la música: −19 dB bajo la voz al hablar, −11 en pausas, la canción −15 y la cola final −6
    gdb = np.full(n, ref - 11.0, np.float32)
    activo = np.convolve((np.abs(out[:, 0]) > 0.02).astype(np.float32), np.ones(int(0.25 * SR)), "same") > 0
    gdb[activo] = ref - 19.0
    gdb[int(v(147.18) * SR):][activo[int(v(147.18) * SR):]] = ref - 16.0
    gdb[int(v(252.3) * SR):] = ref - 6.0
    gdb[: i0] = -120  # nada de música bajo su primer audio
    k = int(0.5 * SR)
    gdb = np.convolve(gdb, np.ones(k) / k, "same").astype(np.float32)
    x = out + mus * (10 ** (gdb / 20))[:, None]
    tmp = RAIZ / "public/angelica/_mezcla.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", str(tmp)], input=x.tobytes(), check=True)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(tmp), "-af", "loudnorm=I=-14:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-af", f"volume={-14 - float(m['input_i']):.2f}dB,alimiter=limit=0.84:level=false",
                    str(RAIZ / "public/angelica/mezcla.wav")], check=True)
    tmp.unlink()
    print("mezcla", round(dur, 1), "s · voz", round(ref, 1), "dBFS")


if __name__ == "__main__":
    main()
