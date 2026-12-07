#!/bin/bash
# Marryto diciembre: renderiza Marrytod<N> a 1080×1920 60 fps (H.264 High CRF 18, AAC 192 kb/s) y lo deja como
# out/marryto/enviar/diciembre/<N>-diciembre.mp4 (nombre pedido por Fernando).   bash scripts/marryto/render_dic.sh 19 20 21
cd "$(dirname "$0")/../.."
B=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell
D=out/marryto/enviar/diciembre
mkdir -p $D
for n in "$@"; do
  t0=$(date +%s)
  npx remotion render src/marryto/entrada.tsx Marrytod$n out/marryto/md$n.mp4 --scale=1 --crf=14 --concurrency=2 --browser-executable=$B >/dev/null 2>out/marryto/errd$n.txt || { echo "FALLO $n"; continue; }
  ffmpeg -nostdin -v error -y -i out/marryto/md$n.mp4 -c:v libx264 -profile:v high -preset slow -crf 18 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -r 60 -c:a aac -b:a 192k -movflags +faststart $D/$n-diciembre.mp4 && rm -f out/marryto/md$n.mp4 out/marryto/errd$n.txt
  echo "listo $n $(( $(date +%s)-t0 ))s $(du -h $D/$n-diciembre.mp4 | cut -f1)"
done
