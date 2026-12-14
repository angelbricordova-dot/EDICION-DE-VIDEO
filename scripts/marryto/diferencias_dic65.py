"""65-66 (14-dic): imágenes de diferencias de Gemini (Alejandro) según lo que pide Marryto en el bruto:
65 (morada) él jugando a la Play en un sofá; 66 (roja) muy abrazado a una chica pelirroja.
El título dice "Encuentra las 4 diferencias" → la imagen tiene 3 (el título siempre dice uno más). Gemini hizo más:
se devuelven a B trozos de A (paneles alineados: B = A + 616/617 px en x).
- 65: quedan camiseta (fantasma/cohete → pizza), mando (blanco → negro) y cojín azul que falta; se quitan taza → lata y
  juegos → Nintendo Switch.
- 66: quedan pendiente (estrella → luna), bufanda (verde → mostaza) y escudo → estrella en su camiseta; se quita
  globo → cometa (con los pájaros).
Fuera de los marcos azules, el fondo crema se pinta del blanco de la banda para que no se vea un recuadro.

    python3 scripts/marryto/diferencias_dic65.py   (→ material/dic-65.jpg y dic-66.jpg)
"""
from pathlib import Path

import cv2
import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
MAT = RAIZ / "public/marryto/material"
FONDO = (255, 255, 255)  # RGB (14-dic: banda blanca, no gris)
# imagen, desplazamiento de B, zonas de A (x0, y0, x1, y1) que se copian a B
DIF = {
    "65": ("dif-65-play-gemini.jpg", 616, [(40, 515, 180, 620), (40, 560, 330, 720)]),
    "66": ("dif-66-abrazo-gemini.jpg", 617, [(350, 105, 612, 228)]),
}


def main():
    for n, (nombre, dx, zonas) in DIF.items():
        im = cv2.imread(str(MAT / "orig" / nombre)).astype(np.float32)
        for x0, y0, x1, y1 in zonas:
            a = im[y0:y1, x0:x1].copy()
            h, w = a.shape[:2]
            alfa = np.ones((h, w), np.float32)
            borde = 10  # transición suave en el borde del parche
            for i in range(borde):
                k = (i + 1) / (borde + 1)
                alfa[i, :] = np.minimum(alfa[i, :], k); alfa[-1 - i, :] = np.minimum(alfa[-1 - i, :], k)
                alfa[:, i] = np.minimum(alfa[:, i], k); alfa[:, -1 - i] = np.minimum(alfa[:, -1 - i], k)
            b = im[y0:y1, x0 + dx:x1 + dx]
            im[y0:y1, x0 + dx:x1 + dx] = a * alfa[..., None] + b * (1 - alfa[..., None])
        im = im.clip(0, 255).astype(np.uint8)
        # fondo crema conectado al borde → gris de la banda
        h, w = im.shape[:2]
        crema = (np.abs(im.astype(int) - im[5, 5].astype(int)).sum(2) < 30).astype(np.uint8)
        _, lab = cv2.connectedComponents(crema)
        fuera = np.isin(lab, np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) & (crema > 0)
        fuera = cv2.dilate(fuera.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        fuera &= (np.abs(im[..., 0].astype(int) - im[..., 2].astype(int)) < 60)  # no comerse el azul del marco
        im[fuera] = FONDO[::-1]
        ys, xs = np.where(~fuera)
        im = im[max(0, ys.min() - 2):ys.max() + 3, max(0, xs.min() - 2):xs.max() + 3]
        cv2.imwrite(str(MAT / f"dic-{n}.jpg"), im, [cv2.IMWRITE_JPEG_QUALITY, 95])
        print(n, im.shape[1], "x", im.shape[0])


if __name__ == "__main__":
    main()
