#!/usr/bin/env python3
"""Monte une pub verticale 9:16 à partir d'images fixes, d'une voix off et de ses
horodatages de mots (export ElevenLabs), comme on le ferait dans CapCut :
zoom lent sur chaque image, fondus, sous-titres mot par mot avec mots-clés en
couleur, écran prix final.

Usage : python3 montage_pub.py config.json
"""
import json, subprocess, sys, pathlib, tempfile

W, H, FPS = 1080, 1920, 30
NIGHT, ORANGE, GREEN, SAND = "0F1B2D", "FF7A1A", "1FA37A", "F6EFE4"


def ass_color(hexrgb, alpha="00"):
    r, g, b = hexrgb[0:2], hexrgb[2:4], hexrgb[4:6]
    return f"&H{alpha}{b}{g}{r}".upper()


def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def build_ass(cfg, path):
    words = [w for w in cfg["words"] if w["text"].strip() not in {"?", ":", "!", ","}]
    keys = {k.lower() for k in cfg.get("keywords", [])}
    end_start = cfg["endcard"]["start"]
    lines = []
    # Groupes de 2 à 3 mots, coupés après une ponctuation forte.
    group = []
    for w in words:
        if w["start"] >= end_start:
            break
        group.append(w)
        t = w["text"]
        if len(group) == 3 or t.endswith((".", "?", "!", ",", "…", ":")):
            lines.append(group); group = []
    if group:
        lines.append(group)
    ev = []
    for g in lines:
        st, en = g[0]["start"], g[-1]["end"] + 0.12
        for i, cur in enumerate(g):
            parts = []
            for j, w in enumerate(g):
                txt = w["text"].upper().rstrip(",.…:")
                clean = w["text"].lower().strip(",.…:?!«» ")
                col = ORANGE if clean in keys else "FFFFFF"
                if j == i:
                    parts.append(r"{\c" + ass_color("FFD23F") + r"\fscx108\fscy108}" + txt + r"{\fscx100\fscy100}")
                else:
                    parts.append(r"{\c" + ass_color(col) + "}" + txt)
            a = cur["start"] if i else st
            b = g[i + 1]["start"] if i + 1 < len(g) else en
            ev.append(f"Dialogue: 0,{ts(a)},{ts(b)},Cap,,0,0,0,,{' '.join(parts)}")
    ec = cfg["endcard"]
    total = cfg["duration"]
    ev.append(f"Dialogue: 1,{ts(end_start)},{ts(total)},Box,,0,0,0,,{{\\p1}}m 0 0 l {W} 0 l {W} 760 l 0 760{{\\p0}}")
    ev.append(f"Dialogue: 2,{ts(end_start)},{ts(total)},Title,,0,0,0,,{ec['title']}")
    ev.append(f"Dialogue: 2,{ts(end_start + 0.3)},{ts(total)},Price,,0,0,0,,{ec['price']}")
    ev.append(f"Dialogue: 2,{ts(end_start + 0.3)},{ts(total)},Old,,0,0,0,,{ec['old']}")
    ev.append(f"Dialogue: 2,{ts(end_start + 0.6)},{ts(total)},Cta,,0,0,0,,{ec['cta']}")
    if ec.get("badge"):
        ev.append(f"Dialogue: 2,{ts(end_start)},{ts(total)},Badge,,0,0,0,,{ec['badge']}")
    if ec.get("note"):
        ev.append(f"Dialogue: 2,{ts(end_start + 0.9)},{ts(total)},Note,,0,0,0,,{ec['note']}")
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Montserrat,96,&H00FFFFFF,&H00FFFFFF,{ass_color('000000')},&H64000000,-1,0,0,0,100,100,0,0,1,7,3,2,80,80,560,1
Style: Box,Montserrat,10,{ass_color(NIGHT, '18')},&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,1160,1
Style: Title,Montserrat,64,{ass_color(SAND)},&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,8,60,60,1265,1
Style: Price,Montserrat,120,{ass_color(ORANGE)},&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,8,60,60,1425,1
Style: Old,Montserrat,52,{ass_color(SAND, '40')},&H00FFFFFF,&H00000000,&H00000000,0,0,0,1,100,100,0,0,1,0,0,8,60,60,1560,1
Style: Badge,Montserrat,44,&H00FFFFFF,&H00FFFFFF,{ass_color(ORANGE)},&H00000000,-1,0,0,0,100,100,0,0,3,14,0,8,60,60,1185,1
Style: Note,Montserrat,32,{ass_color(SAND, '30')},&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,8,90,90,1775,1
Style: Cta,Montserrat,58,&H00FFFFFF,&H00FFFFFF,{ass_color(GREEN)},&H00000000,-1,0,0,0,100,100,0,0,3,18,0,8,60,60,1650,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    pathlib.Path(path).write_text(head + "\n".join(ev) + "\n")


def main(cfg_path):
    cfg = json.loads(pathlib.Path(cfg_path).read_text())
    base = pathlib.Path(cfg_path).parent
    tmp = pathlib.Path(tempfile.mkdtemp())
    shots = cfg["shots"]
    xf = 0.35
    clips = []
    for i, s in enumerate(shots):
        d = s["end"] - s["start"] + (xf if i < len(shots) - 1 else 0)
        n = int(round(d * FPS))
        z = "min(1+0.10*on/%d,1.10)" % n if s.get("zoom", "in") == "in" else "max(1.10-0.10*on/%d,1.0)" % n
        out = tmp / f"c{i}.mp4"
        vf = (f"scale={W*2}:{H*2}:flags=lanczos,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':"
              f"y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS},format=yuv420p")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(base / s["img"]),
                        "-vf", vf, "-frames:v", str(n), "-c:v", "libx264", "-preset", "veryfast",
                        "-crf", "18", str(out)], check=True)
        clips.append((out, d))
    # Enchaîne avec des fondus courts.
    inputs, filt, prev, off = [], [], "0:v", 0.0
    for i, (c, d) in enumerate(clips):
        inputs += ["-i", str(c)]
    for i in range(1, len(clips)):
        off += clips[i - 1][1] - xf
        lab = f"v{i}"
        filt.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={xf}:offset={off:.3f}[{lab}]")
        prev = lab
    ass = tmp / "subs.ass"
    build_ass(cfg, ass)
    filt.append(f"[{prev}]ass={ass}:fontsdir={cfg.get('fontsdir', '')}[vout]")
    voice_idx = len(clips)
    inputs += ["-i", str(base / cfg["voice"])]
    afilt = f"[{voice_idx}:a]loudnorm=I=-14:TP=-1.5:LRA=11,apad[aout]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs,
                    "-filter_complex", ";".join(filt) + ";" + afilt,
                    "-map", "[vout]", "-map", "[aout]", "-t", str(cfg["duration"]),
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-r", str(FPS),
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
                    str(base / cfg["output"])], check=True)
    print("OK", base / cfg["output"])


if __name__ == "__main__":
    main(sys.argv[1])
