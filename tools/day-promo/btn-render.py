"""Build the Zoom button: frames from btn-zoom.html (rendered at 2x by btn-render.js), then
   btn-zoom.png (2x, true transparency) and btn-zoom.gif (1x, transparent background, 50 ms a frame).
   usage: python3 btn-render.py <frames dir> <out dir>"""
import sys, glob
import numpy as np
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
fs = sorted(glob.glob(src + '/b*.png'))
fr = [Image.open(f).convert('RGBA') for f in fs]
fr[0].save(out + '/btn-zoom.png', optimize=True)
MATTE = np.array([244, 244, 244])  # soft edges blended onto a light grey, like the email background
small = []
for im in fr:
    a = np.array(im.resize((im.width // 2, im.height // 2), Image.LANCZOS)).astype(float)
    al = a[..., 3:4] / 255
    rgb = a[..., :3] * al + MATTE * (1 - al)
    small.append((rgb.astype(np.uint8), a[..., 3] < 110))
mont = Image.fromarray(np.vstack([s[0] for s in small[::5]]))
pal = mont.quantize(colors=255, method=Image.MEDIANCUT, dither=Image.NONE)
P = pal.getpalette()[:255 * 3] + [0, 0, 0]
# frame 1 in full; after it only the pixels that change (the badge and the arrow), the rest left as "keep"
outs, prev = [], None
for i, (rgb, clear) in enumerate(small):
    idx = np.array(Image.fromarray(rgb).quantize(palette=pal, dither=Image.NONE))
    idx[clear] = 255
    keep = idx.copy()
    if prev is not None: keep[idx == prev] = 255
    prev = idx
    im = Image.fromarray(keep.astype(np.uint8)).convert('P'); im.putpalette(P); outs.append(im)
outs[0].save(out + '/btn-zoom.gif', save_all=True, append_images=outs[1:], duration=50, loop=0, transparency=255, disposal=1, optimize=False)
print('ok')
