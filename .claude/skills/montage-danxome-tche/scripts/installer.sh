#!/usr/bin/env bash
# Prépare les outils du skill dans <dossier_travail> : environnement Python + modèle de transcription.
# Usage : bash installer.sh <dossier_travail>
set -euo pipefail
W=${1:?dossier de travail}
mkdir -p "$W"
if [ ! -x "$W/venv/bin/python" ]; then
  python3 -m venv "$W/venv"
  "$W/venv/bin/pip" install -q pillow scipy numpy sherpa-onnx
fi
M="$W/modeles/sherpa-onnx-whisper-small"
if [ ! -f "$M/small-encoder.int8.onnx" ]; then
  mkdir -p "$W/modeles"
  # HuggingFace est bloqué par le réseau des sessions cloud ; les versions GitHub de sherpa-onnx passent.
  curl -sL --max-time 600 -o "$W/modeles/w.tar.bz2" \
    https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2
  tar xjf "$W/modeles/w.tar.bz2" -C "$W/modeles" && rm "$W/modeles/w.tar.bz2"
fi
echo "Python : $W/venv/bin/python"
echo "Modèle : $M"
