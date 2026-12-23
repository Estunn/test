#!/usr/bin/env bash
# Planche de contrôle : 6 images réparties sur la vidéo, en grille 3x2 avec l'horodatage.
# Usage : planche.sh video.mp4 planche.png
set -euo pipefail
v="$1"; out="$2"
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$v")
tmp=$(mktemp -d)
i=0
for frac in 0.12 0.30 0.45 0.62 0.80 0.93; do
  t=$(python3 -c "print(round($d*$frac,2))")
  ffmpeg -loglevel error -y -ss "$t" -i "$v" -frames:v 1 \
    -vf "scale=960:540,drawtext=fontfile=/root/.fonts/Montserrat.ttf:text='t=${t}s':x=12:y=12:fontsize=26:fontcolor=yellow:box=1:boxcolor=black@0.6" \
    "$tmp/p$i.png"
  i=$((i+1))
done
ffmpeg -loglevel error -y -i "$tmp/p0.png" -i "$tmp/p1.png" -i "$tmp/p2.png" -i "$tmp/p3.png" -i "$tmp/p4.png" -i "$tmp/p5.png" \
  -filter_complex "xstack=inputs=6:layout=0_0|w0_0|w0+w1_0|0_h0|w0_h0|w0+w1_h0" "$out"
rm -rf "$tmp"
echo "$out"
