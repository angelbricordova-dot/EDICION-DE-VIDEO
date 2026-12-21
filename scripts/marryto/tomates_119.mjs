// Diciembre 119-120 (21-dic): Doc "No pongas la misma imagen, haz una de cero" (el Short trae 9 tomates en 3×3 sobre rosa).
// Imagen nueva en vectores: 4×3 tomates sobre mantel azul claro, dos de ellos con otro tomate escondido detrás
// (como el truco del Short: se ven 12 de golpe, hay 14). Título "Cuántos tomates hay?" (sin número).
//   G=$(npm root -g)/ node scripts/marryto/tomates_119.mjs
import { createRequire } from "module";
import path from "path";
import { fileURLToPath } from "url";
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(process.env.G || "", "playwright"));
const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const salida = process.argv[2] || path.join(RAIZ, "public/marryto/material/orig/dic-119-120-tomates.png");
const W = 1000, H = 780;

// un tomate centrado en (0,0), radio ~100
const tomate = (id) => `
 <g>
  <ellipse cx="4" cy="92" rx="84" ry="14" fill="#0B3550" opacity=".18"/>
  <path d="M0 -78 C40 -86 92 -66 100 -16 C108 40 70 92 0 94 C-70 92 -108 40 -100 -16 C-92 -66 -40 -86 0 -78 Z"
        fill="url(#cuerpo${id})"/>
  <path d="M-22 -74 C-40 -40 -42 30 -20 88" stroke="#A3140B" stroke-width="3" fill="none" opacity=".35"/>
  <path d="M24 -74 C42 -40 44 30 22 88" stroke="#A3140B" stroke-width="3" fill="none" opacity=".35"/>
  <ellipse cx="-46" cy="-30" rx="22" ry="34" transform="rotate(28 -46 -30)" fill="#fff" opacity=".55"/>
  <ellipse cx="-56" cy="-46" rx="7" ry="11" transform="rotate(28 -56 -46)" fill="#fff" opacity=".9"/>
  <g transform="translate(0 -76)">
   <path d="M0 0 C-14 -2 -34 4 -52 -4 C-38 8 -22 12 -8 8 C-20 20 -30 34 -30 44 C-16 30 -6 20 0 12
            C6 20 16 30 30 44 C30 34 20 20 8 8 C22 12 38 8 52 -4 C34 4 14 -2 0 0 Z
            M0 2 C-6 -10 -22 -18 -28 -30 C-10 -24 -4 -14 0 -6 C4 -14 10 -24 28 -30 C22 -18 6 -10 0 2 Z"
         fill="#2F8F2F" stroke="#1B5E20" stroke-width="2.5" stroke-linejoin="round"/>
   <path d="M-3 0 C-4 -16 -2 -30 6 -40" stroke="#2E7D32" stroke-width="9" stroke-linecap="round" fill="none"/>
  </g>
 </g>`;

const grad = (id, c1, c2, c3) => `<radialGradient id="cuerpo${id}" cx="38%" cy="34%" r="72%">
  <stop offset="0" stop-color="${c1}"/><stop offset=".55" stop-color="${c2}"/><stop offset="1" stop-color="${c3}"/></radialGradient>`;

// posiciones 4×3; dos llevan un tomate escondido detrás (un poco desplazado y más oscuro)
const cols = [145, 382, 618, 855], filas = [150, 390, 630];
const escondidos = { "0,2": [-34, -10], "2,1": [30, -14] };
let piezas = "";
filas.forEach((y, f) => cols.forEach((x, c) => {
  const rot = ((c * 7 + f * 11) % 13) - 6;
  const extra = escondidos[`${c},${f}`];
  if (extra) piezas += `<g transform="translate(${x + extra[0]} ${y + extra[1]}) rotate(${rot - 8}) scale(.9)">${tomate("B")}</g>`;
  piezas += `<g transform="translate(${x} ${y}) rotate(${rot}) scale(.9)">${tomate("A")}</g>`;
}));

const html = `<html><body style="margin:0">
<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg">
 <defs>
  ${grad("A", "#FF7A5C", "#E52A17", "#A3140B")}
  ${grad("B", "#F2664A", "#D42213", "#8E1009")}
  <pattern id="mantel" width="60" height="60" patternUnits="userSpaceOnUse">
   <rect width="60" height="60" fill="#E3F2FB"/><rect width="30" height="30" fill="#CFE7F6"/><rect x="30" y="30" width="30" height="30" fill="#CFE7F6"/>
  </pattern>
 </defs>
 <rect width="${W}" height="${H}" fill="url(#mantel)"/>
 ${piezas}
</svg></body></html>`;

const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
await p.setContent(html);
await p.screenshot({ path: salida });
await b.close();
console.log("tomates →", salida);
