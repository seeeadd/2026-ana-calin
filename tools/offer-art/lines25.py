import numpy as np
from PIL import Image, ImageDraw
im = Image.open('f25.jpg').convert('RGB'); a = np.asarray(im).astype(np.float32)
Y0, Y1 = 394, 758
groups = [[(1743, 1733.5), (1747, 1738), (1750, 1741)], [(1792, 1781), (1795, 1784), (1798, 1788)]]
def xat(l, y): return l[0] + (l[1] - l[0]) * (y - 450) / 290
for gi, g in enumerate(groups):   # wipe the soft old lines: each row between them becomes the surface on either side
    for y in range(Y0, Y1):
        xl = int(np.floor(xat(g[0], y))) - 3; xr = int(np.ceil(xat(g[2], y))) + (3 if gi == 0 else 1)
        L = a[y, xl - 2:xl].mean(0); R = a[y, xr + 1:xr + 3].mean(0) if gi == 0 else L
        for x in range(xl, xr + 1):
            t = (x - xl) / (xr - xl); a[y, x] = L * (1 - t) + R * t
S = 4; W, H = im.size
m = Image.new('L', (W * S, H * S), 0); d = ImageDraw.Draw(m)
for g in groups:
    for l in g:
        d.line([(xat(l, Y0) * S, Y0 * S), (xat(l, Y1) * S, Y1 * S)], fill=255, width=int(1.0 * S))
m = np.asarray(m.resize((W, H), Image.LANCZOS)).astype(np.float32)[..., None] / 255
a = a * (1 - m * 0.42)
rng = np.random.default_rng(3)
Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save('f25.jpg', quality=95)
