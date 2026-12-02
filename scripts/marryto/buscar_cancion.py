"""Encuentra en qué segundo de cada canción completa empieza el audio del Short (audio/md<par>.mp3).

Correlación de espectrogramas (bandas log) y afinado con la onda. Imprime la mejor canción y el segundo.

    python3 scripts/marryto/buscar_cancion.py 7-8 11-12 15-16 17-18
"""
import subprocess
import sys
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
A = RAIZ / "public/marryto/audio"
SR = 22050
HOP = 256


def leer(r):
    x = subprocess.run(["ffmpeg", "-v", "error", "-i", str(r), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(x, np.float32).copy()


def espec(x):
    n = 1024
    k = (len(x) - n) // HOP
    fr = np.lib.stride_tricks.as_strided(x, (k, n), (x.strides[0] * HOP, x.strides[0])) * np.hanning(n)
    m = np.abs(np.fft.rfft(fr, axis=1))[:, 4:300]
    b = np.log1p(m.reshape(k, 37, 8).sum(2))
    b -= b.mean(0)
    return b


def xcorr(a, b):  # b corto dentro de a
    n = len(a) + len(b)
    f = 1 << int(np.ceil(np.log2(n)))
    return np.fft.irfft(np.fft.rfft(a, f) * np.conj(np.fft.rfft(b, f)), f)[: len(a) - len(b)]


def main():
    canciones = sorted((A / "canciones").glob("*.mp3"))
    ec = {c.name: (leer(c),) for c in canciones}
    ec = {k: (v[0], espec(v[0])) for k, v in ec.items()}
    for par in sys.argv[1:]:
        s = leer(A / f"md{par}.mp3")
        es = espec(s)
        res = []
        for nombre, (x, e) in ec.items():
            c = sum(xcorr(e[:, j], es[:, j]) for j in range(e.shape[1]))
            norma = np.sqrt(np.convolve((e ** 2).sum(1), np.ones(len(es)), "valid")[: len(c)] * (es ** 2).sum()) + 1e-9
            c = c / norma
            i = int(np.argmax(c))
            # afinar con la onda en ±0,1 s
            t0 = i * HOP
            seg = x[max(0, t0 - 2205): t0 + len(s) + 2205]
            w = xcorr(seg, s[: len(seg) - 4410]) if len(seg) > 4410 + 10 else np.array([0.0])
            fino = max(0, t0 - 2205) + int(np.argmax(w))
            res.append((float(c[i]), nombre, fino / SR))
        res.sort(reverse=True)
        print(par, " | ".join(f"{n} {t:.3f}s ({p:.2f})" for p, n, t in res))


if __name__ == "__main__":
    main()
