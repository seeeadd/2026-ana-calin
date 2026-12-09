"""A die-cut sticker: a thick, round white border baked around a clean cut-out (from solidcut.py).
sticker.py in.webp out.webp [border_px]"""
import sys
import numpy as np
from PIL import Image, ImageFilter
im = Image.open(sys.argv[1]).convert('RGBA')
R = int(sys.argv[3]) if len(sys.argv) > 3 else 16
P = R + 6
W, H = im.size
big = Image.new('RGBA', (W + 2 * P, H + 2 * P), (0, 0, 0, 0)); big.paste(im, (P, P), im)
A = np.asarray(big.getchannel('A')) > 120
# a round dilation: blur the mask and threshold it, so the border has soft, even curves
m = Image.fromarray((A * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(R * 0.55))
m = Image.fromarray(((np.asarray(m) > 18) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
white = Image.new('RGBA', big.size, (255, 255, 255, 0)); white.putalpha(m)
white.alpha_composite(big)
white.save(sys.argv[2], quality=90, method=6)
print(sys.argv[2], white.size)
