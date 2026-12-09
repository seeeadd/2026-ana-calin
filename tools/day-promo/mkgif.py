import sys, glob, numpy as np
from PIL import Image
src, out, still = sys.argv[1], sys.argv[2], sys.argv[3]
fs = sorted(glob.glob(src + '/f*.png'))
fr = [Image.open(f).convert('RGB').resize((600, 400), Image.LANCZOS) for f in fs]
fr[0].save(still)
# one palette for all frames (255 colours, index 255 kept for "unchanged")
mont = Image.new('RGB', (600, 400 * 6))
for k, i in enumerate(range(0, len(fr), max(1, len(fr) // 6))[:6]): mont.paste(fr[i], (0, 400 * k))
pal = mont.quantize(colors=255, method=Image.MEDIANCUT, dither=Image.NONE)
idx = [np.array(f.quantize(palette=pal, dither=Image.NONE)) for f in fr]
P = pal.getpalette()[:255 * 3] + [0, 0, 0]
TH = int(sys.argv[4]) if len(sys.argv) > 4 else 30
KEY = set(int(k) for k in sys.argv[5].split(',')) if len(sys.argv) > 5 else set()  # frames written in full (scene changes)
pal_rgb = np.array(P).reshape(256, 3).astype(int)
outs, shown = [], None
for i, a in enumerate(idx):
    rgb = pal_rgb[a]
    b = a.copy()
    if i and i not in KEY:
        same = np.abs(rgb - shown).sum(2) <= TH
        b[same] = 255
        shown = np.where(same[..., None], shown, rgb)
    else:
        shown = rgb.copy()
    im = Image.fromarray(b.astype(np.uint8)); im = im.convert('P') if im.mode != 'P' else im; im.putpalette(P); outs.append(im)
outs[0].save(out, save_all=True, append_images=outs[1:], duration=70, loop=0, transparency=255, disposal=1, optimize=False)
print(out)
