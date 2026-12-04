import { loadFont } from "@remotion/fonts";
import { AbsoluteFill, Audio, Img, OffthreadVideo, staticFile, useCurrentFrame } from "remotion";
import { clamp01, easeInOut, FPS, lerp, POP, prog, sp } from "../comun/animacion";
import guion from "./guion.json";

// Isma rCastro · "El próximo álbum de Bad Bunny es The Rock" (docs/isma.md). Estilo de sus referencias:
// cortes secos entre su cara y el material a pantalla completa, subtítulo de una palabra (Anton) con
// palabras clave en color y título gigante THE ROCK con golpe. Tiempos en guion.json (scripts/isma/guion.py).

loadFont({ family: "Anton", url: staticFile("isma/fuentes/anton.woff2") });

type Escena = {
  tipo: string; ini: number; fin: number; zoom?: number[]; img?: string; ancho?: number; origen?: string;
  the?: number; rock?: number; tarjetas?: [string, number][];
};
const ESCENAS = guion.escenas as Escena[];
export const DUR_THE_ROCK = guion.duracion;
const mat = (f: string) => staticFile(`isma/material/${f}`);
const ROJO = "#FF2E3B";

// golpe de entrada en cada corte: el plano llega un poco más grande y se asienta en 0.2 s
const golpe = (t: number, ini: number) => 1 + 0.07 * (1 - prog(t, ini, ini + 0.22));

const FondoBorroso: React.FC<{ img: string; t: number; ini: number }> = ({ img, t, ini }) => (
  <AbsoluteFill style={{ background: "#000" }}>
    <Img src={mat(img)} style={{ width: "100%", height: "100%", objectFit: "cover", filter: "blur(38px) brightness(0.45) saturate(1.2)", transform: `scale(${1.25 + 0.04 * (t - ini)})` }} />
  </AbsoluteFill>
);

const Tarjeta: React.FC<{ e: Escena; t: number }> = ({ e, t }) => {
  const k = sp(t, e.ini, POP);
  const ancho = e.ancho ?? 960;
  return (
    <AbsoluteFill>
      <FondoBorroso img={e.img!} t={t} ini={e.ini} />
      <div style={{ position: "absolute", left: 540 - ancho / 2, top: 640, width: ancho, transform: `translateY(-50%) scale(${lerp(0.82, 1, k) * (1 + 0.025 * (t - e.ini))})`, opacity: clamp01(k * 3) }}>
        <Img src={mat(e.img!)} style={{ width: "100%", display: "block", borderRadius: 28, border: "6px solid #fff", boxShadow: "0 30px 80px rgba(0,0,0,.65)" }} />
      </div>
    </AbsoluteFill>
  );
};

const Cubrir: React.FC<{ e: Escena; t: number }> = ({ e, t }) => {
  const z = lerp(e.zoom![0], e.zoom![1], prog(t, e.ini, e.fin, easeInOut)) * golpe(t, e.ini);
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <Img src={mat(e.img!)} style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${z})`, transformOrigin: e.origen ?? "50% 50%" }} />
    </AbsoluteFill>
  );
};

const Rock: React.FC<{ e: Escena; t: number }> = ({ e, t }) => {
  const kThe = sp(t, e.the!, POP);
  const kRock = sp(t, e.rock!, { damping: 9, stiffness: 260, mass: 0.6 });
  const temblor = t >= e.rock! ? Math.max(0, 1 - (t - e.rock!) / 0.45) : 0;
  const dx = temblor * 22 * Math.sin(t * 95), dy = temblor * 16 * Math.cos(t * 120);
  const destello = t >= e.rock! ? Math.max(0, 1 - (t - e.rock!) / 0.18) : 0;
  return (
    <AbsoluteFill style={{ background: "#000", transform: `translate(${dx}px, ${dy}px)` }}>
      <Img src={mat(e.img!)} style={{ width: "100%", height: "100%", objectFit: "cover", filter: "grayscale(0.6) brightness(0.5) contrast(1.2)", transform: `scale(${(1.15 + 0.06 * (t - e.ini)) * golpe(t, e.ini)})` }} />
      <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 45%, rgba(255,46,59,${0.15 + 0.35 * kRock}) 0%, rgba(0,0,0,.75) 70%)` }} />
      <div style={{ position: "absolute", top: 560, width: "100%", textAlign: "center", fontFamily: "Anton", color: "#fff", fontSize: 170, letterSpacing: 8, opacity: clamp01(kThe * 3), transform: `scale(${lerp(1.6, 1, kThe)})`, textShadow: "0 10px 30px rgba(0,0,0,.8)" }}>THE</div>
      <div style={{ position: "absolute", top: 740, width: "100%", textAlign: "center", fontFamily: "Anton", color: ROJO, fontSize: 380, lineHeight: 1, opacity: clamp01(kRock * 4), transform: `scale(${lerp(2.4, 1, kRock)})`, textShadow: "0 0 60px rgba(255,46,59,.6), 0 14px 0 #000" }}>ROCK</div>
      <AbsoluteFill style={{ background: "#fff", opacity: destello * 0.6 }} />
    </AbsoluteFill>
  );
};

const Historias: React.FC<{ e: Escena; t: number }> = ({ e, t }) => (
  <AbsoluteFill>
    <FondoBorroso img={e.tarjetas![0][0]} t={t} ini={e.ini} />
    {e.tarjetas!.map(([img, t0], i) => {
      const k = sp(t, t0, POP);
      if (t < t0) return null;
      const lado = 600;
      return (
        <div key={img} style={{ position: "absolute", left: 540 - lado / 2 + (i - 1) * 130, top: 80 + i * 200, width: lado, transform: `scale(${lerp(0.6, 1, k)})`, opacity: clamp01(k * 3) }}>
          <Img src={mat(img)} style={{ width: "100%", display: "block", borderRadius: 26, border: "6px solid #fff", boxShadow: "0 30px 70px rgba(0,0,0,.7)" }} />
        </div>
      );
    })}
  </AbsoluteFill>
);

const Subtitulo: React.FC<{ t: number }> = ({ t }) => {
  const rock = ESCENAS.find((e) => e.tipo === "rock")!;
  if (t >= rock.the! && t < rock.fin) return null;
  const w = guion.palabras.find((p, i) => t >= p.ini && t < (guion.palabras[i + 1]?.ini ?? p.fin + 0.6));
  if (!w || t > w.fin + 0.6) return null;
  const k = sp(t, w.ini, { damping: 12, stiffness: 320, mass: 0.5 });
  return (
    <div style={{ position: "absolute", top: 1180, width: "100%", textAlign: "center", fontFamily: "Anton", fontSize: w.p.length > 9 ? 118 : 138, color: w.color, letterSpacing: 2,
      transform: `translateY(-50%) scale(${lerp(1.25, 1, k)})`, WebkitTextStroke: "10px #000", paintOrder: "stroke fill", textShadow: "0 8px 22px rgba(0,0,0,.7)" }}>
      {w.p}
    </div>
  );
};

export type PropsTheRock = { audio: string | null };

export const TheRock: React.FC<PropsTheRock> = ({ audio }) => {
  const t = useCurrentFrame() / FPS;
  const e = ESCENAS.find((x) => t >= x.ini && t < x.fin) ?? ESCENAS[ESCENAS.length - 1];
  const z = e.tipo === "cara" ? lerp(e.zoom![0], e.zoom![1], prog(t, e.ini, e.fin, easeInOut)) * golpe(t, e.ini) : 1;
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {/* su video siempre debajo (OffthreadVideo cuenta desde el inicio de la composición) */}
      <AbsoluteFill style={{ transform: `scale(${z})`, transformOrigin: "50% 38%" }}>
        <OffthreadVideo src={staticFile("isma/proxy.mp4")} muted style={{ width: "100%", height: "100%" }} />
      </AbsoluteFill>
      {e.tipo === "tarjeta" && <Tarjeta e={e} t={t} />}
      {e.tipo === "cubrir" && <Cubrir e={e} t={t} />}
      {e.tipo === "rock" && <Rock e={e} t={t} />}
      {e.tipo === "historias" && <Historias e={e} t={t} />}
      <Subtitulo t={t} />
      {audio && <Audio src={staticFile(audio)} />}
    </AbsoluteFill>
  );
};
