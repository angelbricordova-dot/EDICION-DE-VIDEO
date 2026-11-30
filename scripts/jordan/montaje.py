"""Jay (IamKingJay) · vídeo 1: vlog con Landis + 1v1 con Ongu. Montaje v3 (correcciones de Alejandro, 29-nov).

Estructura (como la referencia y la primera versión): empieza con él a las 5:28 de la mañana en el pabellón
("¿lo puedes escuchar?… son las 5 y media de la mañana") → preview del día al pulso → el día en orden con la hora
de cada parte en texto fino (como "6.12am" de la referencia): entreno, 1v1 con Ongu, después del entreno, curro,
fin del turno, bus a La Roca, compras, Adidas, piedra-papel-tijera, vuelta y cena dominicana → final en negro con
texto pequeño ("suscríbete para más…"), como la referencia.

- Subtítulos como la referencia: pequeños, blancos, sin caja ni borde, abajo. Solo frases que whisper entiende bien
  (probabilidad media de las palabras ≥ 0,6): lo que no se entiende no se subtitula.
- Música: una canción distinta por parte del día (ElevenLabs, scripts/jordan/musica.py), sin bucles: cada canción
  sigue donde se quedó y, si se acaba, entra otra con fundido. Su voz se nivela clip a clip y la música va relativa
  a ella: 24 dB por debajo cuando habla, 18 en sus pausas, 12 en planos sin voz, 8 en la preview, 15 en el 1v1.
- Zoom muy sutil y suave de vez en cuando mientras habla (1,00↔1,04 con curva suave), planos de recurso con el
  tramo más nítido (±1,5 s), 1v1 centrado en los jugadores (el encuadre sigue su movimiento con un paneo suave).

    python3 scripts/jordan/montaje.py edl | borrador | final
"""
import json
import re
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
J = RAIZ / "public/jordan"
TR, TRP, TRP2 = J / "transcripcion", J / "transcripcion_p", J / "transcripcion_p2"
SR = 48000
GAP = 0.45
PRE, POST = 0.10, 0.20
XF = 0.30  # fundido cruzado entre escenas
GIRADOS = {"IMG_1095", "IMG_1125", "IMG_1136"}  # grabados de lado: transpose=2
NEGRO = "NEGRO"

# Escenas: (nombre, hora en pantalla, canciones en orden, planos)
# plano: (clip, segundos de voz | (desde, hasta) sin voz, opciones {saltar, hasta})
ESCENAS = [
    ("apertura", "5.28am", ["manana"], [("IMG_0938", 12, {"hasta_palabra": "mañana"})]),
    ("preview", None, ["preview"], "PREVIEW"),
    ("entreno", None, ["manana"], [("IMG_0938", 22, {"despues_palabra": "mañana"}), ("IMG_0939", (0.5, 3.0), {})]),
    ("1v1", "5.58am", ["unouno"], "1V1"),
    ("despues", "7.03am", ["manana", "curro"], [
        ("IMG_1070", 22, {}), ("IMG_1071", (20, 24), {}), ("IMG_1072", (40, 44), {}),
        ("IMG_1074", (20, 23.5), {})]),  # 30-nov (Jay): fuera IMG_1073 ("esto no debería estar aquí")
    ("negro1", None, ["curro"], "NEGRO"),  # 30-nov (Jay): pantalla negra antes del curro = cambio de lugar
    ("curro", "10.06am", ["curro", "outlet"], [("IMG_1078", 24, {}), ("IMG_1079", 26, {})]),
    ("fin", "5.47pm", ["curro", "outlet"], [("IMG_1086", 5, {})]),
    # 30-nov (Jay): en el bus, canción graciosa + zoom + "vine boom" cuando pone la cara de "¿por qué haces esto?";
    # luego "llegamos en 20 minutos" y la entrada al outlet para que la llegada tenga contexto
    ("bus", "6.40pm", ["bus"], [("IMG_1088", 28, {}), ("IMG_1088", 8, {"desde": 139.0, "hasta": 150.0}),
                                ("IMG_1090", 22, {"golpe": (8.45, 300, 250), "pistas": ["piedra"]})]),
    ("roca", "7.43pm", ["compras", "outlet"], [
        ("IMG_1093", (0.0, 3.3), {}), ("IMG_1092", 40, {"hasta": 60.0}),
        # piedra-papel-tijera entero hasta que se ve quién gana
        ("IMG_1095", 6, {"hasta": 7.0}), ("IMG_1095", (19.6, 39.8), {"voz": True}), ("IMG_1096", 7, {}), ("IMG_1097", 12, {}),
        ("IMG_1100", 3, {}), ("IMG_1101", 4, {}), ("IMG_1102", 4, {}),
        ("IMG_1103", 10, {}), ("IMG_1104", 14, {"quitar": [(3.0, 9.0)]}), ("IMG_1105", 12, {}), ("IMG_1107", 12, {}), ("IMG_1110", 15, {})]),
    ("adidas", "8.21pm", ["adidas", "outlet"], [
        ("IMG_1111", 12, {}), ("IMG_1112", 11, {}), ("IMG_1113", 12, {}), ("IMG_1115", 4, {}),
        ("IMG_1116", 30, {}),  # 30-nov (Jay): termina de explicar las zapas
         ("IMG_1117", 10, {}), ("IMG_1119", 7, {}), ("IMG_1120", 15, {}), ("IMG_1121", 20, {})]),
    ("piedra", "8.41pm", ["piedra", "compras"], [("IMG_1122", 20, {}), ("IMG_1123", 5, {}), ("IMG_1124", 14, {}), ("IMG_1125", 3, {})]),
    ("vuelta", "8.53pm", ["noche", "bus"], [("IMG_1126", 8, {}), ("IMG_1127", 9, {}), ("IMG_1129", 13, {})]),
    ("cena", "10.35pm", ["noche", "manana"], [
        ("IMG_1130", 6, {}), ("IMG_1131", 7, {}), ("IMG_1132", 9, {}), ("IMG_1133", 20, {}),
        ("IMG_1135", 7, {}), ("IMG_1136", 12, {})]),
    ("final", None, ["noche"], "FINAL"),
]
# preview del día: planos sin voz al pulso de su canción (2 pulsos cada uno)
PREVIEW = [("IMG_0939", 1.0), ("IMG_1072", 41.0), ("IMG_0103", 735.0), ("IMG_0103", 833.5), ("IMG_1078", 8.0),
           ("IMG_1092", 30.0), ("IMG_1104", 30.0), ("IMG_1110", 60.0), ("IMG_1120", 50.0), ("IMG_1122", 3.0),
           ("IMG_1126", 2.0), ("IMG_1133", 6.0)]
# 1v1: tiros al aro (movimiento de la red) · 3,5 s antes y 1,2 después; zoom que avanza; repeticiones lentas
# 30-nov (Jay): 3 fallos guapos + todas las canastas buenas de Jay (sudadera negra) y Ongu (gris, trenzas), sin
# repeticiones ni golpe. Canastas comprobadas siguiendo el balón: entra desde arriba y cae por el centro de la red.
TIROS = [138.3, 166.65, 268.65, 296.95, 384.05, 837.05, 1091.55, 1297.65, 1568.0]
FALLOS = {166.65, 296.95, 837.05}
REPETIR = set()
ARO_Y = 190  # altura del aro en el proxy: el encuadre lo mantiene dentro
FINAL = [(0.0, 1.6, "suscríbete para más"), (1.6, 5.4, "me ayuda mucho a seguir subiendo contenido para ustedes :)")]
# textos clave: (clip, palabra que lo dispara, texto)
CLAVES = [("IMG_1079", r"baloncesto|baguncesto", "todo por el baloncesto"),
          ("IMG_1105", r"martens", "dr. martens · 90 €"), ("IMG_1111", r"adidas", "mi tienda favorita"),
          ("IMG_1112", r"80", "mochila · 80 €"), ("IMG_1113", r"superstar", "superstar · 84 €"),
          ("IMG_1121", r"79", "79 €"), ("IMG_1122", r"gané", "yo gané"),
          ("IMG_1133", r"salami", "salami · queso frito · huevo · plátano"), ("IMG_1133", r"villamella|villa", "villa mella")]
P_MIN = 0.5  # confianza media mínima para subtitular una frase (30-nov: faltaban subtítulos)


# 30-nov (Jay): lo que se oyó mal. (clip, patrón sobre el texto en minúsculas, texto correcto); None = sin subtítulo
CORRECCIONES = [
    ("IMG_1092", r"maldito google", "maldito uber"),
    ("IMG_1092", r"no quiero (ni )?preguntar( lo que me sabe?r?)?", "no quiero ni saber"),
    ("IMG_1092", r"50 horas", "50 euros"),
    ("IMG_1092", r"¿tú te acuerdas cuánto es esa mañana, verdad\?", None),
    ("IMG_1097", r"\bcarhap\w*", "Carhartt"),
    ("IMG_1107", r"\bnorfolk\b|\bnorface\b|\bnorth face\b", "North Face"),
    ("IMG_1104", r"doctor mart[ií]n", "Dr. Martens"),
    ("IMG_1105", r"pueta", "bota"),
    ("IMG_1090", r"horias de terror", "historias de terror"),
    ("IMG_1105", r"es que te dije que tengo truco.*", None),
]


def corregir(clip, ws):
    for c, patron, nuevo in CORRECCIONES:
        if c != clip:
            continue
        txt, pos = "", []
        for i, w in enumerate(ws):
            ini = len(txt)
            txt += w[0].lower() + " "
            pos.append((ini, len(txt) - 1))
        for m in reversed(list(re.finditer(patron, txt))):
            idx = [i for i, (a, b) in enumerate(pos) if a < m.end() and b > m.start()]
            if not idx:
                continue
            i0, i1 = idx[0], idx[-1]
            if nuevo is None:
                ws = ws[:i0] + [(w[0], w[1], w[2], 0.0) for w in ws[i0:i1 + 1]] + ws[i1 + 1:]
                continue
            nw = nuevo.split()
            # lo que había antes de la coincidencia dentro de la primera palabra y después en la última se conserva
            pre = txt[pos[i0][0]:m.start()].strip()
            post = txt[m.end():pos[i1][1]].strip()
            if post and not re.search(r"\w", post):  # solo puntuación: va pegada a la última palabra
                nw[-1] += post
                post = ""
            nw = ([pre] if pre else []) + nw + ([post] if post else [])
            a, b = ws[i0][1], ws[i1][2]
            paso = (b - a) / len(nw)
            ws = ws[:i0] + [(x, a + k * paso, a + (k + 1) * paso, 1.0) for k, x in enumerate(nw)] + ws[i1 + 1:]
    return ws


def palabras(clip):
    """(palabra, inicio, fin, probabilidad) — de la transcripción con confianza (la de vocabulario si existe)."""
    for carpeta in (TRP2, TRP):
        if (carpeta / f"{clip}.json").exists():
            d = json.loads((carpeta / f"{clip}.json").read_text())
            ws = [(w.strip(), a, b, p if s["ns"] < 0.6 else 0.0) for s in d["segs"] for w, a, b, p in s["w"] if w.strip()]
            return corregir(clip, ws)
    d = json.loads((TR / f"{clip}.json").read_text())
    return [(w.strip(), a, b, 1.0) for s in d["segs"] for w, a, b in s["w"] if w.strip()]


def limpio(w):
    return re.sub(r"[^\wáéíóúñ]", "", w.lower())


def frases(clip, presupuesto, op):
    ws = palabras(clip)
    if op.get("hasta_palabra"):
        k = next(i for i, w in enumerate(ws) if limpio(w[0]) == op["hasta_palabra"])
        ws = ws[:k + 1]
    if op.get("despues_palabra"):
        k = next(i for i, w in enumerate(ws) if limpio(w[0]) == op["despues_palabra"])
        ws = ws[k + 1:]
    if op.get("desde") is not None:
        ws = [w for w in ws if w[1] >= op["desde"]]
    if op.get("hasta") is not None:
        ws = [w for w in ws if w[2] <= op["hasta"]]
    for q0, q1 in op.get("quitar", []):
        ws = [w for w in ws if w[2] <= q0 or w[1] >= q1]
    if not ws:
        return []
    tramos = [[ws[0][1], ws[0][2], [ws[0]]]]
    for w in ws[1:]:
        if w[1] - tramos[-1][1] < GAP:
            tramos[-1][1] = w[2]
            tramos[-1][2].append(w)
        else:
            tramos.append([w[1], w[2], [w]])
    out, usado = [], 0.0
    for a, b, pal in tramos:
        if usado >= presupuesto:
            break
        out.append((max(0.0, a - PRE), b + POST, pal))
        usado += b - a
    return out


def cache(nombre, calc):
    ruta = J / f"_cache_{nombre}.json"
    datos = json.loads(ruta.read_text()) if ruta.exists() else {}
    def get(clave, *args):
        if clave not in datos:
            datos[clave] = calc(*args)
            ruta.write_text(json.dumps(datos))
        return datos[clave]
    return get


def _gris(clip, a, dur, fps=10, w=240, h=135):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, a):.3f}", "-t", f"{dur:.3f}", "-i", str(J / "proxies" / f"{clip}.mp4"),
                          "-vf", f"fps={fps},scale={w}:{h},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)


def _mejor_ventana(clip, a, L, rango=1.5):
    """Inicio del tramo de L s más nítido y estable dentro de a ± rango (planos de recurso)."""
    f = _gris(clip, a - rango, L + 2 * rango)
    if len(f) < 3:
        return a
    lap = np.abs(f[:, 1:-1, 1:-1] * 4 - f[:, :-2, 1:-1] - f[:, 2:, 1:-1] - f[:, 1:-1, :-2] - f[:, 1:-1, 2:])
    nit = lap.reshape(len(f), -1).var(1)
    mov = np.r_[0, np.abs(np.diff(f, axis=0)).mean((1, 2))]
    pun = nit / (nit.mean() + 1e-6) - 0.08 * mov / (mov.mean() + 1e-6)
    n = int(L * 10)
    sc = [pun[i:i + n].mean() for i in range(0, max(1, len(pun) - n + 1))]
    return round(max(0.0, a - rango) + int(np.argmax(sc)) / 10, 2)


def _centros_1v1(a, dur):
    """Centro del movimiento (jugadores) al principio y al final del tramo, en píxeles del proxy 960×540."""
    f = _gris("IMG_0103", a, dur)
    d = np.abs(np.diff(f, axis=0))
    d[d < 18] = 0
    ys, xs = np.mgrid[0:135, 0:240]
    def centro(m):
        m = m.sum(0) + 1e-6
        return [float((m * xs).sum() / m.sum() * 4), float((m * ys).sum() / m.sum() * 4)]
    mitad = max(1, len(d) // 2)
    return [centro(d[:mitad]), centro(d[mitad:])]


def pulso(ruta):
    """Periodo del pulso (s) por autocorrelación de la envolvente de ataques."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ruta), "-ac", "1", "-ar", "8000", "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32)
    hop = 80
    e = np.sqrt(np.convolve(x ** 2, np.ones(400) / 400, "same")[::hop])
    o = np.maximum(0, np.diff(e))
    o -= o.mean()
    ac = np.correlate(o, o, "full")[len(o) - 1:]
    lo, hi = int(0.4 * 100), int(1.0 * 100)
    return (lo + int(np.argmax(ac[lo:hi]))) / 100


def edl():
    cortes = []
    ventana = cache("ventanas", _mejor_ventana)
    centros = cache("centros", _centros_1v1)

    def add(**c):
        c.setdefault("pal", []); c.setdefault("zoom", None); c.setdefault("vel", 1.0); c.setdefault("voz", True)
        c.setdefault("rotulo", None); c.setdefault("sfx", None); c.setdefault("textos", [])
        cortes.append(c)

    def zoom_1v1(a, dur, z0, z1):
        (x0, y0), (x1, y1) = centros(f"{a:.2f}-{dur:.2f}", a, dur)
        # centrado en los jugadores, un poco hacia arriba para que el aro (y≈190) no se salga
        def y(v):
            return min(max(v - 30, ARO_Y + 540 / (2 * z1) - 40), 540 - 540 / (2 * z1))
        return {"c0": (x0, y(y0)), "c1": (x1, y(y1)), "z0": z0, "z1": z1}

    beat = pulso(J / "musica/preview.mp3")
    for nombre, hora, pistas, planos in ESCENAS:
        primero = True
        comun = dict(escena=nombre, pistas=pistas)
        if planos == "PREVIEW":
            for k, (clip, t0) in enumerate(PREVIEW):
                L = (2 if beat > 0.55 else 3) * beat  # cada plano 2 pulsos (3 si el pulso medido es el de media parte)
                a = t0 if clip == "IMG_0103" else ventana(f"{clip}@{t0}+{L:.2f}", clip, t0, L, 1.0)
                add(clip=clip, a=a, b=a + L, voz=False, sfx="whoosh" if k == 0 else None,
                    zoom=zoom_1v1(a, L, 1.6, 1.7) if clip == "IMG_0103" else {"c0": (480, 270), "c1": (480, 270), "z0": 1.0, "z1": 1.06},
                    **comun)
            continue
        if planos == "1V1":
            for k, t in enumerate(TIROS):
                add(clip="IMG_0103", a=t - 3.5, b=t + (1.2 if t in FALLOS else 1.6), voz=True, zoom=zoom_1v1(t - 3.5, 4.7, 1.5, 1.75),
                    rotulo=hora if k == 0 else None, **comun)
                if t in REPETIR:
                    add(clip="IMG_0103", a=t - 1.2, b=t + 0.6, vel=0.5, voz=False, zoom=zoom_1v1(t - 1.2, 1.8, 1.9, 2.05),
                        sfx="boom", **comun)
            continue
        if planos == "NEGRO":
            add(clip=NEGRO, a=0.0, b=0.7, voz=False, **comun)
            continue
        if planos == "FINAL":
            add(clip=NEGRO, a=0.0, b=FINAL[-1][1], voz=False, textos=FINAL, **comun)
            continue
        for clip, p, op in planos:
            cm = dict(comun, pistas=op.get("pistas", pistas))
            if isinstance(p, tuple):
                L = p[1] - p[0]
                if op.get("voz"):  # tramo seguido con su sonido (p. ej. el juego entero)
                    pal = [w for w in palabras(clip) if p[0] <= w[1] and w[2] <= p[1]]
                    add(clip=clip, a=p[0], b=p[1], pal=pal, rotulo=hora if primero else None, **cm)
                else:
                    a = ventana(f"{clip}@{p[0]}+{L:.2f}", clip, p[0], L)
                    add(clip=clip, a=a, b=a + L, voz=False, rotulo=hora if primero else None, **cm)
                primero = False
                continue
            trozos = frases(clip, p, op)
            if op.get("golpe"):  # corte con zoom de golpe a la cara + "vine boom"
                tg, gx, gy = op["golpe"]
                nuevos = []
                for a, b, pal in trozos:
                    if a < tg <= b + 1.5:
                        nuevos.append((a, tg, [w for w in pal if w[2] <= tg], None))
                        nuevos.append((tg, max(b, tg + 1.2), [w for w in pal if w[2] > tg], tg))
                    else:
                        nuevos.append((a, b, pal, None))
                trozos = nuevos
            else:
                trozos = [(a, b, pal, None) for a, b, pal in trozos]
            for a, b, pal, g in trozos:
                extra = {}
                if g is not None:
                    extra = dict(zoom={"c0": (gx, gy), "c1": (gx, gy), "z0": 1.38, "z1": 1.45}, sfx="vineboom")
                add(clip=clip, a=round(a, 3), b=round(b, 3), pal=pal, rotulo=hora if primero else None, **extra, **cm)
                primero = False
    # zoom muy sutil de vez en cuando mientras habla; recursos casi quietos; fundido cruzado al cambiar de escena
    t, k = 0.0, 0
    for i, c in enumerate(cortes):
        if c["zoom"] is None:
            if c["pal"]:
                z = [(1.0, 1.04), (1.0, 1.0), (1.04, 1.0), (1.0, 1.0)][k % 4]
                k += 1
            else:
                z = (1.0, 1.025)
            c["zoom"] = {"c0": (480, 270), "c1": (480, 270), "z0": z[0], "z1": z[1]}
        c["xf"] = i > 0 and c["escena"] != cortes[i - 1]["escena"] and c["escena"] != "preview" and cortes[i - 1]["clip"] != NEGRO
        c["desde_negro"] = i > 0 and cortes[i - 1]["clip"] == NEGRO and c["clip"] != NEGRO
        if c["xf"]:
            t -= XF  # 18 fotogramas
        nf = max(30, round((c["b"] - c["a"]) / c["vel"] * 60))  # duración exacta en fotogramas de 60 fps
        c["dur"] = round(nf / 60, 5)
        c["b"] = round(c["a"] + c["dur"] * c["vel"], 5)
        c["t"] = round(t, 5)
        t += c["dur"]
    return cortes, t


def ass(cortes, ruta):
    def ts(x):
        x = max(0.0, x)
        return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
    cab = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Inter Medium,44,&H00FFFFFF,&H00FFFFFF,&H00000000,&H98000000,0,0,0,0,100,100,0.3,0,1,0,1.3,2,240,240,72,1
Style: Hora,Inter Medium,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0.5,0,1,0,2.2,5,100,100,0,1
Style: Clave,Inter Medium,50,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0.5,0,1,0,1.8,8,200,200,110,1
Style: Fin,Inter Medium,36,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0.3,0,1,0,0,5,100,100,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev, subs = [], []
    hechas, omitidas = set(), 0
    for c in cortes:
        fin_c = c["t"] + c["dur"]
        if c.get("rotulo"):
            ev.append(f"Dialogue: 2,{ts(c['t'] + 0.35)},{ts(min(fin_c, c['t'] + 3.0))},Hora,,0,0,0,,"
                      f"{{\\pos(1250,500)\\fad(450,500)\\blur6\\t(0,500,\\blur0)}}{c['rotulo']}")
        for a, b, tx in c["textos"]:
            ev.append(f"Dialogue: 2,{ts(c['t'] + a)},{ts(c['t'] + b)},Fin,,0,0,0,,{{\\fad(250,250)}}{tx}")
        bloque = []
        def cerrar():
            nonlocal omitidas
            if bloque:
                if np.mean([x[3] for x in bloque]) >= P_MIN and min(x[3] for x in bloque) >= 0.1:
                    subs.append((bloque[0][1], bloque[-1][2], " ".join(x[0] for x in bloque)))
                else:
                    omitidas += 1
        for w, a, b, p in c["pal"]:
            ta, tb = c["t"] + (a - c["a"]), c["t"] + (b - c["a"])
            if ta < c["t"] - 0.01 or tb > fin_c + 0.05:
                continue
            for k, (clip, patron, texto) in enumerate(CLAVES):
                if k not in hechas and clip == c["clip"] and re.search(patron, w.lower()):
                    hechas.add(k)
                    ev.append(f"Dialogue: 3,{ts(ta)},{ts(ta + 2.0)},Clave,,0,0,0,,{{\\fad(200,300)}}{texto}")
            bloque.append((w, ta, tb, p))
            texto = " ".join(x[0] for x in bloque)
            if len(texto) > 34 or w.endswith((".", "?", "!", ",")):
                cerrar()
                bloque = []
        cerrar()
    subs.sort()
    for i, (a, b, tx) in enumerate(subs):
        fin = min(b + 0.3, subs[i + 1][0]) if i + 1 < len(subs) else b + 0.3
        tx = tx.lower().replace("{", "(").replace("}", ")")
        ev.append(f"Dialogue: 1,{ts(a)},{ts(fin)},Sub,,0,0,0,,{tx}")
    ruta.write_text(cab + "\n".join(ev) + "\n")
    return len(subs), omitidas, len(hechas)


def vf_plano(c, W, H, off=0.0):
    """Girar si hace falta; zoom y paneo continuos con curva suave (escala a 2× por fotograma y recorte fijo:
    medio píxel por paso, sin tirones); velocidad. `off`: segundos de origen ya pasados (cola de un fundido)."""
    f = ["setpts=PTS-STARTPTS"]
    if c["clip"] == NEGRO:
        return f + ["fps=60", "setsar=1", "format=yuv420p"]
    if c["clip"] in GIRADOS:
        f.append("transpose=2")
    zm = c["zoom"]
    src = c["b"] - c["a"]
    e = f"(0.5-0.5*cos(PI*min((t+{off:.3f})/{src:.3f},1)))"
    z = f"({zm['z0']}+({zm['z1'] - zm['z0']:.4f})*{e})"
    (x0, y0), (x1, y1) = zm["c0"], zm["c1"]
    cx = f"({x0 / 960:.4f}+({(x1 - x0) / 960:.4f})*{e})"
    cy = f"({y0 / 540:.4f}+({(y1 - y0) / 540:.4f})*{e})"
    f.append(f"scale=w='2*trunc({W}*{z})':h='2*trunc({H}*{z})':eval=frame:flags=bicubic")
    f.append(f"crop={2 * W}:{2 * H}:'min(max({cx}*iw-{W},0),iw-{2 * W})':'min(max({cy}*ih-{H},0),ih-{2 * H})'")
    f.append(f"scale={W}:{H}:flags=lanczos")
    if c["vel"] != 1.0:
        f.append(f"setpts=PTS/{c['vel']},minterpolate=fps=60:mi_mode=blend")
    f += ["fps=60", "setsar=1", "format=yuv420p"]
    if c.get("desde_negro") and off == 0.0:
        f.append("fade=t=in:st=0:d=0.45")
    return f


def af_plano(c):
    af = ["aresample=48000", "aformat=channel_layouts=stereo"]
    if c["vel"] != 1.0:
        af.append(f"atempo={c['vel']}")
    if not c["voz"]:
        af.append("volume=0")
    return af


def main():
    modo = sys.argv[1] if len(sys.argv) > 1 else "borrador"
    cortes, dur = edl()
    (RAIZ / "src/jordan").mkdir(exist_ok=True)
    (RAIZ / "src/jordan/edl.json").write_text(json.dumps({"duracion": round(dur, 2), "cortes": cortes}, ensure_ascii=False, indent=1))
    n_subs, n_omit, n_claves = ass(cortes, J / "subs.ass")
    print(f"{len(cortes)} cortes · {dur / 60:.2f} min · {n_subs} subtítulos ({n_omit} frases sin subtítulo por poco claras) · "
          f"{n_claves} textos clave", flush=True)
    if modo == "edl":
        return
    if modo == "audio":
        solo_audio(cortes, dur)
        return
    final = modo == "final"
    W, H = (1920, 1080) if final else (960, 540)
    seg_dir = J / f"seg_{modo}"
    seg_dir.mkdir(exist_ok=True)
    estado = {"url": None, "t": 0.0}
    indice = None
    if final:
        sys.path.insert(0, str(Path(__file__).parent))
        from proxies import url_nueva
        indice = {Path(i["nombre"]).stem: i for i in json.loads((J / "indice.json").read_text())}

    def entrada(clip, a, durac):
        if clip == NEGRO:
            return ["-f", "lavfi", "-t", f"{durac:.3f}", "-i",
                    f"color=c=black:s={W}x{H}:r=60[out0];anullsrc=r={SR}:cl=stereo[out1]"]
        if final:
            if time.time() - estado["t"] > 35 * 60:
                estado["url"], estado["t"] = url_nueva(), time.time()
            it = indice[clip]
            return ["-protocol_whitelist", "subfile,https,http,tls,tcp,crypto,file", "-ss", f"{a:.3f}", "-t", f"{durac:.3f}",
                    "-i", f"subfile,,start,{it['datos']},end,{it['datos'] + it['tam']},,:{estado['url']}"]
        return ["-ss", f"{a:.3f}", "-t", f"{durac:.3f}", "-i", str(J / "proxies" / f"{clip}.mp4")]

    def vin(k, clip):
        return f"[{k}:v]" if clip != NEGRO else f"[{k}:0]"

    def ain(k, clip):
        return f"[{k}:a]" if clip != NEGRO else f"[{k}:1]"

    subs = str(J / "subs.ass").replace(":", "\\:")
    fuentes = str(J / "fuentes")
    cod = ["-c:v", "libx264", "-preset", "medium" if final else "veryfast", "-crf", "21" if final else "24",
           "-maxrate", "4800k" if final else "3M", "-bufsize", "9600k" if final else "6M", "-pix_fmt", "yuv420p",
           "-g", "120", "-bf", "2", "-f", "mpegts"]
    lista = []
    for i, c in enumerate(cortes):
        out = seg_dir / f"{i:04d}.ts"
        wav = out.with_suffix(".wav")
        lista.append(out)
        if out.exists() and out.stat().st_size > 1000 and wav.exists():
            continue
        sig_xf = i + 1 < len(cortes) and cortes[i + 1]["xf"]
        # este plano se corta XF antes si el siguiente entra con fundido (esa cola va en el segmento del siguiente)
        b = c["b"] - (XF * c["vel"] if sig_xf else 0.0)
        L = round(c["dur"] - (XF if sig_xf else 0.0), 5)
        exacto = ["tpad=stop_mode=clone:stop_duration=0.2", f"trim=duration={L}"]
        aexacto = f"apad=whole_dur={L},atrim=duration={L}"
        sub = [*exacto, f"setpts=PTS-STARTPTS+{c['t']:.4f}/TB", f"subtitles={subs}:fontsdir={fuentes}", "setpts=PTS-STARTPTS"]
        if c["xf"]:
            p = cortes[i - 1]
            cola = XF * p["vel"]
            ent = entrada(p["clip"], p["b"] - cola, cola) + entrada(c["clip"], c["a"], b - c["a"])
            fc = (f"{vin(0, p['clip'])}{','.join(vf_plano(p, W, H, off=p['b'] - p['a'] - cola))}[pv];"
                  f"{vin(1, c['clip'])}{','.join(vf_plano(c, W, H))}[nv];"
                  f"[pv][nv]xfade=transition=fade:duration={XF}:offset=0,{','.join(sub)}[v];"
                  f"{ain(0, p['clip'])}{','.join(af_plano(p))}[pa];{ain(1, c['clip'])}{','.join(af_plano(c))}[na];"
                  f"[pa][na]acrossfade=d={XF - 0.01}:c1=qsin:c2=qsin,{aexacto},afade=t=out:st={L - 0.03:.4f}:d=0.03[a]")
        else:
            ent = entrada(c["clip"], c["a"], b - c["a"])
            fc = (f"{vin(0, c['clip'])}{','.join(vf_plano(c, W, H) + sub)}[v];"
                  f"{ain(0, c['clip'])}{','.join(af_plano(c))},afade=t=in:d=0.015,{aexacto},afade=t=out:st={L - 0.03:.4f}:d=0.03[a]")
        r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *ent, "-filter_complex", fc, "-map", "[v]", *cod, str(out),
                            "-map", "[a]", "-c:a", "pcm_s16le", "-ar", str(SR), "-ac", "2", str(wav)], capture_output=True, text=True)
        if r.returncode:
            print("FALLO", i, c["clip"], r.stderr[-600:], flush=True)
            out.unlink(missing_ok=True)
        else:
            print(i, c["clip"], round(c["dur"], 2), flush=True)
    cat = J / f"_cat_{modo}.txt"
    cat.write_text("".join(f"file '{p}'\n" for p in lista))
    voz = J / "_voz.wav"
    import wave
    with wave.open(str(voz), "wb") as o:  # audio exacto: muestras seguidas, sin huecos
        o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR)
        for p in lista:
            with wave.open(str(p.with_suffix(".wav"))) as w_:
                o.writeframes(w_.readframes(w_.getnframes()))
    for p in lista:  # ya no hacen falta (disco justo)
        p.with_suffix(".wav").unlink()
    mezcla(voz, cortes, dur, J / "mezcla.wav")
    voz.unlink(missing_ok=True)
    destino = RAIZ / "out/jordan" / ("borrador.mp4" if not final else "vlog1-final.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(cat), "-i", str(J / "mezcla.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest",
                    "-movflags", "+faststart", str(destino)], check=True)
    cat.unlink()
    print("listo", destino, round(dur, 2))


def solo_audio(cortes, dur):
    """Rehace solo el sonido (voz de los proxies, mismos cortes y fundidos) y lo monta sobre el vídeo final."""
    import wave
    voz = J / "_voz.wav"
    with wave.open(str(voz), "wb") as o:
        o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR)
        for i, c in enumerate(cortes):
            sig_xf = i + 1 < len(cortes) and cortes[i + 1]["xf"]
            b = c["b"] - (XF * c["vel"] if sig_xf else 0.0)
            L = round(c["dur"] - (XF if sig_xf else 0.0), 5)
            nmuestras = int(round(L * SR))
            if c["clip"] == NEGRO or not c["voz"]:
                o.writeframes(np.zeros((nmuestras, 2), np.int16).tobytes())
                continue
            ent = ["-ss", f"{c['a']:.3f}", "-t", f"{b - c['a']:.3f}", "-i", str(J / "proxies" / f"{c['clip']}.mp4")]
            if c["xf"] and cortes[i - 1]["clip"] != NEGRO and cortes[i - 1]["voz"]:
                p = cortes[i - 1]
                cola = XF * p["vel"]
                ent = ["-ss", f"{p['b'] - cola:.3f}", "-t", f"{cola:.3f}", "-i", str(J / "proxies" / f"{p['clip']}.mp4")] + ent
                fc = (f"[0:a]{','.join(af_plano(p))}[pa];[1:a]{','.join(af_plano(c))}[na];"
                      f"[pa][na]acrossfade=d={XF - 0.01}:c1=qsin:c2=qsin,apad=whole_dur={L},atrim=duration={L},"
                      f"afade=t=out:st={L - 0.03:.4f}:d=0.03[a]")
            else:
                fc = (f"[0:a]{','.join(af_plano(c))},afade=t=in:d=0.015,apad=whole_dur={L},atrim=duration={L},"
                      f"afade=t=out:st={L - 0.03:.4f}:d=0.03[a]")
            raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", *ent, "-filter_complex", fc, "-map", "[a]", "-ac", "2",
                                  "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
            x = np.frombuffer(raw, np.int16).reshape(-1, 2)
            x = np.pad(x[:nmuestras], ((0, max(0, nmuestras - len(x))), (0, 0)))
            o.writeframes(x.tobytes())
    mezcla(voz, cortes, dur, J / "mezcla.wav")
    destino = RAIZ / "out/jordan/vlog1-final.mp4"
    tmp = destino.with_name("_vlog1-final-tmp.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(destino), "-i", str(J / "mezcla.wav"), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", str(tmp)], check=True)
    tmp.replace(destino)
    print("listo (solo audio)", destino)


def leer(r, canales=2):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(r), "-ac", str(canales), "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, canales).copy()


def db(x):
    return 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-9)


def mezcla(voz_wav, cortes, dur, ruta):
    """Voz + sfx + música. Cada escena toma sus canciones en orden, cada canción sigue donde se quedó (nunca vuelve a
    empezar) y al acabarse entra la siguiente con fundido de 1,2 s. Niveles relativos a la voz de Jay."""
    n = int(dur * SR)
    voz = leer(voz_wav)
    Path(voz_wav).unlink()
    voz = np.pad(voz[:n], ((0, max(0, n - len(voz))), (0, 0)))
    # nivelar la voz clip a clip: cada clip de iPhone se grabó a un volumen distinto (−28 a −12 dB); todos al nivel
    # medio (máx. +14 dB / −8 dB) para que la música quede siempre por debajo de su voz
    por_clip = {}
    for c in cortes:
        for w, a, b, p in c["pal"]:
            i0, i1 = int((c["t"] + a - c["a"]) * SR), int((c["t"] + b - c["a"]) * SR)
            por_clip.setdefault(c["clip"], []).append(voz[max(0, i0):i1])
    nivel = {k: db(np.concatenate(v)) for k, v in por_clip.items()}
    ref = float(np.median(list(nivel.values()))) if nivel else -26.0
    g = np.ones(n, np.float32)
    for c in cortes:
        if c["clip"] in nivel:
            i0, i1 = int(c["t"] * SR), int((c["t"] + c["dur"]) * SR)
            g[i0:i1] = 10 ** (np.clip(ref - nivel[c["clip"]], -8, 14) / 20)
    k = int(0.03 * SR)
    g = np.convolve(g, np.ones(k) / k, "same").astype(np.float32)
    voz = voz * g[:, None]
    print("voz por clip (dB):", {k: round(v, 1) for k, v in sorted(nivel.items())}, "→ todos a", round(ref, 1), flush=True)
    canciones, cursor = {}, {}
    def cancion(nombre):
        if nombre not in canciones:
            x = leer(J / f"musica/{nombre}.mp3")
            activo = x[np.abs(x).max(1) > 0.01]
            canciones[nombre] = x / (10 ** (db(activo) / 20))  # a 0 dB RMS
            cursor[nombre] = 0
        return canciones[nombre]
    mus = np.zeros((n, 2), np.float32)
    F = int(1.2 * SR)
    usadas = []
    bloques, ini = [], 0
    for i, c in enumerate(cortes):
        if i + 1 == len(cortes) or (cortes[i + 1]["escena"], cortes[i + 1]["pistas"]) != (c["escena"], c["pistas"]):
            bloques.append((cortes[ini]["t"], c["t"] + c["dur"], c["pistas"], c["escena"]))
            ini = i + 1
    for t0, t1, pistas, esc in bloques:
        pos, fin = int(t0 * SR), min(n, int(t1 * SR) + F)
        cola = list(pistas) + [p.stem for p in sorted((J / "musica").glob("*.mp3")) if p.stem not in pistas and p.stem != "vlog1"]
        while pos < fin - F:
            nom = next((p for p in cola if len(cancion(p)) - cursor[p] > 4 * SR), None)
            if nom is None:
                break
            x = cancion(nom)
            k = min(fin - pos, len(x) - cursor[nom])
            trozo = x[cursor[nom]:cursor[nom] + k].copy()
            f = min(F, k // 2)
            trozo[:f] *= np.linspace(0, 1, f)[:, None]
            trozo[-f:] *= np.linspace(1, 0, f)[:, None]
            mus[pos:pos + k] += trozo
            cursor[nom] += max(0, k - F)  # la próxima vez sigue donde se quedó (menos el fundido)
            usadas.append((esc, nom, round(pos / SR, 1), round(k / SR, 1)))
            pos += max(SR, k - F)
    # ganancia de la música (dB relativos a la voz)
    gdb = np.full(n, ref - 18.0, np.float32)
    for c in cortes:
        i0, i1 = int(c["t"] * SR), int((c["t"] + c["dur"]) * SR)
        if c["escena"] == "preview":
            gdb[i0:i1] = ref - 8
        elif c["clip"] == NEGRO:
            gdb[i0:i1] = ref - 14
        elif c["escena"] == "1v1":
            gdb[i0:i1] = ref - 15
        elif not c["voz"] or not c["pal"]:
            gdb[i0:i1] = ref - 12
        for w, a, b, p in c["pal"]:
            j0, j1 = int((c["t"] + (a - c["a"]) - 0.2) * SR), int((c["t"] + (b - c["a"]) + 0.3) * SR)
            gdb[max(0, j0):j1] = np.minimum(gdb[max(0, j0):j1], ref - 24)
    k = int(0.4 * SR)
    gdb = np.convolve(gdb, np.ones(k) / k, "same").astype(np.float32)
    x = voz + mus * (10 ** (gdb / 20))[:, None]
    # final: la música se apaga en el último segundo y medio
    f = int(1.5 * SR)
    x[-f:] *= np.linspace(1, 0, f)[:, None]
    for c in cortes:
        if c.get("sfx"):
            s = leer(J / "sfx" / f"SFX_{c['sfx']}.wav")
            i0 = int(c["t"] * SR)
            x[i0:i0 + len(s)] += s[: n - i0] * {"vineboom": 0.5}.get(c["sfx"], 0.3)
    for u in usadas:
        print("música", *u)
    tmp = J / "_mezcla_tmp.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", str(tmp)], input=x.astype(np.float32).tobytes(), check=True)
    # −14 LUFS: medir y aplicar
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(tmp), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    # ganancia fija + limitador de picos (loudnorm, si no le cabe la ganancia, pasa a modo dinámico y sube la música)
    af = f"volume={-14 - float(m['input_i']):.2f}dB,alimiter=limit=0.74:attack=5:release=60:level=false"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-af", af, "-ar", str(SR), str(ruta)], check=True)
    tmp.unlink()


if __name__ == "__main__":
    main()
