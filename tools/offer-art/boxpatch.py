"""Make flat brand patches for a printed box face: patch.py photo quadjson out.png kind [args]
kind front: flask + wordmark + tagline; strip: one line of caps; side: wordmark rotated 90 (reads top to bottom)."""
import sys, json, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
photo, quad, out, kind = sys.argv[1], json.loads(sys.argv[2]), sys.argv[3], sys.argv[4]
ph = Image.open(photo).convert('RGB')
xs = [p[0] for p in quad]; ys = [p[1] for p in quad]
reg = ph.crop((min(xs), min(ys), max(xs), max(ys))).filter(ImageFilter.MaxFilter(15))
import os
bg = tuple(json.loads(os.environ['BG'])) if os.environ.get('BG') else tuple(int(v) for v in np.percentile(np.asarray(reg).reshape(-1, 3), 70, axis=0))
INK = (34, 26, 20)
w = ((quad[1][0] - quad[0][0]) ** 2 + (quad[1][1] - quad[0][1]) ** 2) ** .5
h = ((quad[3][0] - quad[0][0]) ** 2 + (quad[3][1] - quad[0][1]) ** 2) ** .5
S = 5; W, H = int(w * S), int(h * S)
im = Image.new('RGBA', (W, H), (0, 0, 0, 0)) if os.environ.get('TRANSP') else Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
B = '/tmp/claude-0/s/105658441718/scratchpad/mk/'
def tint(png, col):   # the wordmark in box ink, keeping the sunflower's own colours
    a = Image.open(png).convert('RGBA'); arr = np.asarray(a).astype(np.float32)
    dark = (arr[..., :3].sum(-1) < 200)
    arr[dark, 0], arr[dark, 1], arr[dark, 2] = col
    return Image.fromarray(arr.astype(np.uint8), 'RGBA')
def caps(text, width, weight='SemiBold', track=.12, mx=200):
    f = None
    for size in range(int(mx), 6, -1):
        f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf' % weight, size)
        tw = sum(f.getlength(c) for c in text) + track * size * (len(text) - 1)
        if tw <= width: return f, size, tw
def draw_caps(d, text, cx, cy, width, weight='SemiBold', track=.12, mx=200):
    f, size, tw = caps(text, width, weight, track, mx); x = cx - tw / 2
    for c in text:
        d.text((x, cy), c, font=f, fill=INK, anchor='lm'); x += f.getlength(c) + track * size
if kind == 'front':
    fl = Image.open(B + 'brand-flask.png').convert('RGBA'); fh = int(H * .92); fl = fl.resize((int(fl.size[0] * fh / fl.size[1]), fh), Image.LANCZOS)
    (im.alpha_composite(fl, tuple(int(v) for v in (int(W * .02), (H - fh) // 2))) if im.mode == 'RGBA' else im.paste(fl, (int(W * .02), (H - fh) // 2), fl))
    x0 = int(W * .02) + fl.size[0] + int(W * .05); rw = W - x0 - int(W * .02)
    wm = tint(B + 'brand-wordmark.png', INK); wh = int(wm.size[1] * rw / wm.size[0]); wm = wm.resize((rw, wh), Image.LANCZOS)
    y0 = int(H * .30); (im.alpha_composite(wm, tuple(int(v) for v in (x0, y0))) if im.mode == 'RGBA' else im.paste(wm, (x0, y0), wm))
    draw_caps(d, os.environ.get('TAG', 'LIVE WITH ANA CALIN'), x0 + rw / 2, y0 + wh + H * .14, rw, mx=H * .062)
elif kind == 'strip':
    draw_caps(d, sys.argv[5], W / 2, H / 2, W * .92, 'Medium', .1, mx=H * .68)
elif kind == 'side':
    wm = tint(B + 'brand-wordmark.png', INK); L = int(H * .72); wm = wm.resize((L, int(wm.size[1] * L / wm.size[0])), Image.LANCZOS).rotate(-90, expand=True)
    if wm.size[0] > W * .62: wm = wm.resize((int(W * .62), int(wm.size[1] * W * .62 / wm.size[0])), Image.LANCZOS)
    (im.alpha_composite(wm, tuple(int(v) for v in ((W - wm.size[0]) // 2, (H - wm.size[1]) // 2))) if im.mode == 'RGBA' else im.paste(wm, ((W - wm.size[0]) // 2, (H - wm.size[1]) // 2), wm))
im.save(out); print(out, im.size, bg)
