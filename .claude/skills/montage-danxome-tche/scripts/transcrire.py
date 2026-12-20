"""Transcription locale en français (Whisper small via sherpa-onnx), sans envoyer l'audio à l'extérieur.

Usage : <venv>/bin/python -I transcrire.py <dossier_modele> <clip1> [clip2 ...]
Affiche le texte entier puis le texte par tranches de 3 s (avec 0,5 s de recouvrement).
"""
import subprocess, sys
import numpy as np
import sherpa_onnx

M = sys.argv[1]
rec = sherpa_onnx.OfflineRecognizer.from_whisper(
    encoder=M + "/small-encoder.int8.onnx", decoder=M + "/small-decoder.int8.onnx",
    tokens=M + "/small-tokens.txt", language="fr", task="transcribe", num_threads=4)


def piste_aac(f):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
                          "stream=index,codec_name", "-of", "csv=p=0", f], capture_output=True, text=True).stdout
    for line in out.split():
        i, c = line.split(",")[:2]
        if c in ("aac", "mp3", "opus", "pcm_s16le"):
            return i
    return out.split(",")[0] if out else "a:0"


def charger(f):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:" + piste_aac(f),
                          "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def texte(x):
    s = rec.create_stream(); s.accept_waveform(16000, x); rec.decode_stream(s)
    return s.result.text.strip()


for f in sys.argv[2:]:
    x = charger(f)
    print(f"== {f.split('/')[-1]}  ({len(x) / 16000:.1f} s)")
    print("   ENTIER :", texte(x[:16000 * 29]))
    for t in np.arange(0, len(x) / 16000, 3.0):
        c = x[int(t * 16000):int((t + 3.5) * 16000)]
        if len(c) > 8000:
            print(f"   [{t:5.1f}–{t + 3.5:5.1f}] {texte(c)}")
