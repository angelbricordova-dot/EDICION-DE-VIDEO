"""Angélica · "Considera los lirios" (video de cumpleaños de Alejandro para su novia, 1-dic).

Lee el paquete (public/angelica/paquete/paquete-video-mi-lirio: voz, subtítulos, fotos, clips, música) y escribe
src/angelica/guion.json con los planos del guion visual (02_guion-visual.md) en segundos del video final
(apertura de 13 s con el primer audio de ella + la voz). Remotion lee ese JSON; la mezcla (mezcla.py) también.

    python3 scripts/angelica/guion.py
"""
import json
import re
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parents[2]
PQ = "angelica/paquete/paquete-video-mi-lirio"
P = RAIZ / "public" / PQ
AP = 13.0  # apertura: el primer audio de ella sobre negro antes de que entre la voz
FIN_VOZ = 252.24

# (segundo en la voz, tipo, origen, opciones) — cada plano dura hasta el siguiente
# tipos: foto | stock | video | negro | grafico ; color: calido (por defecto) | frio | giro (frío → cálido)
F = "04_fotos/"
PLANOS = [
    (-13.0, "negro", None, {"texto": "16 · 10 · 2025"}),
    (0.0, "stock", "stock/lirios.jpg", {"oscuro": 0.45, "zoom": (1.0, 1.1)}),
    (16.0, "stock", "stock/billetes.jpg", {"color": "frio"}),
    (19.2, "stock", "stock/lluvia.jpg", {"color": "frio"}),
    (22.5, "foto", F + "C_el-mes-dificil/01_el-calle-con-lluvia.jpg", {"color": "frio"}),
    (27.7, "foto", F + "B_ella/01_ella-sonriendo-primer-plano.jpg", {}),
    (32.36, "foto", F + "B_ella/02_ella-jugo-amarillo-ropa-vinotinto.jpg", {}),
    (36.92, "foto", F + "B_ella/03_ella-sueter-vinotinto.jpg", {}),
    (37.7, "foto", F + "B_ella/05_ella-cabello-suelto.jpg", {}),
    (38.5, "video", "05_videos/cumpleanos-velas-1.mp4", {"desde": 0.0}),
    (41.0, "video", "05_videos/cumpleanos-velas-2.mp4", {"desde": 0.6}),
    (42.66, "foto", F + "B_ella/09_ella-de-nina-vestido-de-flores.jpg", {"zoom": (1.0, 1.12)}),
    (44.5, "foto", F + "B_ella/07_ella-mirando-camara.jpg", {"fundido": 0.9}),
    (47.02, "foto", F + "G_nosotros-felices/01_nosotros-rojo-sonriendo.jpg", {}),
    (51.12, "foto", F + "A_apertura-flores/02_nosotros-con-ramo.jpg", {}),
    (54.5, "foto", F + "G_nosotros-felices/14_primera-cita-tdk.jpg", {}),
    (57.0, "foto", F + "G_nosotros-felices/04_14-febrero-1.jpg", {"anegro": 1.0}),
    (62.3, "negro", None, {}),
    (64.46, "foto", F + "C_el-mes-dificil/01_el-calle-con-lluvia.jpg", {"color": "frio", "zoom": (1.0, 1.1)}),
    (70.5, "stock", "stock/lluvia.jpg", {"color": "frio"}),
    (73.38, "stock", "stock/libreta.jpg", {"color": "frio"}),
    (77.5, "foto", F + "C_el-mes-dificil/03_el-frente-al-espejo.jpg", {"color": "frio"}),
    (82.38, "foto", F + "C_el-mes-dificil/02_el-en-la-barberia.jpg", {"color": "frio", "zoom": (1.0, 1.04)}),
    (91.0, "foto", F + "C_el-mes-dificil/05_el-en-clase-2.jpg", {"color": "frio", "zoom": (1.0, 1.04)}),
    (99.94, "foto", F + "B_ella/05_ella-cabello-suelto.jpg", {"color": "giro"}),
    (103.7, "foto", F + "B_ella/04_ella-con-audifonos.jpg", {}),
    (104.7, "foto", F + "D_ella-se-quedo-chats-y-llamadas/08_chat-ganas-de-verte.jpg", {"tarjeta": True}),
    (105.7, "foto", F + "D_ella-se-quedo-chats-y-llamadas/03_llamada-10-horas.jpg", {"tarjeta": True}),
    (106.68, "foto", F + "D_ella-se-quedo-chats-y-llamadas/01_chat-me-regana-por-gastar.jpg", {"tarjeta": True}),
    (109.44, "foto", F + "B_ella/06_ella-cara-graciosa.jpg", {}),
    (114.08, "foto", F + "D_ella-se-quedo-chats-y-llamadas/02_chat-cuando-dios-quiera.jpg", {"tarjeta": True, "zoom": (1.0, 1.25)}),
    (117.54, "foto", F + "G_nosotros-felices/18_nosotros-bonitos.jpg", {}),
    (120.56, "foto", F + "E_dios-y-la-iglesia/01_iglesia.jpg", {}),
    (122.5, "foto", F + "E_dios-y-la-iglesia/06_bautizo-1.jpg", {}),
    (123.8, "foto", F + "E_dios-y-la-iglesia/03_dia-que-me-regalo-la-biblia.jpg", {}),
    (126.0, "stock", "stock/lirios.jpg", {"zoom": (1.08, 1.0), "fundido": 0.8}),
    (130.48, "foto", F + "F_espectador-y-el-VI/01_el-de-nino.jpg", {}),
    (133.38, "video", "05_videos/entrando-al-ciber.mp4", {"desde": 0.5}),
    (134.5, "foto", F + "F_espectador-y-el-VI/02_dibujo-VI-que-ella-pinto.jpg", {"vi": True, "tarjeta": True}),
    (138.5, "video", "05_videos/jugando-pool.mp4", {"desde": 4.0}),
    (140.8, "video", "05_videos/piscina.mp4", {"desde": 3.0}),
    (142.6, "foto", F + "G_nosotros-felices/13_gimnasio-espejo.jpg", {}),
    (144.6, "foto", F + "G_nosotros-felices/08_paseo-gorros-1.jpg", {}),
    (147.18, "foto", F + "G_nosotros-felices/10_abrazados-mesa.jpg", {}),
    (150.24, "foto", F + "G_nosotros-felices/02_nosotros-rojo-2.jpg", {}),
    (154.5, "foto", F + "G_nosotros-felices/11_abrazados-mesa-2.jpg", {}),
    (158.58, "foto", F + "G_nosotros-felices/03_nosotros-rojo-lengua.jpg", {}),
    (160.9, "foto", F + "G_nosotros-felices/06_14-febrero-lengua.jpg", {}),
    (163.0, "foto", F + "G_nosotros-felices/15_primera-salida-con-mickey.jpg", {}),
    (165.1, "foto", F + "G_nosotros-felices/12_selfie-juntos.jpg", {}),
    (168.38, "foto", F + "A_apertura-flores/01_ella-oliendo-flores.jpg", {}),
    (172.88, "foto", F + "B_ella/05_ella-cabello-suelto.jpg", {"oscuro": 0.3}),
    (174.92, "foto", F + "B_ella/03_ella-sueter-vinotinto.jpg", {"oscuro": 0.3}),
    (177.2, "foto", F + "B_ella/08_ella-con-carnet.jpg", {}),
    (180.1, "foto", F + "A_apertura-flores/03_plaza-la-soledad-con-flores.jpg", {}),
    (186.86, "foto", F + "B_ella/01_ella-sonriendo-primer-plano.jpg", {}),
    (189.4, "grafico", "anillo", {}),
    (191.22, "grafico", "pinceladas", {}),
    (194.0, "foto", F + "F_espectador-y-el-VI/02_dibujo-VI-que-ella-pinto.jpg", {"vi": True, "tarjeta": True}),
    (199.34, "foto", F + "C_el-mes-dificil/03_el-frente-al-espejo.jpg", {}),
    (207.7, "foto", F + "E_dios-y-la-iglesia/02_nosotros-en-la-iglesia.jpg", {}),
    (210.98, "grafico", "trenza", {}),
    (219.42, "foto", F + "B_ella/01_ella-sonriendo-primer-plano.jpg", {"fundido": 0.8}),
    (221.2, "foto", F + "B_ella/04_ella-con-audifonos.jpg", {}),
    (224.38, "foto", F + "I_su-familia/01_ella-y-su-hermana.jpg", {}),
    (225.8, "foto", F + "I_su-familia/02_ella-y-su-hermana-2.jpg", {}),
    (227.32, "foto", F + "H_lo-mas-intimo/01_nuestros-ojitos.jpg", {}),
    (229.56, "foto", F + "G_nosotros-felices/24_esperando-taxi.jpg", {}),
    (232.0, "foto", F + "H_lo-mas-intimo/02_besito-en-el-cachete.jpg", {}),
    (236.14, "foto", F + "G_nosotros-felices/16_los-dos-1.jpg", {}),
    (238.9, "foto", F + "G_nosotros-felices/17_los-dos-2.jpg", {}),
    (240.86, "foto", F + "H_lo-mas-intimo/04_besito.jpg", {}),
    (245.08, "video", "05_videos/besito.mp4", {"desde": 1.0, "vel": 0.5}),
    (246.78, "foto", F + "A_apertura-flores/01_ella-oliendo-flores.jpg", {"zoom": (1.0, 1.06), "anegro": 1.2}),
    (251.3, "negro", None, {}),
    (252.3, "grafico", "cierre", {}),
]
FIN = 259.3  # pantalla final con la cola de la canción

# textos grandes (segundo en la voz, hasta, texto, estilo)
TEXTOS = [
    (7.5, 15.9, "Considerad los lirios del campo…", "versiculo"),
    (12.0, 15.9, "…ni aun Salomón con toda su gloria\nse vistió así como uno de ellos.", "versiculo2"),
    (12.6, 15.9, "Mateo 6:28-29", "cita"),
    (30.5, 32.3, "Mi Lirio", "lirio"),
    (32.6, 36.8, "19", "numero"),
    (85.7, 89.4, "miedo de no ser suficiente", "nota"),
    (172.95, 174.9, "20", "numero"),
    (174.92, 176.0, "25", "numero"),
    (176.0, 177.15, "30", "numero"),
]


def srt():
    txt = (P / "01_voz/subtitulos.srt").read_text(encoding="utf-8")
    out = []
    for bloque in re.split(r"\n\s*\n", txt.strip()):
        lin = bloque.strip().splitlines()
        if len(lin) < 3:
            continue
        def s(x):
            h, m, r = x.split(":")
            sec, ms = r.split(",")
            return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000
        a, b = [s(x.strip()) for x in lin[1].split("-->")]
        out.append({"a": round(a + AP, 3), "b": round(b + AP, 3), "t": "\n".join(lin[2:])})
    return out


def main():
    planos = []
    for i, (t, tipo, src, op) in enumerate(PLANOS):
        fin = PLANOS[i + 1][0] if i + 1 < len(PLANOS) else FIN
        p = {"a": round(t + AP, 3), "b": round(fin + AP, 3), "tipo": tipo, **op}
        if tipo in ("foto", "stock"):
            ruta = P / src if tipo == "foto" else RAIZ / "public/angelica" / src
            w, h = Image.open(ruta).size
            p["src"] = f"{PQ}/{src}" if tipo == "foto" else f"angelica/{src}"
            p["w"], p["h"] = w, h
            # a pantalla completa si la foto aguanta el recorte vertical sin pixelarse; si no, tarjeta
            esc = max(1080 / w, 1920 / h)
            if esc > 2.4:
                p["tarjeta"] = True
        elif tipo == "video":
            p["src"] = f"{PQ}/{src}"
        elif tipo == "grafico":
            p["que"] = src
        planos.append(p)
    textos = [{"a": round(a + AP, 3), "b": round(b + AP, 3), "t": t, "estilo": e} for a, b, t, e in TEXTOS]
    datos = {"fps": 30, "duracion": round(FIN + AP, 3), "apertura": AP, "planos": planos, "textos": textos, "subs": srt()}
    (RAIZ / "src/angelica").mkdir(exist_ok=True)
    (RAIZ / "src/angelica/guion.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1))
    n_t = sum(1 for p in planos if p.get("tarjeta"))
    print(len(planos), "planos ·", n_t, "en tarjeta ·", len(datos["subs"]), "subtítulos ·", datos["duracion"], "s")


if __name__ == "__main__":
    main()
