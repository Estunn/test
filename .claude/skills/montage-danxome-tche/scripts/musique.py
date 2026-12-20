"""Compose une musique douce (sans droits) : accords tenus, notes type balafon en pentatonique,
basse légère, shaker discret, réverbération. La minor, 92 BPM, fondu d'entrée 2 s et de sortie 3 s.

Usage : python3 musique.py <sortie.wav> <durée_en_secondes> [graine]
Changer la graine donne une variante de mélodie.
"""
import sys, numpy as np, wave
SR = 48000; dur = float(sys.argv[2]); bpm = 92.0; beat = 60 / bpm
N = int(SR * (dur + 3)); L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 7)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def add(sig, t, pan=0.0, g=1.0):
    i = int(t * SR); j = min(N, i + len(sig))
    if i >= N: return
    L[i:j] += sig[:j-i] * g * (1 - pan) / 2 * 2 ** .5; R[i:j] += sig[:j-i] * g * (1 + pan) / 2 * 2 ** .5
def balafon(m, d=1.2):
    t = np.arange(int(SR * d)) / SR; f = hz(m)
    s = (np.sin(2*np.pi*f*t) * np.exp(-t*5) + .35*np.sin(2*np.pi*f*3.98*t)*np.exp(-t*14) + .12*np.sin(2*np.pi*f*9.9*t)*np.exp(-t*30))
    a = np.minimum(1, t / .003); return s * a
def pad(ms, d):
    t = np.arange(int(SR * d)) / SR; s = np.zeros_like(t)
    for m in ms:
        for det in (-.12, .12):
            f = hz(m + det); s += np.sin(2*np.pi*f*t) + .25*np.sin(2*np.pi*2*f*t) + .08*np.sin(2*np.pi*3*f*t)
    env = np.minimum(1, t / .9) * np.minimum(1, (d - t) / .9); return s * env / (len(ms) * 2)
def bass(m, d):
    t = np.arange(int(SR * d)) / SR; f = hz(m)
    return (np.sin(2*np.pi*f*t) + .2*np.sin(2*np.pi*2*f*t)) * np.exp(-t*2.2) * np.minimum(1, t/.01)
def shaker(d=.09):
    n = int(SR * d); x = rng.standard_normal(n); x = np.diff(np.concatenate([[0], x]))  # aigu
    return x * np.exp(-np.arange(n) / SR * 45)
# Progression douce en la mineur : Am7 – Fmaj7 – C – G (2 temps... ici 4 temps par accord)
chords = [([57, 60, 64, 67], 45), ([53, 57, 60, 64], 41), ([48, 52, 55, 60], 48), ([55, 59, 62, 67], 43)]
penta = [69, 72, 74, 76, 79, 81, 84]          # la mineur pentatonique
# Motif mélodique de 2 mesures (croches), repris avec variations ; None = silence
motifs = [[76, None, 74, 72, None, 69, 72, None], [74, 76, None, 79, 76, None, 74, None],
          [72, None, 74, 76, None, 79, 81, None], [79, 76, None, 74, 72, None, 69, None]]
bar = 4 * beat; nb = int(dur / bar) + 2
for b in range(nb):
    t0 = b * bar; ch, root = chords[b % 4]
    add(pad(ch, bar + .9), t0, 0, .16)
    for k in (0, 2, 2.5): add(bass(root - 12 if k else root, beat * 1.4), t0 + k * beat, 0, .32 if k == 0 else .18)
    if b >= 1:   # la mélodie entre après une mesure
        mot = motifs[b % 4]
        for k, m in enumerate(mot):
            if m is None: continue
            if b % 8 >= 4 and rng.random() < .3: m = int(rng.choice(penta))
            add(balafon(m), t0 + k * beat / 2, rng.uniform(-.35, .35), .20 * (1.0 if k % 2 == 0 else .75))
            add(balafon(m + 12, .6), t0 + k * beat / 2 + .002, .4, .035)
    if b >= 2:   # shaker doux en doubles croches
        for k in range(16): add(shaker(), t0 + k * beat / 4 + rng.uniform(-.004, .004), .3, .05 if k % 4 == 2 else .022)
# Réverbération (réponse impulsionnelle synthétique)
ir_t = np.arange(int(SR * 2.2)) / SR; ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 3.2); ir /= np.abs(ir).sum() ** .5 * 6
def conv(x): n = 1 << int(np.ceil(np.log2(len(x) + len(ir)))); return np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(ir, n), n)[:len(x)]
L2 = L + .35 * conv(L); R2 = R + .35 * conv(np.roll(R, 600))
out = np.stack([L2, R2], 1)[:int(SR * dur)]
t = np.arange(len(out)) / SR; out *= np.minimum(1, t / 2.0)[:, None] * np.minimum(1, (dur - t) / 3.0)[:, None]
out = out / np.abs(out).max() * .7
with wave.open(sys.argv[1], 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
