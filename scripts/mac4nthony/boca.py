"""Mac4nthony: apertura de la boca cuadro a cuadro en su grabación (no tiene sonido: actúa los diálogos en silencio).

El texto de cada frase tiene que aparecer justo cuando él empieza a mover la boca (corrección de Alejandro, 1-dic).
MediaPipe Face Landmarker: apertura = distancia labio interior arriba/abajo (13–14) / alto de la cara (10–152).
Guarda public/mac4nthony/boca.json: [t, apertura, ancho_cara] a 30 fps (None si no hay cara).

    PYTHONPATH=<mediapipe> python3 scripts/mac4nthony/boca.py <face_landmarker.task>
"""
import json
import subprocess
import sys
from pathlib import Path

import mediapipe as mp
import numpy as np
from mediapipe.tasks.python import BaseOptions, vision

RAIZ = Path(__file__).resolve().parents[2]
V = "/mnt/user-data/uploads/0f8615df-bb7d-4a37-be07-4bff7267e047/IMG_8830.MOV"
W, H = 540, 960

op = vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=sys.argv[1]), running_mode=vision.RunningMode.VIDEO, num_faces=1)
det = vision.FaceLandmarker.create_from_options(op)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", V, "-vf", f"scale={W}:{H},fps=30", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
out, i = [], 0
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3:
        break
    f = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    r = det.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(f)), int(i * 1000 / 30))
    if r.face_landmarks:
        L = r.face_landmarks[0]
        alto = np.hypot(L[10].x - L[152].x, (L[10].y - L[152].y) * H / W)
        ab = np.hypot(L[13].x - L[14].x, (L[13].y - L[14].y) * H / W)
        out.append([round(i / 30, 3), round(float(ab / alto), 4), round(float(alto), 4)])
    else:
        out.append([round(i / 30, 3), None, None])
    i += 1
(RAIZ / "public/mac4nthony/boca.json").write_text(json.dumps(out))
print(i, "cuadros", sum(1 for x in out if x[1] is not None), "con cara")
