#!/bin/bash
# Marryto enero: renderiza Marrytoe<N> a 1080×1920 60 fps y lo deja como out/marryto/enviar/enero/<N>-enero.mp4
#   bash scripts/marryto/render_ene.sh 1 2 3
cd "$(dirname "$0")/../.."
B=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell
D=out/marryto/enviar/enero
mkdir -p $D
for n in "$@"; do
  t0=$(date +%s)
  npx remotion render src/marryto/entrada.tsx Marrytoe$n out/marryto/me_$n.mp4 --scale=1 --crf=14 --concurrency=2 --browser-executable=$B >/dev/null 2>out/marryto/erre$n.txt || { echo "FALLO $n"; continue; }
  ffmpeg -nostdin -v error -y -i out/marryto/me_$n.mp4 -c:v libx264 -profile:v high -preset slow -crf 18 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -r 60 -c:a aac -b:a 192k -movflags +faststart $D/$n-enero.mp4 && rm -f out/marryto/me_$n.mp4 out/marryto/erre$n.txt
  echo "listo $n $(( $(date +%s)-t0 ))s $(du -h $D/$n-enero.mp4 | cut -f1)"
done
