#!/bin/bash
# mixer.sh <video.mp4> <voix> <musique.wav> <sortie.mp4>  : voix devant, musique baissée sous la voix (ducking)
set -e
ffmpeg -v error -y -i "$1" -i "$2" -i "$3" -filter_complex \
"[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.0,asplit=2[v][sc];\
[2:a]aresample=48000,volume=0.30[m];\
[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=350[md];\
[v][md]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5,aresample=48000[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -t $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1") -movflags +faststart "$4"
