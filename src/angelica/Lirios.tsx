// "Considera los lirios": video ensayo de cumpleaños de Alejandro para Angélica ("mi Lirio"), vertical 1080×1920.
// Planos, textos y subtítulos en guion.json (scripts/angelica/guion.py); sonido en mezcla.wav (scripts/angelica/mezcla.py).
// Estilo del paquete: íntimo y pausado, Ken Burns lento en todo, fundidos cortos, cálido con grano; el mes difícil
// frío y desaturado; desde "¿Y sabes qué hiciste tú?" el color vuelve poco a poco.
import React from "react";
import {
  AbsoluteFill,
  Audio,
  Easing,
  Img,
  interpolate,
  OffthreadVideo,
  Sequence,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { loadFont } from "@remotion/fonts";
import guion from "./guion.json";

const FUENTES = "angelica/paquete/paquete-video-mi-lirio/06_marca/fuentes";
loadFont({ family: "Fraunces", url: staticFile(`${FUENTES}/Fraunces-Italic.ttf`), style: "italic", weight: "400" });
loadFont({ family: "Caveat", url: staticFile(`${FUENTES}/Caveat-SemiBold.ttf`), weight: "600" });
loadFont({ family: "DM Sans", url: staticFile(`${FUENTES}/DMSans-Medium.ttf`), weight: "500" });

const C = {
  vino: "#5E1224",
  vinoClaro: "#7A1B30",
  tinta: "#3A0A15",
  amarillo: "#F4E3A1",
  crema: "#FBF4DF",
  rosa: "#E98CA0",
};
const VI = ["#3A2FA8", "#7B2A9E", "#D02B72", "#FF3C78", "#FF6B35", "#FFA030"];
const W = 1080;
const H = 1920;

type Plano = {
  a: number;
  b: number;
  tipo: "foto" | "stock" | "video" | "negro" | "grafico";
  src?: string;
  w?: number;
  h?: number;
  tarjeta?: boolean;
  color?: "frio" | "giro";
  zoom?: [number, number];
  oscuro?: number;
  fundido?: number;
  anegro?: number;
  texto?: string;
  desde?: number;
  vel?: number;
  vi?: boolean;
  que?: string;
};
const planos = guion.planos as Plano[];
const FPS = guion.fps;

const suave = Easing.bezier(0.45, 0, 0.55, 1);

/** Filtro de color: cálido con un poco de película; frío y desaturado; o el giro (frío → cálido). */
const filtro = (color: Plano["color"], u: number) => {
  const calido = "saturate(1.02) sepia(0.14) contrast(1.04) brightness(1.0)";
  const frio = "saturate(0.35) sepia(0) contrast(1.06) brightness(0.78) hue-rotate(-10deg)";
  if (color === "frio") return frio;
  if (color === "giro") {
    const k = interpolate(u, [0, 0.85], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: suave });
    const s = 0.35 + (1.02 - 0.35) * k;
    const se = 0.14 * k;
    const br = 0.78 + 0.22 * k;
    return `saturate(${s.toFixed(3)}) sepia(${se.toFixed(3)}) contrast(1.05) brightness(${br.toFixed(3)})`;
  }
  return calido;
};

/** Ken Burns: zoom lento (4–8 %) con un paneo suave; dirección alternada según el plano. */
const Foto: React.FC<{ p: Plano; i: number; u: number }> = ({ p, i, u }) => {
  const [z0, z1] = p.zoom ?? (i % 2 === 0 ? [1.0, 1.07] : [1.07, 1.0]);
  const z = z0 + (z1 - z0) * suave(u);
  const ancha = (p.w ?? 1) / (p.h ?? 1) > W / H;
  // las fotos más anchas que 9:16 se recorren con un paneo lento para verlas completas
  const pan = ancha ? interpolate(u, [0, 1], i % 2 === 0 ? [-1, 1] : [1, -1]) : 0;
  const escala = Math.max(W / (p.w ?? W), H / (p.h ?? H));
  const ancho = (p.w ?? W) * escala;
  const sobra = Math.max(0, ancho - W) / 2;
  if (p.tarjeta) {
    const maxW = 900;
    const maxH = 1240;
    const e = Math.min(maxW / (p.w ?? 1), maxH / (p.h ?? 1), 3);
    return (
      <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 45%, ${C.vinoClaro} 0%, ${C.tinta} 70%, #12030a 100%)` }}>
        <AbsoluteFill style={{ filter: "blur(60px) brightness(0.35) saturate(0.8)", transform: "scale(1.3)" }}>
          <Img src={staticFile(p.src!)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
        </AbsoluteFill>
        <AbsoluteFill style={{ justifyContent: "center", alignItems: "center" }}>
          <div
            style={{
              transform: `scale(${z}) translateY(-60px)`,
              borderRadius: 22,
              overflow: "hidden",
              boxShadow: "0 30px 80px rgba(0,0,0,0.55), 0 0 0 1px rgba(251,244,223,0.12)",
              width: (p.w ?? 1) * e,
              height: (p.h ?? 1) * e,
            }}
          >
            <Img src={staticFile(p.src!)} style={{ width: "100%", height: "100%", display: "block" }} />
          </div>
        </AbsoluteFill>
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <Img
        src={staticFile(p.src!)}
        style={{
          position: "absolute",
          width: ancho,
          height: (p.h ?? H) * escala,
          left: (W - ancho) / 2 + pan * sobra * 0.92,
          top: (H - (p.h ?? H) * escala) / 2,
          transform: `scale(${z})`,
          transformOrigin: "50% 45%",
        }}
      />
    </AbsoluteFill>
  );
};

const Video: React.FC<{ p: Plano; u: number }> = ({ p, u }) => {
  const z = 1.0 + 0.05 * suave(u);
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "#000" }}>
      <OffthreadVideo
        src={staticFile(p.src!)}
        startFrom={Math.round((p.desde ?? 0) * FPS)}
        playbackRate={p.vel ?? 1}
        muted
        style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${z})` }}
      />
    </AbsoluteFill>
  );
};

/** Bordes con el degradado del VI (el regalo). */
const BrilloVI: React.FC<{ u: number }> = ({ u }) => {
  const o = interpolate(u, [0, 0.25, 1], [0, 0.85, 0.7]);
  return (
    <AbsoluteFill
      style={{
        opacity: o,
        mixBlendMode: "screen",
        background: `radial-gradient(ellipse at 50% 50%, transparent 52%, ${VI[1]}55 70%, ${VI[3]}aa 86%, ${VI[5]} 100%)`,
      }}
    />
  );
};

/** Lirio del logo (06_marca/lirio.svg), en SVG para escalarlo nítido. */
const Lirio: React.FC<{ size: number; fondo?: boolean; dibujo?: number }> = ({ size, fondo = true, dibujo = 1 }) => {
  const petalo = "M0 6 C 9 -6, 12 -26, 0 -44 C -12 -26, -9 -6, 0 6Z";
  const chico = "M0 6 C 8 -4, 10 -20, 0 -36 C -10 -20, -8 -4, 0 6Z";
  return (
    <svg width={size} height={size} viewBox="-50 -50 100 100">
      {fondo ? <circle r="48" fill={C.vino} /> : null}
      <g fill={C.amarillo} transform="translate(0 10) scale(.8)">
        {[0, 62, -62].map((r, k) => (
          <path key={r} d={petalo} transform={`rotate(${r}) scale(${Math.min(1, Math.max(0, dibujo * 3 - k))})`} />
        ))}
        {[124, -124].map((r, k) => (
          <path key={r} d={chico} opacity={0.75} transform={`rotate(${r}) scale(${Math.min(1, Math.max(0, dibujo * 3 - 3 - k + 2))})`} />
        ))}
      </g>
    </svg>
  );
};

/** Bokeh cálido suave (partículas de luz) para los gráficos. */
const Bokeh: React.FC<{ t: number; color?: string; n?: number }> = ({ t, color = C.amarillo, n = 26 }) => (
  <AbsoluteFill>
    {Array.from({ length: n }).map((_, k) => {
      const x = (Math.sin(k * 12.9898) * 43758.5453) % 1;
      const y = (Math.sin(k * 78.233) * 12345.678) % 1;
      const r = 20 + Math.abs((Math.sin(k * 3.1) * 999) % 1) * 70;
      const px = Math.abs(x) * W + Math.sin(t * 0.3 + k) * 30;
      const py = Math.abs(y) * H - t * (8 + (k % 5) * 3);
      const o = 0.08 + 0.12 * (0.5 + 0.5 * Math.sin(t * 0.8 + k * 1.7));
      return (
        <div
          key={k}
          style={{
            position: "absolute",
            left: px - r,
            top: ((py % H) + H) % H - r,
            width: r * 2,
            height: r * 2,
            borderRadius: "50%",
            background: `radial-gradient(circle, ${color} 0%, transparent 70%)`,
            opacity: o,
            filter: "blur(4px)",
          }}
        />
      );
    })}
  </AbsoluteFill>
);

/** "Me imagino el anillo en tu mano": un anillo de oro que se dibuja con brillo. */
const Anillo: React.FC<{ u: number; t: number }> = ({ u, t }) => {
  const d = interpolate(u, [0, 0.65], [0, 1], { extrapolateRight: "clamp", easing: suave });
  const brillo = interpolate(u, [0.55, 0.8, 1], [0, 1, 0.6], { extrapolateLeft: "clamp" });
  const L = 2 * Math.PI * 190;
  return (
    <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 46%, ${C.vinoClaro} 0%, ${C.tinta} 65%, #0d0206 100%)` }}>
      <Bokeh t={t} />
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center" }}>
        <svg width={700} height={700} viewBox="-350 -350 700 700" style={{ transform: `translateY(-80px) rotate(-18deg) scale(${1 + 0.05 * u})` }}>
          <defs>
            <linearGradient id="oro" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0" stopColor="#FFF1C1" />
              <stop offset="0.35" stopColor="#E7C068" />
              <stop offset="0.7" stopColor="#B8862E" />
              <stop offset="1" stopColor="#F6DA8E" />
            </linearGradient>
            <filter id="glow">
              <feGaussianBlur stdDeviation="10" />
            </filter>
          </defs>
          <ellipse rx="190" ry="78" fill="none" stroke="url(#oro)" strokeWidth="30" strokeDasharray={L} strokeDashoffset={L * (1 - d)} opacity={0.35} filter="url(#glow)" />
          <ellipse rx="190" ry="78" fill="none" stroke="url(#oro)" strokeWidth="26" strokeLinecap="round" strokeDasharray={L} strokeDashoffset={L * (1 - d)} />
          <circle cx={-120} cy={-58} r={10 + 26 * brillo} fill="#FFF8E0" opacity={0.85 * brillo} filter="url(#glow)" />
          <path d="M-120 -100 L-120 -16 M-162 -58 L-78 -58" stroke="#FFF8E0" strokeWidth={4} opacity={brillo} strokeLinecap="round" />
        </svg>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/** "Un cuadro que pintamos juntos… lleno de colores": pinceladas que se pintan sobre un lienzo crema. */
const Pinceladas: React.FC<{ u: number }> = ({ u }) => {
  const trazos = [
    { c: C.vino, y: 520, a: -8, w: 150 },
    { c: C.amarillo, y: 760, a: 6, w: 130 },
    { c: VI[1], y: 980, a: -4, w: 120 },
    { c: VI[3], y: 1180, a: 9, w: 140 },
    { c: VI[5], y: 1390, a: -7, w: 125 },
    { c: C.rosa, y: 860, a: 24, w: 90 },
  ];
  return (
    <AbsoluteFill style={{ background: "#F3EAD3" }}>
      <svg width={W} height={H}>
        <defs>
          <filter id="pincel">
            <feTurbulence type="fractalNoise" baseFrequency="0.035 0.6" numOctaves="3" seed="7" />
            <feDisplacementMap in="SourceGraphic" scale="34" />
          </filter>
        </defs>
        {trazos.map((t, k) => {
          const p = interpolate(u, [k * 0.11, k * 0.11 + 0.32], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: suave });
          return (
            <g key={k} transform={`rotate(${t.a} ${W / 2} ${t.y})`} filter="url(#pincel)">
              <rect x={80} y={t.y - t.w / 2} width={(W - 160) * p} height={t.w} rx={t.w / 2} fill={t.c} opacity={0.92} />
            </g>
          );
        })}
      </svg>
    </AbsoluteFill>
  );
};

/** "Una cuerda de tres hilos no se rompe fácilmente": rosado, amarillo y blanco que se trenzan. */
const Trenza: React.FC<{ t: number; t0: number }> = ({ t, t0 }) => {
  const rel = t - t0;
  const crece = interpolate(rel, [0, 1.6], [0, 1], { extrapolateRight: "clamp", easing: suave });
  const tension = rel > 2.1 && rel < 6.0 ? interpolate(rel, [2.1, 2.6, 5.4, 6.0], [0, 1, 1, 0]) : 0;
  const temblor = tension * 7;
  const dx = Math.sin(rel * 47) * temblor;
  const dy = Math.cos(rel * 39) * temblor * 0.6;
  const hilos = [C.rosa, C.amarillo, "#FFFFFF"];
  const yTop = 440;
  const yBot = 1360;
  const path = (k: number) => {
    let d = "";
    for (let y = yTop; y <= yTop + (yBot - yTop) * crece; y += 6) {
      const fase = (y - yTop) / 95 + rel * 0.9 + (k * 2 * Math.PI) / 3;
      const amp = 64 * (1 - 0.35 * tension);
      const x = W / 2 + Math.sin(fase) * amp;
      d += `${d ? "L" : "M"}${x.toFixed(1)} ${y}`;
    }
    return d;
  };
  const txt = interpolate(rel, [0.4, 1.2], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 45%, ${C.vino} 0%, ${C.tinta} 70%, #0d0206 100%)` }}>
      <Bokeh t={t} n={18} />
      <AbsoluteFill style={{ transform: `translate(${dx}px, ${dy}px)` }}>
        <svg width={W} height={H}>
          {hilos.map((c, k) => (
            <path key={k} d={path(k)} stroke={c} strokeWidth={22} fill="none" strokeLinecap="round" opacity={0.95}
              style={{ filter: `drop-shadow(0 0 10px ${c}66)` }} />
          ))}
        </svg>
      </AbsoluteFill>
      <div style={{ position: "absolute", left: 0, right: 0, top: 250, textAlign: "center", fontFamily: "Fraunces", fontStyle: "italic", fontSize: 100, color: C.amarillo, opacity: txt, letterSpacing: 1 }}>
        Tú · yo · Dios
      </div>
    </AbsoluteFill>
  );
};

/** Pantalla final: el lirio, "Feliz cumpleaños, mi Lirio" y la fecha. */
const Cierre: React.FC<{ rel: number; t: number }> = ({ rel, t }) => {
  const a = (x0: number, x1: number) => interpolate(rel, [x0, x1], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: suave });
  return (
    <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 42%, ${C.vinoClaro} 0%, ${C.vino} 40%, ${C.tinta} 100%)` }}>
      <Bokeh t={t} n={20} />
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", flexDirection: "column", gap: 40 }}>
        <div style={{ opacity: a(0.2, 1.4), transform: `translateY(${(1 - a(0.2, 1.4)) * 30}px)` }}>
          <Lirio size={340} fondo={false} dibujo={a(0.1, 1.8)} />
        </div>
        <div style={{ fontFamily: "Fraunces", fontStyle: "italic", fontSize: 96, color: C.amarillo, textAlign: "center", lineHeight: 1.1, opacity: a(1.2, 2.4), filter: `blur(${(1 - a(1.2, 2.4)) * 8}px)` }}>
          Feliz cumpleaños,
          <br />
          mi Lirio
        </div>
        <div style={{ fontFamily: "DM Sans", fontSize: 40, letterSpacing: 10, color: C.crema, opacity: 0.8 * a(2.4, 3.4) }}>22 · 11 · 2026</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/** Grano de película sutil que cambia en cada cuadro. */
const Grano: React.FC<{ f: number }> = ({ f }) => (
  <AbsoluteFill style={{ opacity: 0.11, mixBlendMode: "overlay", pointerEvents: "none" }}>
    <svg width={W} height={H}>
      <filter id="grano">
        <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={f % 97} stitchTiles="stitch" />
        <feColorMatrix type="saturate" values="0" />
      </filter>
      <rect width={W} height={H} filter="url(#grano)" />
    </svg>
  </AbsoluteFill>
);

const PlanoVista: React.FC<{ p: Plano; i: number }> = ({ p, i }) => {
  const f = useCurrentFrame();
  const t = f / FPS + p.a - (p.fundido ?? FUNDIDO) * (i > 0 ? 1 : 0);
  const dur = p.b - p.a;
  const u = Math.min(1, Math.max(0, (t - p.a) / dur));
  const entra = p.fundido ?? FUNDIDO;
  const opIn = i === 0 ? 1 : interpolate(t, [p.a - entra, p.a], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const aNegro = p.anegro ? interpolate(t, [p.b - p.anegro, p.b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) : 0;
  let contenido: React.ReactNode = null;
  if (p.tipo === "foto" || p.tipo === "stock") contenido = <Foto p={p} i={i} u={u} />;
  else if (p.tipo === "video") contenido = <Video p={p} u={u} />;
  else if (p.tipo === "negro") contenido = <AbsoluteFill style={{ background: "#000" }} />;
  else if (p.que === "anillo") contenido = <Anillo u={u} t={t} />;
  else if (p.que === "pinceladas") contenido = <Pinceladas u={u} />;
  else if (p.que === "trenza") contenido = <Trenza t={t} t0={p.a} />;
  else if (p.que === "cierre") contenido = <Cierre rel={t - p.a} t={t} />;
  return (
    <AbsoluteFill style={{ opacity: opIn }}>
      <AbsoluteFill style={{ filter: p.tipo === "grafico" || p.tipo === "negro" ? undefined : filtro(p.color, u) }}>{contenido}</AbsoluteFill>
      {p.vi ? <BrilloVI u={u} /> : null}
      {p.oscuro ? <AbsoluteFill style={{ background: `rgba(10,3,6,${p.oscuro})` }} /> : null}
      {p.texto ? (
        <AbsoluteFill style={{ justifyContent: "center", alignItems: "center" }}>
          <div style={{ fontFamily: "Caveat", fontSize: 64, color: C.crema, letterSpacing: 2, opacity: interpolate(t - p.a, [0.6, 2.0, dur - 1.6, dur - 0.4], [0, 0.9, 0.9, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) }}>
            {p.texto}
          </div>
        </AbsoluteFill>
      ) : null}
      {aNegro ? <AbsoluteFill style={{ background: "#000", opacity: aNegro }} /> : null}
    </AbsoluteFill>
  );
};
const FUNDIDO = 0.35;

type Texto = { a: number; b: number; t: string; estilo: string };
const TextoGrande: React.FC<{ x: Texto }> = ({ x }) => {
  const f = useCurrentFrame();
  const t = f / FPS + x.a;
  const d = x.b - x.a;
  const fi = Math.min(0.7, d * 0.4);
  const fo = Math.min(0.5, d * 0.3);
  const op = interpolate(t - x.a, [0, fi, d - fo, d], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const blur = interpolate(t - x.a, [0, 0.7], [10, 0], { extrapolateRight: "clamp" });
  const sube = interpolate(t - x.a, [0, 0.9], [24, 0], { extrapolateRight: "clamp", easing: suave });
  const sombra = "0 4px 30px rgba(0,0,0,0.55)";
  const base: React.CSSProperties = { position: "absolute", left: 70, right: 70, textAlign: "center", opacity: op, filter: `blur(${blur}px)`, transform: `translateY(${sube}px)`, textShadow: sombra, whiteSpace: "pre-line" };
  if (x.estilo === "versiculo")
    return <div style={{ ...base, top: 640, fontFamily: "Fraunces", fontStyle: "italic", fontSize: 78, lineHeight: 1.15, color: C.amarillo }}>{x.t}</div>;
  if (x.estilo === "versiculo2")
    return <div style={{ ...base, top: 860, fontFamily: "Fraunces", fontStyle: "italic", fontSize: 58, lineHeight: 1.22, color: C.amarillo }}>{x.t}</div>;
  if (x.estilo === "cita")
    return <div style={{ ...base, top: 1090, fontFamily: "DM Sans", fontSize: 34, letterSpacing: 8, color: C.crema, opacity: op * 0.85 }}>{x.t.toUpperCase()}</div>;
  if (x.estilo === "lirio")
    return (
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", flexDirection: "column", gap: 10, opacity: op, transform: `translateY(${sube - 180}px)` }}>
        <Lirio size={170} fondo={false} dibujo={interpolate(t - x.a, [0, 1.2], [0, 1], { extrapolateRight: "clamp" })} />
        <div style={{ fontFamily: "Fraunces", fontStyle: "italic", fontSize: 150, color: C.amarillo, textShadow: sombra, filter: `blur(${blur}px)` }}>{x.t}</div>
      </AbsoluteFill>
    );
  if (x.estilo === "numero")
    return <div style={{ ...base, top: 520, fontFamily: "Fraunces", fontStyle: "italic", fontSize: 420, lineHeight: 1, color: C.amarillo }}>{x.t}</div>;
  if (x.estilo === "nota")
    return <div style={{ ...base, top: 1180, fontFamily: "Caveat", fontSize: 76, color: C.crema, opacity: op * 0.92 }}>{x.t}</div>;
  return null;
};

type Sub = { a: number; b: number; t: string };
const Subtitulo: React.FC<{ s: Sub }> = ({ s }) => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const d = s.b - s.a;
  const op = interpolate(t, [0, Math.min(0.15, d * 0.3), Math.max(Math.min(0.15, d * 0.3) + 0.01, d - 0.12), d + 0.02], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <div
      style={{
        position: "absolute",
        left: 80,
        right: 80,
        top: 1450,
        textAlign: "center",
        fontFamily: "DM Sans",
        fontWeight: 500,
        fontSize: 50,
        lineHeight: 1.3,
        color: C.crema,
        whiteSpace: "pre-line",
        opacity: op,
        textShadow: "0 2px 6px rgba(0,0,0,0.75), 0 0 26px rgba(0,0,0,0.55)",
      }}
    >
      {s.t}
    </div>
  );
};

export const Lirios: React.FC<{ subtitulos?: boolean }> = ({ subtitulos = true }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const textos = guion.textos as Texto[];
  // sin subtítulos mientras el versículo o "Mi Lirio" están en pantalla (dirían lo mismo dos veces)
  const tapan = textos.filter((x) => ["versiculo", "versiculo2", "lirio"].includes(x.estilo));
  const subs = (guion.subs as Sub[]).filter((s) => !tapan.some((x) => s.a < x.b && s.b > x.a + 0.2));
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {planos.map((p, i) => {
        const entra = i === 0 ? 0 : p.fundido ?? FUNDIDO;
        const desde = Math.max(0, Math.round((p.a - entra) * FPS));
        const hasta = Math.min(durationInFrames, Math.round(p.b * FPS) + 1);
        return (
          <Sequence key={i} from={desde} durationInFrames={Math.max(1, hasta - desde)}>
            <PlanoVista p={p} i={i} />
          </Sequence>
        );
      })}
      {textos.map((x, i) => (
        <Sequence key={`t${i}`} from={Math.round(x.a * FPS)} durationInFrames={Math.round((x.b - x.a) * FPS)}>
          <TextoGrande x={x} />
        </Sequence>
      ))}
      {subtitulos
        ? subs.map((s, i) => (
            <Sequence key={`s${i}`} from={Math.round(s.a * FPS)} durationInFrames={Math.max(1, Math.round((s.b - s.a) * FPS))}>
              <Subtitulo s={s} />
            </Sequence>
          ))
        : null}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, transparent 55%, rgba(0,0,0,0.45) 100%)", pointerEvents: "none" }} />
      <Grano f={f} />
      <Audio src={staticFile("angelica/mezcla.wav")} />
    </AbsoluteFill>
  );
};
