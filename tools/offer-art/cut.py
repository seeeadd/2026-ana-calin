"""Cut a product photo off its soft studio background.
Background: a smooth surface fitted to the border pixels (quadratic per channel). Object: pixels far from it, closed,
holes filled (anything not reachable from the border). Outside the object, shadows stay as semi-transparent ink
(colour-to-alpha against the background). Usage: cut.py in.jpg out.png [T_obj] [shadow_gain]"""
import sys, os, numpy as np
from PIL import Image, ImageFilter, ImageDraw
src, out = sys.argv[1], sys.argv[2]
T = float(sys.argv[3]) if len(sys.argv) > 3 else 30
G = float(sys.argv[4]) if len(sys.argv) > 4 else 1.6
im = Image.open(src).convert('RGB'); W, H = im.size
a = np.asarray(im).astype(np.float32)
# fit the background from a 24px border
yy, xx = np.mgrid[0:H, 0:W]; x = xx / W; y = yy / H
B = 24; m = np.zeros((H, W), bool); m[:B] = m[-B:] = True; m[:, :B] = m[:, -B:] = True
def basis(x, y): return np.stack([np.ones_like(x), x, y, x * x, y * y, x * y], -1)
A = basis(x[m], y[m]); bg = np.zeros_like(a)
for c in range(3):
    coef, *_ = np.linalg.lstsq(A, a[..., c][m], rcond=None)
    bg[..., c] = basis(x, y) @ coef
# edges, not colour distance: a white card on a white ground still has an edge; soft shadows and floor reflections don't
g = np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(1.5))).astype(np.float32)
gx = np.zeros_like(g); gy = np.zeros_like(g); gx[:, 1:-1] = g[:, 2:] - g[:, :-2]; gy[1:-1] = g[2:] - g[:-2]
e = np.hypot(gx, gy)
d = np.abs(a - bg).max(-1)
obj = Image.fromarray((((e > T) | (d > 70)) * 255).astype(np.uint8))
K = int(sys.argv[5]) if len(sys.argv) > 5 else 15
obj = obj.filter(ImageFilter.MaxFilter(K)).filter(ImageFilter.MinFilter(K))           # close gaps between edges
# fill holes: flood the background from the border on a padded copy
pad = Image.new('L', (W + 2, H + 2), 0); pad.paste(obj, (1, 1))
ImageDraw.floodfill(pad, (0, 0), 128)
fill = np.asarray(pad)[1:-1, 1:-1] != 128
import os, json
# refine: near-white floor that the big close swallowed, reachable from outside through flat floor, is not object
small = Image.fromarray((((e > T) | (d > 70)) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))
flat = (np.asarray(small) == 0) & (d < float(os.environ.get('DW', 16)))
pad2 = Image.new('L', (W + 2, H + 2), 0); pad2.paste(Image.fromarray((~flat * 255).astype(np.uint8)), (1, 1))
ImageDraw.floodfill(pad2, (0, 0), 128)
reach = np.asarray(pad2)[1:-1, 1:-1] == 128
fill = fill & ~reach
if os.environ.get('POLY'):   # the object must sit inside these polygons (floor reflections and stray paper drop out)
    pm = Image.new('L', (W, H), 0)
    for p in json.loads(os.environ['POLY']): ImageDraw.Draw(pm).polygon([tuple(q) for q in p], fill=255)
    fill = fill & (np.asarray(pm) > 0)
if os.environ.get('FORCE'):   # white paper on white: these polygons are object whatever the edges say
    pm = Image.new('L', (W, H), 0)
    for p in json.loads(os.environ['FORCE']): ImageDraw.Draw(pm).polygon([tuple(q) for q in p], fill=255)
    fill = fill | (np.asarray(pm) > 0)
if os.environ.get('CUTOUT'):   # or: these polygons are never object
    pm = Image.new('L', (W, H), 0)
    for p in json.loads(os.environ['CUTOUT']): ImageDraw.Draw(pm).polygon([tuple(q) for q in p], fill=255)
    fill = fill & (np.asarray(pm) == 0)
solid = Image.fromarray((fill * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.0))
sa = np.asarray(solid).astype(np.float32) / 255
# shadows: darkening against the background, as black with alpha
lum = a.mean(-1); bl = bg.mean(-1)
sh = np.clip((bl - lum) / np.maximum(bl, 1) * G, 0, 0.85)
sh = np.clip((sh - 0.05) / 0.95, 0, 1)   # the photo's faint vignette is not a shadow
near = Image.fromarray((sa * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(int(os.environ.get('NEAR', 61)))).filter(ImageFilter.GaussianBlur(30))
sh = sh * (np.asarray(near).astype(np.float32) / 255)   # shadows only close to the objects
if os.environ.get('NOSHADOW'):   # leftover paper from the photo: no shadow there either
    pm = Image.new('L', (W, H), 0)
    for p in json.loads(os.environ['NOSHADOW']): ImageDraw.Draw(pm).polygon([tuple(q) for q in p], fill=255)
    sh = sh * (1 - np.asarray(pm.filter(ImageFilter.GaussianBlur(4))).astype(np.float32) / 255)
alpha = np.maximum(sa, sh)
s3 = sa[..., None]
fg = np.where(s3 > 0.02, (a - bg * (1 - s3)) / np.maximum(s3, 0.02), a)   # edge pixels: take the white ground out of them (no light fringe)
rgb = np.clip(fg, 0, 255) * s3 + np.array([40, 28, 20], np.float32) * (1 - s3)     # shadow tint: warm ink
rgba = np.dstack([np.clip(rgb, 0, 255), alpha * 255]).astype(np.uint8)
o = Image.fromarray(rgba, 'RGBA')
bb = o.getchannel('A').point(lambda v: 255 if v > 10 else 0).getbbox()
if bb:
    l, t, r, b = bb; p = 16
    o = o.crop((max(0, l - p), max(0, t - p), min(W, r + p), min(H, b + p)))
o.save(out)
print(out, o.size)
