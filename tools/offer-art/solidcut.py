"""A cut-out with its baked soft shadow taken off, for a CSS outline that follows the object only.
solidcut.py in.webp out.webp : keeps the solid object (alpha >= 200), fills holes inside it, keeps a 2 px soft edge."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
im = Image.open(sys.argv[1]).convert('RGBA'); a = np.array(im).astype(float); W, H = im.size
solid = a[..., 3] >= 200
m = Image.fromarray((solid * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3))
pad = Image.new('L', (W + 2, H + 2), 0); pad.paste(m, (1, 1)); ImageDraw.floodfill(pad, (0, 0), 128)
inside = np.asarray(pad)[1:-1, 1:-1] != 128            # the object and every hole inside it
near = np.asarray(Image.fromarray((inside * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))) > 0
A = a[..., 3].copy()
A[inside] = np.maximum(A[inside], 255 * (a[..., 3][inside] >= 200) + a[..., 3][inside] * (a[..., 3][inside] < 200))
A[inside & (a[..., 3] < 200)] = 255                     # holes inside the object become solid (their colour is the photo's)
A[~near] = 0                                             # the baked floor shadow goes
A[near & ~inside] = np.minimum(A[near & ~inside], 255) * 0.9
a[..., 3] = A
bb = Image.fromarray(a.astype(np.uint8)).getbbox()
out = Image.fromarray(a.astype(np.uint8)).crop((max(bb[0] - 8, 0), max(bb[1] - 8, 0), min(bb[2] + 8, W), min(bb[3] + 8, H)))
out.save(sys.argv[2], quality=90, method=6)
print(sys.argv[2], out.size)
