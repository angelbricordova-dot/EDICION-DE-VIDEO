// Diciembre 119-120 (22-dic): Alejandro pidió fresas en vez de tomates → "Cuántas fresas hay?".
// Misma idea que tomates_119.mjs: 4×3 fresas sobre mantel azul claro, dos con otra fresa escondida detrás
// (se ven 12 de golpe, hay 14).
//   G=$(npm root -g)/ node scripts/marryto/fresas_119.mjs
import { createRequire } from "module";
import path from "path";
import { fileURLToPath } from "url";
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(process.env.G || "", "playwright"));
const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const salida = process.argv[2] || path.join(RAIZ, "public/marryto/material/orig/dic-119-120-fresas.png");
const W = 1000, H = 780;

// pepitas repartidas por el cuerpo (en filas, dentro de la silueta)
const pepitas = (() => {
  let s = "";
  for (let y = -40; y <= 70; y += 20) {
    const ancho = y < 0 ? 72 : 72 - (y * y) / 90; // la fresa se estrecha hacia la punta
    const paso = 26, off = ((y / 20) % 2) * 13;
    for (let x = -ancho + 10 + off; x <= ancho - 10; x += paso)
      s += `<ellipse cx="${x.toFixed(1)}" cy="${y}" rx="3.2" ry="5" fill="#FFE07A" stroke="#C9A227" stroke-width=".8"
               transform="rotate(${(x / 6).toFixed(1)} ${x.toFixed(1)} ${y})"/>`;
  }
  return s;
})();

// una fresa centrada en (0,0), ~200 px de alto
const fresa = (id) => `
 <g>
  <ellipse cx="4" cy="100" rx="58" ry="12" fill="#0B3550" opacity=".18"/>
  <path d="M0 -62 C46 -70 92 -52 94 -8 C96 36 50 84 6 104 C2 106 -2 106 -6 104 C-50 84 -96 36 -94 -8
           C-92 -52 -46 -70 0 -62 Z" fill="url(#cuerpo${id})"/>
  ${pepitas}
  <ellipse cx="-44" cy="-22" rx="16" ry="30" transform="rotate(25 -44 -22)" fill="#fff" opacity=".45"/>
  <ellipse cx="-52" cy="-36" rx="5" ry="9" transform="rotate(25 -52 -36)" fill="#fff" opacity=".9"/>
  <g transform="translate(0 -62)">
   <path d="M0 4 C-18 -4 -40 2 -62 -6 C-50 10 -30 18 -14 14 C-28 22 -40 34 -44 46 C-24 38 -10 26 0 14
            C10 26 24 38 44 46 C40 34 28 22 14 14 C30 18 50 10 62 -6 C40 2 18 -4 0 4 Z"
         fill="#3FA34D" stroke="#1B5E20" stroke-width="2.5" stroke-linejoin="round"/>
   <path d="M0 6 C-8 -6 -24 -14 -34 -22 C-14 -20 -6 -10 0 -2 C6 -10 14 -20 34 -22 C24 -14 8 -6 0 6 Z"
         fill="#4CB75A" stroke="#1B5E20" stroke-width="2" stroke-linejoin="round"/>
   <path d="M-2 0 C-3 -14 0 -26 8 -36" stroke="#2E7D32" stroke-width="8" stroke-linecap="round" fill="none"/>
  </g>
 </g>`;

const grad = (id, c1, c2, c3) => `<radialGradient id="cuerpo${id}" cx="38%" cy="30%" r="78%">
  <stop offset="0" stop-color="${c1}"/><stop offset=".55" stop-color="${c2}"/><stop offset="1" stop-color="${c3}"/></radialGradient>`;

const cols = [145, 382, 618, 855], filas = [150, 390, 630];
const escondidos = { "0,2": [-34, -10], "2,1": [30, -14] };
let piezas = "";
filas.forEach((y, f) => cols.forEach((x, c) => {
  const rot = ((c * 7 + f * 11) % 13) - 6;
  const extra = escondidos[`${c},${f}`];
  if (extra) piezas += `<g transform="translate(${x + extra[0]} ${y + extra[1]}) rotate(${rot - 10}) scale(.9)">${fresa("B")}</g>`;
  piezas += `<g transform="translate(${x} ${y}) rotate(${rot}) scale(.9)">${fresa("A")}</g>`;
}));

const html = `<html><body style="margin:0">
<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg">
 <defs>
  ${grad("A", "#FF6B7A", "#E8213A", "#A10F24")}
  ${grad("B", "#F05A6A", "#D01A31", "#8A0C1E")}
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
console.log("fresas →", salida);
