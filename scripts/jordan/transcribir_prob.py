"""Jay vlog 1: transcripción con la confianza de cada palabra (para no subtitular lo que no se entiende bien).

Pedido de Alejandro (29-nov): "cuando no entiendas muy bien lo que dicen las personas, mejor no pongas los
subtítulos". Guarda en public/jordan/transcripcion_p/<clip>.json los segmentos con avg_logprob, no_speech_prob y
cada palabra con su probabilidad. montaje.py solo subtitula frases claras.

    /home/user/tts/venv-asr/bin/python scripts/jordan/transcribir_prob.py IMG_0938 IMG_1070 …
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel

RAIZ = Path(__file__).resolve().parents[2]
J = RAIZ / "public/jordan"
MODELO = "/home/user/tts/modelos/whisper-turbo"
# 30-nov: vocabulario del vlog ("un maldito uber, no google", "carhartt", "north face"); salida en transcripcion_p2
PISTA = ("Vlog en español de Jay, dominicano en Barcelona, con su amiga Landis y su colega Ongu. Baloncesto, "
         "el curro, el bus a La Roca Village, Uber, taxi, Carhartt, North Face, Adidas, Superstar, Dr. Martens, "
         "botas, zapas, piedra, papel o tijera, chavales, Villa Mella.")


def main():
    sal = J / "transcripcion_p2"
    sal.mkdir(exist_ok=True)
    modelo = WhisperModel(MODELO, device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 4)
    for clip in sys.argv[1:]:
        dest = sal / f"{clip}.json"
        if dest.exists():
            continue
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(J / "proxies" / f"{clip}.mp4"), "-map", "0:a:0", "-ac", "1",
                              "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
        audio = np.frombuffer(raw, np.float32)
        segs, info = modelo.transcribe(audio, language="es", word_timestamps=True, vad_filter=True,
                                       condition_on_previous_text=False, beam_size=8, initial_prompt=PISTA)
        out = []
        for s in segs:
            out.append({"ini": s.start, "fin": s.end, "t": s.text, "lp": s.avg_logprob, "ns": s.no_speech_prob,
                        "w": [[w.word, w.start, w.end, round(w.probability, 3)] for w in (s.words or [])]})
        dest.write_text(json.dumps({"dur": len(audio) / 16000, "segs": out}, ensure_ascii=False))
        print(clip, len(out), "segmentos", flush=True)


if __name__ == "__main__":
    main()
