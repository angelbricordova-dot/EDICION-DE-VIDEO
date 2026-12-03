// Diciembre 5-6 (3-dic): "que no se corte la imagen". La foto de la libreta (también en el Short) corta "NOTAR"
// abajo y las flechas a la izquierda → se rehace desde cero en HD: hoja cuadriculada, letra a rotulador, todo entero.
//   G=$(npm root -g)/ node scripts/marryto/animales_dic.mjs public/marryto/fuentes/patrick-hand-latin-400-normal.woff2 (Patrick Hand, @fontsource)
import { createRequire } from "module";
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(process.env.G || "", "playwright"));
const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const fuente = "data:font/woff2;base64," + fs.readFileSync(process.argv[2]).toString("base64");
const salida = process.argv[3] || path.join(RAIZ, "public/marryto/material/dic-5-6-hd.png");
const W = 1200, H = 772; // 3-dic: ancha (dos columnas) para que se vea grande sin bajarle tanto
const palabras = ["TRIBUNO", "PRECIO", "RUBOR", "TOGA", "GLORIA", "NEURALGICA", "NOTAR"];
const flecha = `<svg width="46" height="34" viewBox="0 0 46 34"><path d="M3 17 H30" stroke="#4F9A2A" stroke-width="7" stroke-linecap="round"/><path d="M24 5 L42 17 L24 29 Z" fill="#4F9A2A" stroke="#4F9A2A" stroke-width="4" stroke-linejoin="round"/></svg>`;
const html = `<html><head><style>
@font-face{font-family:R;src:url(${fuente})}
*{margin:0;box-sizing:border-box}
body{width:${W}px;height:${H}px;overflow:hidden;font-family:R;color:#24264F;
 background-color:#FBFBF8;
 background-image:linear-gradient(#9AA6C4 1.4px,transparent 1.4px),linear-gradient(90deg,#9AA6C4 1.4px,transparent 1.4px);
 background-size:26px 26px;background-position:-6px -4px;padding:40px 46px}
.t{font-size:92px;line-height:1.22;text-align:center;letter-spacing:5px;text-shadow:0 0 1px #24264F}
.l{display:flex;align-items:center;gap:14px;font-size:94px;line-height:1.12;letter-spacing:7px;text-shadow:0 0 1px #24264F}
.lista{margin-top:40px;margin-left:10px;display:grid;grid-template-columns:500px 1fr;grid-auto-flow:column;grid-template-rows:repeat(4,auto)}
</style></head><body>
<div class="t">EN ESTAS PALABRAS HAY<br>7 ANIMALES ESCONDIDOS.</div>
<div class="lista">${palabras.map((p) => `<div class="l">${flecha}<span>${p}</span></div>`).join("")}</div>
</body></html>`;
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1.5 });
await p.setContent(html);
await p.evaluate(() => document.fonts.ready);
const fin = await p.evaluate(() => document.querySelector(".lista").getBoundingClientRect().bottom);
console.log("lista acaba en", fin, "de", H);
await p.screenshot({ path: salida });
await b.close();
