"""Monte la vidéo complète : habillage, segments, musique composée, mixage, contrôle.

Usage : python3 monter.py <projet.json> <plan.txt> <dossier_travail>

plan.txt : une ligne par plan  « fichier  début  durée  son  légende »
  son     : coupe | voix | ambiance
  légende : - ou une clé de « legendes » dans projet.json
"""
import json, os, subprocess, sys

ICI = os.path.dirname(os.path.abspath(__file__))
cfg_path, plan_path, W = sys.argv[1], sys.argv[2], os.path.abspath(sys.argv[3])
cfg = json.load(open(cfg_path))
base = os.path.dirname(os.path.abspath(cfg_path))
clips = os.path.join(base, cfg["dossier_clips"])
sortie = os.path.join(W, cfg.get("sortie", "montage.mp4"))
mus = {"niveau": 0.5, "sous_voix": 0.08, "ambiance": 0.25, "graine": 7, **cfg.get("musique", {})}
os.makedirs(os.path.join(W, "seg"), exist_ok=True)
HAB = os.path.join(W, "habillage")
PHOTOS = (".jpg", ".jpeg", ".png", ".webp", ".heic")

ENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
       "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
TONEMAP = ("zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,"
           "zscale=t=bt709:m=bt709:r=tv,format=yuv420p")


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit("Échec : " + " ".join(cmd[:6]) + "…\n" + r.stderr[-1500:])
    return r.stdout


def probe(f, *args):
    return run(["ffprobe", "-v", "error", *args, "-of", "csv=p=0", f]).strip()


def piste_audio(f):
    for line in probe(f, "-select_streams", "a", "-show_entries", "stream=index,codec_name").split():
        i, c = line.split(",")[:2]
        if c != "unknown":          # ignore la piste spatiale Apple « apac »
            return i
    return None


# 1. Habillage
run(["node", os.path.join(ICI, "habillage.js"), cfg_path, HAB])

# 2. Segments
plan = []
for line in open(plan_path):
    line = line.split("#")[0].strip()
    if line:
        f, debut, duree, son, leg = (line.split() + ["-"])[:5]
        plan.append((f, float(debut), float(duree), son, leg))

liste, t, niveaux = [], 0.0, []
for n, (f, debut, duree, son, leg) in enumerate(plan, 1):
    src = os.path.join(clips, f)
    hdr = probe(src, "-select_streams", "v:0", "-show_entries", "stream=color_transfer") in ("arib-std-b67", "smpte2084")
    if f.lower().endswith(PHOTOS):
        # Photo : lent zoom (avant sur les plans impairs, arrière sur les pairs), 4 % sur la durée
        nb = int(duree * 30)
        z = f"1+0.04*on/{nb}" if n % 2 else f"1.04-0.04*on/{nb}"
        v = ("[0:v]scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,setsar=1,"
             f"zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30,format=yuv420p[v];")
        inputs = ["-loop", "1", "-framerate", "30", "-t", str(duree), "-i", src]
    else:
        v = "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1," + (TONEMAP + "," if hdr else "") + "fps=30,format=yuv420p[v];"
        inputs = ["-ss", str(debut), "-t", str(duree), "-i", src]
    v += "[v][1:v]overlay=0:0:format=auto"
    inputs += ["-i", os.path.join(HAB, "habillage.png")]
    if leg != "-":
        inputs += ["-i", os.path.join(HAB, f"legende_{leg}.png")]
        v += "[c];[c][2:v]overlay=0:0:enable='gte(t,1.0)':format=auto"
    v += ",format=yuv420p" + (",fade=t=in:d=0.4" if n == 1 else "") + "[vo]"
    inputs += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
    silence = len([x for x in inputs if x == "-i"]) - 1
    a_idx = piste_audio(src)
    if son in ("voix", "ambiance") and a_idx:
        a = (f"[0:{a_idx}]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.25,"
             f"afade=t=out:st={max(0, duree - 0.3):.2f}:d=0.3[ao]")
    else:
        a = f"[{silence}:a]atrim=0:{duree}[ao]"
    out = os.path.join(W, "seg", f"{n:02d}.mp4")
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", *inputs, "-filter_complex", v + ";" + a,
         "-map", "[vo]", "-map", "[ao]", "-t", str(duree), *ENC, out])
    liste.append(out)
    niveaux.append((t, t + duree, {"voix": mus["sous_voix"], "ambiance": mus["ambiance"]}.get(son, mus["niveau"])))
    print(f"  plan {n:2d}  {t:6.2f}–{t + duree:6.2f} s  {son:8s} {f}")
    t += duree

# Écran de fin
duree_fin = float(cfg.get("fin", {}).get("duree", 3.5))
out = os.path.join(W, "seg", "99_fin.mp4")
run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-t", str(duree_fin), "-framerate", "30",
     "-i", os.path.join(HAB, "fin.png"), "-f", "lavfi", "-t", str(duree_fin), "-i", "anullsrc=r=48000:cl=stereo",
     "-vf", f"scale=1080:1920,setsar=1,format=yuv420p,fade=t=in:d=0.6,fade=t=out:st={duree_fin - 0.6}:d=0.6",
     *ENC, out])
liste.append(out)
niveaux.append((t, t + duree_fin, mus["niveau"]))
total = t + duree_fin

with open(os.path.join(W, "liste.txt"), "w") as fh:
    fh.writelines(f"file '{p}'\n" for p in liste)
joint = os.path.join(W, "joint.mp4")
run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(W, "liste.txt"), "-c", "copy", joint])

# 3. Musique et automation du volume (transitions de 0,8 s entre niveaux)
musique = os.path.join(W, "musique.wav")
run(["python3", os.path.join(ICI, "musique.py"), musique, f"{total:.2f}", str(mus["graine"])])
pts = [(0.0, niveaux[0][2])]
for (a0, a1, la), (b0, b1, lb) in zip(niveaux, niveaux[1:]):
    if la != lb:
        pts += [(a1 - 0.4, la), (a1 + 0.4, lb)]
pts.append((total + 1, niveaux[-1][2]))
expr = f"{pts[-1][1]}"
for (t0, v0), (t1, v1) in reversed(list(zip(pts, pts[1:]))):
    expr = f"if(lt(t,{t1:.2f}),{v0}+({v1}-{v0})*(t-{t0:.2f})/{max(t1 - t0, 0.01):.2f},{expr})"

run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", joint, "-i", musique, "-filter_complex",
     f"[0:a]volume=1.5,highpass=f=90[v];[1:a]volume='{expr}':eval=frame[m];"
     "[v][m]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-15:TP=-1.5:LRA=11[a]",
     "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
     "-movflags", "+faststart", sortie])

# 4. Contrôle : 6 images réparties sur la durée
imgs = []
for k in range(6):
    p = os.path.join(W, f"controle_{k}.png")
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{total * (k + 0.5) / 6:.2f}", "-i", sortie,
         "-frames:v", "1", "-vf", "scale=-2:700", p])
    imgs += ["-i", p]
run(["ffmpeg", "-nostdin", "-v", "error", "-y", *imgs, "-filter_complex", "hstack=6", os.path.join(W, "controle.png")])
print(f"\nVidéo : {sortie}  ({total:.1f} s)\nContrôle : {os.path.join(W, 'controle.png')}")
