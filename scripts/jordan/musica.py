"""Jay vlog 1: canciones distintas por parte del día (ElevenLabs Music, permiso de Alejandro 29-nov).

Pedido: "la música se repite mucho en bucle, necesito que varíes muchísimo más de canciones" y "otra música en el
1v1". Cada pista se pide con composition_plan (secciones ≥ 3 s), instrumental, y se guarda en
public/jordan/musica/<nombre>.mp3. La clave va como secreto de red (cabecera xi-api-key la pone el proxy).

    python3 scripts/jordan/musica.py manana          # una
    python3 scripts/jordan/musica.py                 # todas las que falten
"""
import json
import sys
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SAL = RAIZ / "public/jordan/musica"
ESTILO = "instrumental, no vocals, clean modern mix, YouTube vlog background music, "
PISTAS = {
    # nombre: (estilos globales, [(sección, estilos, ms)])
    "manana": ("soft lo-fi hip hop, early morning, mellow Rhodes piano, vinyl crackle, warm, 78 bpm", [
        ("intro", "sparse piano and soft pads, sunrise feeling", 12000),
        ("groove", "lazy boom bap drums enter, warm bass, gentle", 45000),
        ("groove 2", "add soft guitar licks, same groove", 40000),
        ("outro", "drums drop out, piano fades", 10000)]),
    "preview": ("energetic hip hop montage beat, punchy drums, bright synth stabs, 95 bpm", [
        ("build", "riser, filtered drums", 4000),
        ("drop", "full punchy beat, catchy synth hook, exciting", 22000),
        ("tag", "short ending hit", 4000)]),
    "unouno": ("hard trap beat for basketball highlights, 808 bass, crisp hi hats, aggressive, 140 bpm half-time", [
        ("intro", "dark synth, building tension", 6000),
        ("drop", "hard 808s and hi hats, competitive energy", 35000),
        ("switch", "beat switch, even harder, bell melody", 30000),
        ("outro", "beat cuts to 808 tail", 5000)]),
    "curro": ("chill R&B hip hop instrumental, smooth electric piano, soft drums, relaxed workday, 85 bpm", [
        ("intro", "electric piano chords", 8000),
        ("groove", "soft drums and deep bass, smooth", 50000),
        ("groove 2", "add muted guitar, light percussion", 50000),
        ("outro", "fade out keys", 8000)]),
    "bus": ("dreamy chillwave, city travel, airy synths, light drums, 90 bpm", [
        ("intro", "airy pads, ticking hi hat", 8000),
        ("ride", "dreamy groove, plucky synth melody", 45000),
        ("ride 2", "variation, warm bass line", 35000),
        ("outro", "pads fade", 8000)]),
    "compras": ("upbeat funky house groove, shopping vibe, playful bass, claps, 118 bpm", [
        ("intro", "funky guitar and claps", 8000),
        ("groove", "four on the floor, playful bass, bright chords", 55000),
        ("break", "filtered break, then groove returns", 20000),
        ("groove 2", "full groove with vocal chops style synth (no words)", 45000),
        ("outro", "drums out", 8000)]),
    "adidas": ("jazzy hip hop, upbeat, saxophone riffs, bouncy drums, confident, 92 bpm", [
        ("intro", "sax riff", 8000),
        ("groove", "bouncy drums, upright bass, jazzy chords", 55000),
        ("groove 2", "sax solo over the groove", 45000),
        ("outro", "end on a chord", 8000)]),
    "noche": ("warm night lo-fi, cozy evening, soft guitar and keys, relaxed latin touch, 80 bpm", [
        ("intro", "nylon guitar, soft night ambience", 10000),
        ("groove", "lazy drums, soft bass, cozy", 50000),
        ("groove 2", "add light bongos and keys", 45000),
        ("outro", "guitar alone, fade", 12000)]),
    "outlet": ("chill pop funk, sunny outlet stroll, groovy bass, light guitar, handclaps, 105 bpm", [
        ("intro", "guitar riff and claps", 8000),
        ("groove", "groovy bass and drums, sunny", 50000),
        ("groove 2", "add synth melody, light and catchy", 50000),
        ("outro", "end on guitar", 8000)]),
    "piedra": ("playful quirky hip hop, comedic bouncy beat, pizzicato strings and marimba, 100 bpm", [
        ("intro", "pizzicato hook", 6000),
        ("groove", "bouncy drums, marimba, playful tension", 40000),
        ("groove 2", "same groove with whistle-like synth", 30000),
        ("outro", "short ending", 6000)]),
}


def generar(nombre):
    glob, secs = PISTAS[nombre]
    plan = {"positive_global_styles": [s.strip() for s in (ESTILO + glob).split(",")],
            "negative_global_styles": ["vocals", "singing", "lyrics", "rap"],
            "sections": [{"section_name": n, "positive_local_styles": [s.strip() for s in e.split(",")],
                          "negative_local_styles": [], "duration_ms": ms, "lines": []} for n, e, ms in secs]}
    cuerpo = json.dumps({"composition_plan": plan, "model_id": "music_v1"}).encode()
    req = urllib.request.Request("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192", data=cuerpo,
                                 headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=600) as r:
        datos = r.read()
    SAL.mkdir(parents=True, exist_ok=True)
    (SAL / f"{nombre}.mp3").write_bytes(datos)
    print(nombre, len(datos) // 1024, "KB", sum(ms for _, _, ms in secs) / 1000, "s", flush=True)


if __name__ == "__main__":
    import time
    for n in (sys.argv[1:] or [k for k in PISTAS if not (SAL / f"{k}.mp3").exists()]):
        for intento in range(6):
            try:
                generar(n)
                break
            except Exception as e:  # 429: demasiadas peticiones seguidas → esperar
                print(n, "reintento", intento + 1, e, flush=True)
                time.sleep(60 * (intento + 1))
        time.sleep(20)
