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
    D = Image.open(s['design']); dw, dh = D.size
    ink = D.mode == 'RGBA' and s.get('ink')
    d = D.convert('RGB')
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
    if s.get('clean'):   # wipe the old print: lift every dark mark to the surface around it, keep the light and grain
        cm = Image.new('L', (W, H), 0); ImageDraw.Draw(cm).polygon([tuple(p) for p in s['clean']], fill=255); cm = cm.filter(ImageFilter.GaussianBlur(3))
        cur = out
        xs = [p[0] for p in s['clean']]; ys = [p[1] for p in s['clean']]
        x0, x1, y0, y1 = int(min(xs)) - 14, int(max(xs)) + 14, int(min(ys)) - 14, int(max(ys)) + 14
        sub = cur[y0:y1, x0:x1]; L = sub.mean(-1)
        med = np.median(L); paper = L > med - s.get('ink_gap', 28)    # the box's own surface, not its old ink
        paper = np.asarray(Image.fromarray((paper * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(7))) > 0   # stay clear of ink edges
        yy, xx = np.mgrid[y0:y1, x0:x1]; u = (xx - x0) / (x1 - x0); v = (yy - y0) / (y1 - y0)
        Bs = np.stack([np.ones_like(u), u, v, u * u, v * v, u * v], -1)
        fit = np.zeros_like(sub)
        for ch in range(3):
            co, *_ = np.linalg.lstsq(Bs[paper], sub[..., ch][paper], rcond=None); fit[..., ch] = Bs @ co
        rng = np.random.default_rng(7); fit = fit + rng.normal(0, s.get('grain', 2.2), fit.shape)
        cl = cur.copy(); cl[y0:y1, x0:x1] = fit
        k = np.asarray(cm).astype(np.float32)[..., None] / 255
        out = out * (1 - k) + cl * k
    if ink:   # the design is ink on transparent: lay it on the (cleaned) surface, darkened by the surface's own light
        al = D.getchannel('A').transform((W, H), Image.PERSPECTIVE, tuple(c), Image.BICUBIC)
        m = Image.fromarray((np.asarray(m).astype(np.float32) * np.asarray(al).astype(np.float32) / 255).astype(np.uint8))
        surf = out.mean(-1, keepdims=True); ref = np.percentile(surf[np.asarray(m) > 128], 90) if (np.asarray(m) > 128).any() else 255
        mm = np.asarray(m).astype(np.float32)[..., None] / 255
        dd = np.asarray(big).astype(np.float32) * np.clip(out / np.maximum(np.asarray(s.get('paper', [241, 189, 39]), np.float32), 1), 0.6, 1.08)
        out = out * (1 - mm) + dd * mm
        continue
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
