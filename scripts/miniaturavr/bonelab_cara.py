"""Miniatura VR · BONELAB: devolver la cara original de Doppel (3-dic).

Gemini le cambió la cara (guapo, peinado hacia atrás). Alejandro quiere la de la captura: ojos caídos, boca abierta,
pelo despeinado en punta. Se pega la cabeza de la captura sobre la imagen final de Gemini (alineada con los puntos de
la cara de MediaPipe, ajuste de semejanza), con el color igualado y borde suave. Esa imagen se le manda a Gemini para
que la pase al mismo estilo 3D sin cambiar la cara. También saca un primer plano de la cara original de referencia.

    python3 scripts/miniaturavr/bonelab_cara.py captura.png final-1920.jpg puntos_captura.npy puntos_final.npy
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

RAIZ = Path(__file__).resolve().parents[2]
OUT = RAIZ / "out/miniaturavr/enviar"
W, H = 1920, 1080


def semejanza(a, b):
    """Escala+giro+traslado que lleva los puntos a→b (Umeyama sin reflexión)."""
    ma, mb = a.mean(0), b.mean(0)
    A, B = a - ma, b - mb
    U, S, Vt = np.linalg.svd(B.T @ A)
    R = U @ Vt
    s = S.sum() / (A ** 2).sum()
    return s * R, mb - s * R @ ma


def main():
    og = Image.open(sys.argv[1]).convert("RGB").resize((W, H), Image.LANCZOS)
    fin = Image.open(sys.argv[2]).convert("RGB")
    pa, pb = np.load(sys.argv[3]), np.load(sys.argv[4])
    M, t = semejanza(pa, pb)
    Mi = np.linalg.inv(M)
    ti = -Mi @ t
    cab = og.transform((W, H), Image.AFFINE, (Mi[0, 0], Mi[0, 1], ti[0], Mi[1, 0], Mi[1, 1], ti[1]), Image.BICUBIC)

    # zona de la cabeza = contorno de la cara (puntos) + pelo oscuro de la captura alrededor, sin el fondo
    cx = pb[:, 0].mean()
    top, chin = pb[:, 1].min(), pb[:, 1].max()
    pts = sorted(map(tuple, pb.tolist()))
    def cadena(ps):
        h = []
        for p in ps:
            while len(h) >= 2 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) <= 0:
                h.pop()
            h.append(p)
        return h
    casco = cadena(pts)[:-1] + cadena(pts[::-1])[:-1]
    cara = Image.new("L", (W, H), 0)
    ImageDraw.Draw(cara).polygon(casco, fill=255)
    cara = np.asarray(cara.filter(ImageFilter.MinFilter(5))) > 0
    a = np.asarray(cab).astype(np.float32)
    ys, xs = np.mgrid[0:H, 0:W]
    elipse = ((xs - cx) / 135) ** 2 + ((ys - (top + chin) / 2 + 40) / ((chin - top) / 2 + 95)) ** 2 < 1
    pelo = (a.mean(2) < 70) & elipse & (ys < chin - 90)
    m = Image.fromarray(((pelo | cara) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))
    m = np.asarray(m.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(2))).astype(np.float32) / 255

    b = np.asarray(fin).astype(np.float32)
    zona = cara & ~(np.asarray(Image.fromarray((pelo * 255).astype(np.uint8))) > 0)
    for c in range(3):  # color de la piel: media y contraste de la piel de Gemini
        a[..., c] = (a[..., c] - a[..., c][zona].mean()) / (a[..., c][zona].std() + 1e-3) * b[..., c][zona].std() * 0.9 + b[..., c][zona].mean()
    out = b * (1 - m[..., None]) + np.clip(a, 0, 255) * m[..., None]
    OUT.mkdir(parents=True, exist_ok=True)
    Image.fromarray(out.astype(np.uint8)).save(OUT / "PARA-GEMINI-cara-bonelab.jpg", quality=95)
    og.crop((800, 170, 1180, 600)).resize((760, 860), Image.LANCZOS).save(OUT / "CARA-original-doppel.jpg", quality=95)
    print("ok", OUT / "PARA-GEMINI-cara-bonelab.jpg")


if __name__ == "__main__":
    main()
