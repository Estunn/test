#!/usr/bin/env python3
"""
« Buée » — clip stylisé de 30 s (9:16, 1080x1920, 24 i/s, sans son).
Rendu procédural image par image (numpy + PIL), encodage ffmpeg.

Usage :
  python3 render.py                 -> rend buee_30s_1080x1920.mp4
  python3 render.py --stills 1,8,15 -> enregistre des images de contrôle (PNG)
"""
import sys, os, math, subprocess
import numpy as np
from PIL import Image

W, H = 1080, 1920          # sortie
w2, h2 = 540, 960          # résolution de travail (composition)
FPS, DUR = 24, 30.0
NFR = int(FPS * DUR)       # 720 images exactement
F32 = np.float32

# ----------------------------------------------------------------------------- utils
def sstep(a, b, x):
    t = min(max((x - a) / (b - a), 0.0), 1.0)
    return t * t * (3 - 2 * t)

def ease(t):
    t = min(max(t, 0.0), 1.0)
    return 0.5 - 0.5 * math.cos(math.pi * t)

def _box(a, r, axis):
    n = a.shape[axis]
    pad = [(0, 0)] * a.ndim
    pad[axis] = (r + 1, r)
    p = np.pad(a, pad, mode="edge")
    c = np.cumsum(p, axis=axis, dtype=F32)
    sl_hi = [slice(None)] * a.ndim
    sl_lo = [slice(None)] * a.ndim
    sl_hi[axis] = slice(2 * r + 1, 2 * r + 1 + n)
    sl_lo[axis] = slice(0, n)
    return (c[tuple(sl_hi)] - c[tuple(sl_lo)]) / F32(2 * r + 1)

def resize(a, w, h):
    if a.ndim == 2:
        return np.asarray(Image.fromarray(a.astype(F32), "F").resize((w, h), Image.BILINEAR), dtype=F32)
    return np.stack([resize(a[..., k], w, h) for k in range(a.shape[2])], axis=-1)

def blur(a, sigma):
    """Flou ~gaussien (3 passes de boîte). Gros rayons : via sous-échantillonnage."""
    if sigma < 0.6:
        return a
    if sigma > 10:
        f = 4
        hh, ww = a.shape[0], a.shape[1]
        small = resize(a, max(2, ww // f), max(2, hh // f))
        small = blur(small, sigma / f)
        return resize(small, ww, hh)
    r = max(1, int(round(sigma)))
    out = a
    for _ in range(3):
        out = _box(out, r, 0)
        out = _box(out, r, 1)
    return out

def gauss(X, Y, cx, cy, s):
    return np.exp(-((X - cx) ** 2 + (Y - cy) ** 2) / (2 * s * s)).astype(F32)

rng = np.random.default_rng(1704)

# grilles demi-résolution
YY, XX = np.mgrid[0:h2, 0:w2].astype(F32)

# ----------------------------------------------------------------------------- précalculs
# bruit de buée (multi-octaves)
def make_noise(seed, octaves=(6, 18, 48)):
    g = np.random.default_rng(seed)
    acc = np.zeros((h2, w2), F32)
    amp, tot = 1.0, 0.0
    for o in octaves:
        n = g.random((max(2, h2 // o), max(2, w2 // o))).astype(F32)
        acc += amp * resize(n, w2, h2)
        tot += amp
        amp *= 0.55
    acc /= tot
    acc = (acc - acc.min()) / (acc.max() - acc.min())
    return acc

FOGN = make_noise(11)
FOGN2 = make_noise(23, (4, 10, 30))

# lumières de la ville (bokeh)
PAL = np.array([
    [1.00, 0.62, 0.28],   # ambre
    [1.00, 0.78, 0.50],   # blanc chaud
    [0.30, 0.72, 0.85],   # sarcelle
    [0.55, 0.80, 1.00],   # bleu froid
    [1.00, 0.32, 0.25],   # rouge (feux)
], F32)
NL = 85
L_x = rng.uniform(-0.3, 1.3, NL).astype(F32) * w2
L_y = np.clip(rng.normal(0.5, 0.17, NL), 0.12, 0.92).astype(F32) * h2
L_r = rng.uniform(9, 42, NL).astype(F32)
L_c = PAL[rng.choice(len(PAL), NL, p=[0.34, 0.22, 0.2, 0.14, 0.10])]
L_i = rng.uniform(0.10, 0.42, NL).astype(F32)
L_ph = rng.uniform(0, 6.28, NL).astype(F32)
L_par = rng.uniform(0.35, 1.0, NL).astype(F32)   # parallaxe

def add_disc(img, x, y, r, col, inten, stretch=0.0, sharp=1.4):
    rx = r * (1 + stretch)
    x0, x1 = int(max(0, x - rx - 3)), int(min(w2, x + rx + 3))
    y0, y1 = int(max(0, y - r - 3)), int(min(h2, y + r + 3))
    if x1 <= x0 or y1 <= y0:
        return
    xs = (np.arange(x0, x1, dtype=F32)[None, :] - x) / (1 + stretch)
    ys = np.arange(y0, y1, dtype=F32)[:, None] - y
    d = np.sqrt(xs * xs + ys * ys)
    a = np.clip((r - d) / sharp + 0.5, 0, 1)
    ring = 0.78 + 0.4 * np.clip((d / r - 0.72) / 0.28, 0, 1)
    img[y0:y1, x0:x1] += (a * ring * (inten / (1 + 0.6 * stretch)))[..., None] * col

# poussière dorée (souvenirs)
ND = 160
D_x = rng.uniform(0, w2, ND).astype(F32)
D_y = rng.uniform(0, h2, ND).astype(F32)
D_r = rng.uniform(0.8, 2.6, ND).astype(F32)
D_ph = rng.uniform(0, 6.28, ND).astype(F32)
D_sp = rng.uniform(0.3, 1.2, ND).astype(F32)

# toits de Paris (silhouette lointaine)
SKY_W = w2 + 400
def make_skyline_wide():
    m = np.zeros((h2, SKY_W), F32)
    g = np.random.default_rng(5)
    x = 0
    while x < SKY_W:
        bw = int(g.integers(40, 110)); top = int(g.integers(705, 790))
        m[top:, x:min(SKY_W, x + bw)] = 1
        for _ in range(int(g.integers(0, 3))):
            cx = x + int(g.integers(5, max(6, bw - 12))); ch = int(g.integers(18, 42))
            m[top - ch:top, cx:min(SKY_W, cx + 9)] = 1
        for k in range(16):
            m[top - k, min(SKY_W, x + k):min(SKY_W, x + bw - k)] = 1
        x += bw
    return blur(m, 1.3)
SKYLINE = make_skyline_wide()

# vignettage + grain (pleine résolution)
YF, XF = np.mgrid[0:H, 0:W].astype(F32)
_r = np.sqrt(((XF - W / 2) / (W * 0.62)) ** 2 + ((YF - H / 2) / (H * 0.6)) ** 2)
VIGN = np.clip(1.0 - 0.55 * _r ** 2.2, 0.25, 1.0).astype(F32)[..., None]
del _r

# gouttes de pluie (couche fixe, pleine résolution)
def make_drops():
    g = np.random.default_rng(77)
    hi = np.zeros((H, W), F32)    # reflets
    sh = np.zeros((H, W), F32)    # ombre/réfraction
    n = 2600
    xs = g.uniform(0, W, n); ys = g.uniform(0, H, n)
    rs = np.clip(g.lognormal(1.05, 0.5, n), 1.2, 11)
    for x, y, r in zip(xs, ys, rs):
        x0, x1 = int(max(0, x - r - 2)), int(min(W, x + r + 2))
        y0, y1 = int(max(0, y - r * 1.1 - 2)), int(min(H, y + r * 1.1 + 2))
        if x1 <= x0 or y1 <= y0:
            continue
        px = np.arange(x0, x1, dtype=F32)[None, :] - x
        py = np.arange(y0, y1, dtype=F32)[:, None] - y
        d = np.sqrt(px * px + (py / 1.1) ** 2)
        disc = np.clip(r - d + 0.5, 0, 1)
        sh[y0:y1, x0:x1] = np.maximum(sh[y0:y1, x0:x1], disc)
        # reflet haut-gauche + croissant lumineux bas
        dh = np.sqrt((px + 0.35 * r) ** 2 + (py + 0.4 * r) ** 2)
        spec = np.clip(0.3 * r - dh + 0.6, 0, 1)
        cres = disc * np.clip((py / r) * 1.4 - 0.2, 0, 1) * np.clip((d / r) * 1.6 - 0.5, 0, 1)
        hi[y0:y1, x0:x1] = np.maximum(hi[y0:y1, x0:x1], np.maximum(spec, cres * 0.8))
    return hi, sh
DROP_HI, DROP_SH = make_drops()

# gouttes qui glissent
NS = 14
S_x = rng.uniform(60, W - 60, NS).astype(F32)
S_t0 = rng.uniform(-6, 28, NS).astype(F32)
S_v = rng.uniform(90, 260, NS).astype(F32)
S_r = rng.uniform(4, 8, NS).astype(F32)

# ----------------------------------------------------------------------------- main (SDF)
def _cap(px, py, ax, ay, bx, by, r):
    pax, pay = px - ax, py - ay
    bax, bay = bx - ax, by - ay
    h = np.clip((pax * bax + pay * bay) / (bax * bax + bay * bay), 0, 1)
    return np.sqrt((pax - bax * h) ** 2 + (pay - bay * h) ** 2) - r

FINGERS = [  # (base, bout, rayon) en unités de main
    ((-0.33, -0.15), (-0.43, -1.12), 0.112),
    ((-0.10, -0.20), (-0.12, -1.27), 0.118),
    ((0.13, -0.18), (0.18, -1.17), 0.112),
    ((0.34, -0.08), (0.49, -0.86), 0.096),
    ((-0.38, 0.38), (-0.92, -0.12), 0.135),
]

def hand_sdf(cx, cy, scale, angle=0.0, mirror=False, wrist=True):
    c, s = math.cos(angle), math.sin(angle)
    dx, dy = (XX - cx) / scale, (YY - cy) / scale
    px = c * dx + s * dy
    py = -s * dx + c * dy
    if mirror:
        px = -px
    # paume : ellipse
    rx, ry = 0.5, 0.56
    d = (np.sqrt((px / rx) ** 2 + ((py - 0.28) / ry) ** 2) - 1) * min(rx, ry)
    for (b, t, r) in FINGERS:
        d = np.minimum(d, _cap(px, py, b[0], b[1], t[0], t[1], r))
    if wrist:
        d = np.minimum(d, _cap(px, py, 0.02, 0.75, 0.10, 1.9, 0.36))
    return d * scale  # en pixels

def sdf_mask(d, edge=1.2):
    return np.clip(0.5 - d / edge, 0, 1).astype(F32)

HAND_C = (272.0, 590.0)
HAND_S = 128.0
HAND_A = -0.06
# empreintes (préparées)
HER_PRINT = blur(sdf_mask(hand_sdf(*HAND_C, HAND_S, HAND_A, wrist=False) + 4, 2.0), 2.0)
HIS_C = (HAND_C[0] + 6, HAND_C[1] - 26)
HIS_S, HIS_A = HAND_S * 1.17, 0.04
HIS_PRINT = blur(sdf_mask(hand_sdf(*HIS_C, HIS_S, HIS_A, mirror=True, wrist=False) + 3, 2.0), 2.0)
HIS_PRINT_FULL = resize(HIS_PRINT, W, H)
MEM_PRINT = blur(sdf_mask(hand_sdf(300, 560, 118, 0.1, mirror=True, wrist=False) + 3, 2.0), 3.0)

# silhouette sur le quai
def figure_mask(fx, sc):
    d = np.sqrt((XX - fx) ** 2 + (YY - (330 - (1 - sc) * 60)) ** 2) - 44 * sc
    sh = (np.sqrt(((XX - fx) / (130 * sc)) ** 2 + ((YY - (505 - (1 - sc) * 40)) / (85 * sc)) ** 2) - 1) * 80 * sc
    d = np.minimum(d, sh)
    d = np.minimum(d, _cap(XX, YY, fx, 360, fx, 470, 26 * sc))
    body = np.maximum(np.abs(XX - fx) - 122 * sc, (505 - (1 - sc) * 40) - YY)
    d = np.minimum(d, body)
    return sdf_mask(d, 2.0)

# couple en ombre derrière un drap
def _ell(cx, cy, rx, ry, ang=0.0):
    c, sn = math.cos(ang), math.sin(ang)
    px, py = (XX - cx) * c + (YY - cy) * sn, -(XX - cx) * sn + (YY - cy) * c
    return (np.sqrt((px / rx) ** 2 + (py / ry) ** 2) - 1) * min(rx, ry)

def couple_mask(cx, hy):
    # elle (gauche, cheveux longs) et lui (droite), front contre front, enlacés
    d = _ell(cx - 30, hy + 4, 25, 31, -0.35)                     # tête d'elle
    d = np.minimum(d, _ell(cx - 50, hy + 40, 22, 52, 0.15))       # cheveux tombant dans le dos
    d = np.minimum(d, _ell(cx + 31, hy - 2, 27, 34, 0.30))        # tête de lui
    d = np.minimum(d, _ell(cx - 9, hy + 17, 9, 6, 0.0))           # nez / visages proches
    d = np.minimum(d, _ell(cx + 10, hy + 13, 9, 6, 0.0))
    d = np.minimum(d, _cap(XX, YY, cx - 28, hy + 30, cx - 34, hy + 70, 15))   # cous
    d = np.minimum(d, _cap(XX, YY, cx + 32, hy + 28, cx + 38, hy + 66, 17))
    d = np.minimum(d, _ell(cx - 40, hy + 150, 52, 95, 0.08))      # buste d'elle
    d = np.minimum(d, _ell(cx + 46, hy + 140, 64, 100, -0.06))    # buste de lui
    d = np.minimum(d, _ell(cx - 42, hy + 330, 62, 140, 0.0))      # robe
    d = np.minimum(d, _cap(XX, YY, cx + 40, hy + 230, cx + 46, hy + 470, 44))  # jambes de lui
    d = np.minimum(d, _cap(XX, YY, cx - 70, hy + 110, cx + 70, hy + 120, 10))  # bras enlacés
    return sdf_mask(d, 2.0)

# ----------------------------------------------------------------------------- scènes
NIGHT_TOP = np.array([0.015, 0.03, 0.055], F32)
NIGHT_BOT = np.array([0.03, 0.055, 0.075], F32)
NIGHT_GRAD = (NIGHT_TOP + (NIGHT_BOT - NIGHT_TOP) * (YY / h2)[..., None]).astype(F32)

def tram_offset(t):
    """déplacement horizontal (px demi-rés) et vitesse du tram"""
    if t < 23:
        return -5.0 * t, 5.0
    if t < 27:
        # ralentit et s'arrête
        u = (t - 23) / 4
        return -5.0 * 23 - 5.0 * 4 * (u - u * u / 2), 5.0 * (1 - u)
    a = 260.0
    dt = t - 27
    return -5.0 * 23 - 10.0 - 0.5 * a * dt * dt, a * dt

def present_bg(t, lamp=0.0, fig=0.0, fig_sc=1.0):
    img = NIGHT_GRAD.copy()
    off, vel = tram_offset(t)
    stretch = min(vel / 160.0, 3.0) if t > 27 else 0.0
    for k in range(NL):
        x = (L_x[k] + off * L_par[k]) % (w2 * 1.6) - w2 * 0.3
        fl = 0.85 + 0.15 * math.sin(t * 1.7 + L_ph[k])
        add_disc(img, x, L_y[k], L_r[k], L_c[k], L_i[k] * fl, stretch * L_par[k])
    if lamp > 0:
        lx = 395 + (off - tram_offset(23)[0]) * 1.4 if t > 23 else 395
        img += (np.array([1.0, 0.66, 0.32], F32) * (0.55 * lamp) * gauss(XX, YY, lx, 215, 120)[..., None])
        add_disc(img, lx, 215, 62, np.array([1.0, 0.75, 0.42], F32), 0.9 * lamp, min(stretch, 1.5))
        if fig > 0:
            fx = 300 + (off - tram_offset(23)[0]) * 1.4 if t > 23 else 300
            m = blur(figure_mask(fx, fig_sc), 9)
            img *= (1 - 0.92 * fig * m)[..., None]
    return img

FOG_TINT = np.array([0.05, 0.075, 0.095], F32)

def apply_fog(bg, density, clear):
    bgb = blur(bg, 9)
    bgv = blur(bg, 38)
    fogged = bgb * 0.45 + bgv * 1.25 + FOG_TINT
    a = (density * (0.72 + 0.28 * FOGN) * (1 - clear))[..., None]
    return bg * (1 - a) + fogged * a

# --- souvenir A : cuisine à l'aube
def memory_kitchen(t):
    sx = 6 * math.sin(t * 1.3) + 3 * math.sin(t * 2.9)
    sy = 5 * math.sin(t * 1.7 + 1)
    X, Y = XX + sx, YY + sy
    top = np.array([1.0, 0.86, 0.68], F32); bot = np.array([0.62, 0.38, 0.22], F32)
    img = (top + (bot - top) * np.clip(Y / h2, 0, 1)[..., None]) * 0.78
    sunx, suny = 405, 250
    img += np.array([1.0, 0.82, 0.55], F32) * (0.75 * gauss(X, Y, sunx, suny, 190) + 0.9 * gauss(X, Y, sunx, suny, 38))[..., None]
    th = np.arctan2(Y - suny, X - sunx)
    dist = np.sqrt((X - sunx) ** 2 + (Y - suny) ** 2)
    rays = (0.5 + 0.5 * np.sin(th * 13 + 0.4 * np.sin(th * 5 + t * 0.3))) ** 4 * np.exp(-dist / 520)
    img += np.array([1.0, 0.8, 0.5], F32) * (0.22 * rays)[..., None]
    # meneaux de fenêtre (flous)
    frame = np.clip(1 - np.abs(X - 258) / 9, 0, 1) + np.clip(1 - np.abs(Y - 470) / 9, 0, 1)
    frame = blur(np.clip(frame, 0, 1).astype(F32), 6)
    img *= (1 - 0.55 * frame)[..., None]
    # buée chaude + empreinte de sa main à lui
    press = sstep(10.9, 11.7, t)
    fogA = 0.42 * (0.6 + 0.4 * FOGN2) * (1 - press * MEM_PRINT * 0.95)
    warm_fog = blur(img, 22) * 0.75 + np.array([0.10, 0.07, 0.05], F32)
    img = img * (1 - fogA[..., None]) + warm_fog * fogA[..., None]
    # sa main (floue, chaude) se pose puis se retire
    hv = sstep(10.6, 11.2, t) * (1 - sstep(12.0, 12.6, t))
    if hv > 0:
        sc = 118 * (1.1 - 0.1 * sstep(10.6, 11.2, t) + 0.12 * sstep(12.0, 12.6, t))
        hm = blur(sdf_mask(hand_sdf(300, 560, sc, 0.1, mirror=True)), 2.0 + 10 * (1 - hv))
        skin = np.array([0.95, 0.66, 0.46], F32)
        img = img * (1 - 0.85 * hv * hm[..., None]) + (skin * 0.9) * (0.85 * hv * hm[..., None])
    return img

def dust(img, t, strength, warm=True):
    col = np.array([1.0, 0.88, 0.62], F32) if warm else np.array([0.9, 0.9, 1.0], F32)
    for k in range(ND):
        x = (D_x[k] + 9 * math.sin(t * 0.4 * D_sp[k] + D_ph[k]) + 6 * t * D_sp[k]) % w2
        y = (D_y[k] - 7 * t * D_sp[k] + 8 * math.cos(t * 0.3 + D_ph[k])) % h2
        tw = 0.5 + 0.5 * math.sin(t * 2.2 * D_sp[k] + D_ph[k])
        add_disc(img, x, y, D_r[k], col, strength * (0.15 + 0.5 * tw), 0.0, 0.9)

# --- souvenir B : toit, draps, heure dorée
SHEETS = [  # x0, x1, longueur, amplitude, phase, profondeur(parallaxe), luminosité
    (-60, 150, 520, 60, 0.0, 0.8, 0.92),
    (180, 400, 600, 75, 1.3, 1.0, 1.0),
    (430, 640, 500, 55, 2.4, 0.9, 0.9),
]
LINE_Y = 150

def memory_roof(t):
    tau = t - 12.6
    orbit = -22 * tau
    top = np.array([0.42, 0.42, 0.62], F32)
    mid = np.array([1.0, 0.56, 0.38], F32)
    low = np.array([1.0, 0.80, 0.55], F32)
    u = np.clip(YY / 760.0, 0, 1)[..., None]
    img = np.where(u < 0.6, top + (mid - top) * (u / 0.6), mid + (low - mid) * ((u - 0.6) / 0.4)).astype(F32)
    sunx, suny = 290 + orbit * 0.25, 640
    img += np.array([1.0, 0.82, 0.55], F32) * (0.9 * gauss(XX, YY, sunx, suny, 160) + 1.0 * gauss(XX, YY, sunx, suny, 34))[..., None]
    # toits
    off = int((200 - orbit * 0.4)) % 400
    sk = SKYLINE[:, off:off + w2]
    roof_col = np.array([0.22, 0.12, 0.15], F32) + np.array([0.25, 0.12, 0.05], F32) * gauss(XX, YY, sunx, 700, 140)[..., None]
    img = img * (1 - sk[..., None]) + roof_col * sk[..., None]
    # corde à linge
    ly = LINE_Y + 0.00012 * (XX - w2 / 2) ** 2
    line = np.clip(1.6 - np.abs(YY - ly), 0, 1)
    img *= (1 - 0.8 * line)[..., None]
    # draps
    for k, (x0, x1, L, A, ph, dep, br) in enumerate(SHEETS):
        sh = orbit * dep
        rel = np.clip((YY[:, 0] - LINE_Y) / L, 0, 1.3)
        wind = math.sin(tau * 1.25 + ph) * 0.7 + 0.3 * math.sin(tau * 2.7 + ph * 2)
        dx = (A * rel ** 1.5 * wind + 14 * rel * np.sin(YY[:, 0] * 0.012 + tau * 2.1 + ph))[:, None]
        left = x0 + sh + dx
        right = x1 + sh + dx * 1.15 + 18 * rel[:, None] * math.sin(tau * 1.9 + ph)
        bottom = LINE_Y + L + 18 * np.sin(XX * 0.028 + tau * 2.2 + ph) + 10 * math.sin(tau * 1.1)
        mk = (np.clip(XX - left + 0.5, 0, 1) * np.clip(right - XX + 0.5, 0, 1)
              * np.clip(YY - LINE_Y + 0.5, 0, 1) * np.clip(bottom - YY + 0.5, 0, 1))
        mk = blur(mk.astype(F32), 1.0)
        folds = 0.80 + 0.2 * np.sin((XX - left) * 0.05 + 1.6 * tau + YY * 0.005 + ph)
        col = np.array([1.0, 0.92, 0.82], F32) * (br * folds)[..., None]
        col += np.array([1.0, 0.75, 0.45], F32) * (0.8 * gauss(XX, YY, sunx, suny, 220))[..., None]
        if k == 1:
            cx = 300 + sh + 10 * math.sin(tau * 0.9) + float(dx[480, 0]) * 0.8
            cm = blur(couple_mask(cx, 360 + 3 * math.sin(tau * 0.9 + 1)), 5.0)
            vis = sstep(13.2, 14.4, t)
            col = col * (1 - 0.72 * vis * cm[..., None]) + np.array([0.42, 0.2, 0.17], F32) * (0.72 * vis * cm[..., None])
        a = (0.86 * mk)[..., None]
        img = img * (1 - a) + col * a
    return img

def lift_warm(img, amount):
    return img * (1 - amount) + (img * np.array([1.06, 0.97, 0.82], F32) + np.array([0.03, 0.015, 0.0], F32)) * amount

# ----------------------------------------------------------------------------- image
def render_frame(i):
    t = i / FPS
    rng_f = np.random.default_rng(1000 + i)

    # --- présent (0–10.3 s et 18.3–30 s)
    need_present = t < 10.4 or t > 18.2
    circle_c = (270.0, 455.0)
    R0 = 98.0
    dC = np.sqrt((XX - circle_c[0]) ** 2 + (YY - circle_c[1]) ** 2)
    mem_w = None
    frame = None

    if need_present:
        lamp = sstep(22.8, 24.4, t)
        fig = sstep(23.2, 25.0, t)
        fig_sc = 0.62 + 0.38 * ease((t - 23.2) / 2.2)
        bg = present_bg(t, lamp, fig, fig_sc)

        # masque « nettoyé » (cercle + empreintes)
        clear = np.zeros((h2, w2), F32)
        if 6.4 < t < 10.5:
            p = ease((t - 6.5) / 1.45)
            ang = np.mod(np.arctan2(XX - circle_c[0], -(YY - circle_c[1])), 2 * np.pi)
            ring = np.clip(12 - np.abs(dC - R0), 0, 1) * (ang <= p * 2 * np.pi + 0.02)
            fill = sstep(7.9, 8.9, t)
            Rc = R0 + 1400 * ease((t - 9.0) / 1.3)
            disc = np.clip(Rc + 2 - dC, 0, 1) * (0.25 + 0.75 * FOGN2) * 1.4
            clear = np.clip(np.maximum(ring, np.clip(disc, 0, 1) * fill), 0, 1).astype(F32)
            clear = blur(clear, 1.5)
        if 18.2 < t < 23:
            # le cercle se recouvre de buée
            disc = np.clip(R0 + 2 - dC, 0, 1)
            k = 1 - (t - 18.6) / 2.4 + (FOGN2 - 0.5) * 0.9
            clear = np.maximum(clear, blur(disc * np.clip(k, 0, 1), 2.0).astype(F32))
        if t > 21.0:
            clear = np.maximum(clear, HER_PRINT * sstep(21.0, 21.7, t) * 0.95)
        if t > 25.4:
            clear = np.maximum(clear, HIS_PRINT * sstep(25.4, 26.3, t) * 0.55)

        dens = 0.18 + 0.72 * sstep(0.2, 4.5, t)
        if t > 18:
            dens = 0.9
        frame = apply_fog(bg, dens, clear)
        edge = np.clip(clear - blur(clear, 4), 0, 1) * dens
        frame += np.array([0.5, 0.55, 0.6], F32) * (0.35 * edge)[..., None]

        # doigt flou qui trace le cercle
        if 6.2 < t < 9.4:
            p = ease((t - 6.5) / 1.45)
            a = p * 2 * math.pi
            hx = circle_c[0] + R0 * math.sin(a)
            hy = circle_c[1] - R0 * math.cos(a)
            vis = sstep(6.2, 6.6, t) * (1 - sstep(8.4, 9.2, t))
            if t > 8.0:
                hx, hy = hx + (t - 8.0) * 120, hy + (t - 8.0) * 260
            fd = np.minimum(_cap(XX, YY, hx, hy + 10, hx + 150, hy + 330, 27),
                            (np.sqrt(((XX - hx - 230) / 170) ** 2 + ((YY - hy - 560) / 260) ** 2) - 1) * 170)
            fm = blur(sdf_mask(fd, 2.0), 6)
            frame = frame * (1 - 0.93 * vis * fm[..., None]) + np.array([0.06, 0.045, 0.04], F32) * (0.93 * vis * fm[..., None])
            frame += np.array([1.0, 0.8, 0.55], F32) * (0.25 * vis * gauss(XX, YY, hx, hy, 10))[..., None]

        # main d'elle (silhouette, de dos, contre-jour)
        her_v = sstep(20.0, 21.0, t) * (1 - sstep(27.3, 28.3, t))
        if her_v > 0:
            app = sstep(20.0, 21.0, t)
            lift = sstep(27.3, 28.3, t)
            sc = HAND_S * (1.18 - 0.18 * app + 0.25 * lift)
            hb = 2.5 + 14 * (1 - app) + 3.5 * sstep(24.8, 26.0, t) * (1 - lift) + 14 * lift
            hd = hand_sdf(HAND_C[0], HAND_C[1] + 40 * lift, sc, HAND_A)
            hm = blur(sdf_mask(hd), hb)

            # sa main à lui, de l'autre côté de la vitre
            his_v = sstep(24.6, 25.8, t) * (1 - sstep(26.8, 27.6, t))
            if his_v > 0:
                hb2 = 5 + 18 * (1 - sstep(24.8, 26.0, t))
                m2 = blur(sdf_mask(hand_sdf(*HIS_C, HIS_S, HIS_A, mirror=True)), hb2)
                lit = 0.55 + 0.45 * np.clip(1 - (YY - 250) / 700, 0, 1)
                skin = np.array([0.95, 0.60, 0.40], F32) * (0.55 * lit)[..., None]
                av = (0.8 * his_v * m2)[..., None]
                frame = frame * (1 - av) + skin * av

            rim = np.clip(hm - blur(hm, 5), 0, 1) * 2.2
            dark = np.array([0.012, 0.016, 0.024], F32)
            av = (0.96 * her_v * hm)[..., None]
            frame = frame * (1 - av) + dark * av
            frame += np.array([1.0, 0.72, 0.45], F32) * (0.35 * her_v * (0.3 + 0.7 * lamp) * rim)[..., None]

        # teinte nuit
        frame = frame * np.array([0.92, 1.0, 1.08], F32)

    # --- souvenirs (8 – 18.3 s)
    if 7.4 < t < 18.3:
        if t < 12.6:
            mem = memory_kitchen(t)
        elif t > 13.4:
            mem = memory_roof(t)
        else:
            u = ease((t - 12.6) / 0.8)
            mem = memory_kitchen(t) * (1 - u) + memory_roof(t) * u
            mem += np.array([1.0, 0.85, 0.6], F32) * (0.35 * math.sin(math.pi * u))
        dust(mem, t, 0.55 if t < 12.6 else 0.4)
        mem = lift_warm(mem, 1.0)
        # passage dans le cercle
        if t < 10.4:
            g = sstep(7.4, 9.2, t) * 0.65 + 0.35 * sstep(9.0, 9.7, t)
            Rc = R0 + 1400 * ease((t - 9.0) / 1.3)
            cm = blur(np.clip(Rc - dC + 1, 0, 1).astype(F32), 3 + 30 * sstep(9, 10.3, t)) * sstep(7.6, 8.6, t)
            m = (cm * g)[..., None]
            frame = frame * (1 - m) + mem * m
        else:
            frame = mem
        # drap qui balaie l'objectif → blanc
        if t > 17.3:
            u = ease((t - 17.35) / 0.9)
            edge = w2 + 120 - (w2 + 500) * u + 40 * np.sin(YY * 0.012 + t * 3)
            cover = np.clip((XX - edge) / 30 + 0.5, 0, 1)
            sheet = np.array([1.0, 0.95, 0.88], F32) * (0.9 + 0.1 * np.sin(XX * 0.03 + YY * 0.01))[..., None]
            frame = frame * (1 - cover[..., None]) + sheet * cover[..., None]
            frame += 0.9 * sstep(17.7, 18.25, t)

    # retour du blanc vers le présent
    if 18.2 <= t < 19.4:
        wv = 1 - sstep(18.25, 19.35, t)
        frame = frame * (1 - wv) + np.array([1.0, 0.97, 0.94], F32) * wv * 1.4

    # --- poussée caméra (crop/zoom)
    if t < 9:
        z = 1.0 + 0.06 * ease(t / 9)
    elif t < 18.3:
        z = 1.0 + 0.05 * ease((t - 9) / 9.3)
    elif t < 27:
        z = 1.0 + 0.09 * ease((t - 18.3) / 8.7)
    else:
        z = 1.09 - 0.06 * ease((t - 27) / 3)

    # bloom
    lum = frame.max(axis=2, keepdims=True)
    frame = frame + blur(np.clip(frame - 0.55, 0, None), 16) * 0.55 + blur(np.clip(frame - 0.8, 0, None), 4) * 0.25

    cw, ch = w2 / z, h2 / z
    x0, y0 = (w2 - cw) / 2, (h2 - ch) / 2
    big = np.stack([np.asarray(
        Image.fromarray(frame[..., k].astype(F32), "F").resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch)),
        dtype=F32) for k in range(3)], axis=-1)

    # --- pluie sur la vitre (présent uniquement)
    rain = 1.0 - sstep(9.2, 10.2, t) if t < 14 else sstep(18.4, 19.4, t)
    if rain > 0:
        base = np.asarray(Image.fromarray(np.clip(blur(lum[..., 0], 6), 0, 2).astype(F32), "F").resize(
            (W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch)), dtype=F32)
        hi = DROP_HI
        shd = DROP_SH
        if t > 25.4:
            k = 1 - sstep(25.4, 26.3, t) * HIS_PRINT_FULL
            hi = hi * k
            shd = shd * k
        big *= (1 - 0.28 * rain * shd)[..., None]
        big += (np.array([1.0, 0.92, 0.85], F32) * (rain * hi * (0.05 + 1.6 * base))[..., None])
        # gouttes qui glissent
        for k in range(NS):
            ty = (t - S_t0[k]) * S_v[k] - 50
            if ty < -50 or ty > H + 400:
                continue
            x = S_x[k] + 6 * math.sin(ty * 0.01 + k)
            r = S_r[k]
            yy0, yy1 = int(max(0, ty - 420)), int(min(H, ty + r + 3))
            xx0, xx1 = int(max(0, x - r - 3)), int(min(W, x + r + 3))
            if yy1 <= yy0 or xx1 <= xx0:
                continue
            px = np.arange(xx0, xx1, dtype=F32)[None, :] - x
            py = np.arange(yy0, yy1, dtype=F32)[:, None] - ty
            head = np.clip(r - np.sqrt(px * px + (py / 1.3) ** 2) + 0.5, 0, 1)
            trail = np.clip(1.6 - np.abs(px), 0, 1) * np.clip(1 + py / 420, 0, 1) * (py < 0)
            bb = base[yy0:yy1, xx0:xx1]
            big[yy0:yy1, xx0:xx1] += (rain * (head * (0.15 + 1.4 * bb) + trail * (0.05 + 0.5 * bb)))[..., None] * F32(0.6)

    # --- étalonnage : courbe filmique, vignettage, grain, fondu final
    big = 1 - np.exp(-big * 1.25)
    big = big * VIGN
    big += np.array([0.008, 0.014, 0.02], F32)
    grain = rng_f.standard_normal((H, W), dtype=F32) * F32(0.022)
    big += grain[..., None] * (0.6 + 0.4 * (1 - big))
    fade_in = sstep(0.0, 1.2, t)
    fade_out = 1 - sstep(28.4, 29.6, t)
    big *= fade_in * fade_out
    return (np.clip(big, 0, 1) * 255 + 0.5).astype(np.uint8)

# ----------------------------------------------------------------------------- main
def main():
    here = os.path.dirname(os.path.abspath(__file__))
    if len(sys.argv) > 2 and sys.argv[1] == "--stills":
        out = os.path.join(here, "stills")
        os.makedirs(out, exist_ok=True)
        for s in sys.argv[2].split(","):
            t = float(s)
            img = render_frame(int(round(t * FPS)))
            Image.fromarray(img).resize((W // 2, H // 2), Image.LANCZOS).save(os.path.join(out, f"t{t:05.1f}.png"))
            print("still", t, flush=True)
        return
    from multiprocessing import Pool
    outp = os.path.join(here, "buee_30s_1080x1920.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain",
           "-pix_fmt", "yuv420p", "-profile:v", "high", "-level", "4.2",
           "-movflags", "+faststart", "-an", outp]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with Pool(os.cpu_count()) as pool:
        for n, fr in enumerate(pool.imap(render_frame, range(NFR), chunksize=2)):
            enc.stdin.write(fr.tobytes())
            if n % 48 == 0:
                print(f"frame {n}/{NFR}", flush=True)
    enc.stdin.close()
    enc.wait()
    print("done", outp)

if __name__ == "__main__":
    main()
