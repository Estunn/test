#!/usr/bin/env bash
# Inventaire des clips : durée, résolution, HDR, pistes audio, et planche contact.
# Usage : bash inventaire.sh <dossier_clips> <dossier_travail>
set -uo pipefail
C=${1:?dossier des clips}; W=${2:?dossier de travail}
FONT=/usr/share/fonts/opentype/inter/Inter-Bold.otf
mkdir -p "$W/planche"
printf "%-34s %6s  %-10s %-14s %s\n" FICHIER DURÉE TAILLE TRANSFERT AUDIO
for f in "$C"/*.mov "$C"/*.MOV "$C"/*.mp4 "$C"/*.MP4; do
  [ -f "$f" ] || continue
  b=$(basename "$f"); n=${b%.*}
  d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
  v=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,color_transfer -of csv=p=0 "$f")
  a=$(ffprobe -v error -select_streams a -show_entries stream=index,codec_name -of csv=p=0 "$f" | tr '\n' ' ')
  printf "%-34s %6.1f  %-10s %-14s %s\n" "$b" "$d" "$(echo $v | cut -d, -f1,2 | tr , x)" "$(echo $v | cut -d, -f3)" "$a"
  for p in 0.2 0.5 0.8; do
    t=$(awk "BEGIN{printf \"%.2f\", $d*$p}")
    label=$(echo "$n" | sed 's/^[0-9a-f]\{8\}-//')
    ffmpeg -nostdin -v error -y -ss "$t" -i "$f" -frames:v 1 \
      -vf "scale=-2:360,drawtext=fontfile=$FONT:text='$label $t s':x=6:y=6:fontsize=20:fontcolor=white:box=1:boxcolor=black@0.6" \
      "$W/planche/${label}_$p.png"
  done
done
cd "$W/planche" && ffmpeg -nostdin -v error -y -pattern_type glob -i '*.png' -vf "tile=9x8:padding=4" "$W/planche.png" \
  && echo "Planche contact : $W/planche.png"
