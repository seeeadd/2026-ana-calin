"""Lay an exact design back onto a flat surface in a photo (a screen or a printed page).
warp.py photo out spec.json   spec: [{"design": path, "quad": [[x,y] TL, TR, BR, BL], "keep": [polygons kept from
the photo], "clip": [polygon the paste is limited to], "shade": true, "screen": false}]
The design is warped with a homography, shaded by the photo's own low-frequency light, feathered at the edges."""
import sys, json, numpy as np
from PIL import Image, ImageDraw, ImageFilter
photo = Image.open(sys.argv[1]).convert('RGB'); W, H = photo.size
spec = json.load(open(sys.argv[3]))
out = np.asarray(photo).astype(np.float32)

def coeffs(dst, src):   # PIL wants the map from output (photo) coords to input (design) coords
    A = []; b = []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; b += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(b, float))

for s in spec:
    d = Image.open(s['design']).convert('RGB'); dw, dh = d.size
    q = s['quad']
    c = coeffs(q, [(0, 0), (dw, 0), (dw, dh), (0, dh)])
    big = d.transform((W, H), Image.PERSPECTIVE, tuple(c), Image.BICUBIC)
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon([tuple(p) for p in q], fill=255)
    if s.get('clip'):
        cm = Image.new('L', (W, H), 0); ImageDraw.Draw(cm).polygon([tuple(p) for p in s['clip']], fill=255)
        m = Image.fromarray(np.minimum(np.asarray(m), np.asarray(cm)))
    for k in s.get('keep', []):
        ImageDraw.Draw(m).polygon([tuple(p) for p in k], fill=0)
    m = m.filter(ImageFilter.GaussianBlur(s.get('feather', 1.2)))
    mm = np.asarray(m).astype(np.float32)[..., None] / 255
    dd = np.asarray(big).astype(np.float32)
    if s.get('shade', True):
        L = np.asarray(photo.convert('L').filter(ImageFilter.MaxFilter(s.get('mx', 21))).filter(ImageFilter.GaussianBlur(s.get('blur', 40)))).astype(np.float32)
        inside = np.asarray(m) > 128
        ref = np.percentile(L[inside], 92) if inside.any() else 255
        sh = np.clip(L / max(ref, 1), s.get('lo', 0.82), 1.03)[..., None]
        dd = dd * sh
    if s.get('glare'):   # a screen keeps a little of the photo's bright reflection
        g = s['glare']; pv = out
        dd = dd * (1 - g) + np.maximum(dd, pv) * g
    out = out * (1 - mm) + dd * mm
o = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
o.save(sys.argv[2], quality=95)
if len(sys.argv) > 4:   # debug: outline the quads
    dbg = o.copy(); dr = ImageDraw.Draw(dbg)
    for s in spec: dr.polygon([tuple(p) for p in s['quad']], outline=(255, 0, 0))
    dbg.save(sys.argv[4])
