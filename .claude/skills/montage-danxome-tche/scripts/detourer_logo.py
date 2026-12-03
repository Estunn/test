"""Retire le fond blanc d'un logo en gardant les fins traits blancs du dessin.

Usage : <venv>/bin/python -I detourer_logo.py <entrée> <sortie.png>
- Le blanc relié au bord de l'image devient transparent.
- Les zones blanches fermées mais « pleines » (intérieur d'un O, d'un D…) aussi.
- Les traits blancs fins (contours dessinés dans les lettres) sont conservés.
Si le PNG est déjà transparent, ne pas utiliser ce script : il suffit de le recadrer.
"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage

src, dst = sys.argv[1], sys.argv[2]
img = Image.open(src)
if img.mode == "RGBA" and np.asarray(img)[:, :, 3].min() < 10:
    print("Ce logo est déjà transparent : simple recadrage.")
    img.crop(img.getbbox()).save(dst); sys.exit()

im = np.asarray(img.convert("RGB")).astype(np.int16)
white = (im.min(axis=2) > 225) & ((im.max(axis=2) - im.min(axis=2)) < 30)
lab, n = ndimage.label(white)
border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
bg = np.isin(lab, list(border))
for i in range(1, n + 1):
    if i in border:
        continue
    comp = lab == i
    if ndimage.binary_erosion(comp, iterations=7).any():
        bg |= comp
alpha = np.where(bg, 0, 255).astype(np.float32)
edge = ndimage.binary_dilation(bg, iterations=2) & ~bg
w = (im.min(axis=2) - 150).clip(0, 105) / 105
alpha[edge] = 255 * (1 - w[edge])
out = Image.fromarray(np.dstack([im.clip(0, 255).astype(np.uint8), alpha.astype(np.uint8)]), "RGBA")
out.crop(out.getbbox()).save(dst)
print("Logo détouré :", dst)
