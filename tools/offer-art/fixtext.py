"""Retype a few wrong words in a photo: cover the word with its own background colour, draw the right word.
fixtext.py in out spec.json   spec: [{"rect":[x0,y0,x1,y1], "text":"clear", "font":path, "size":px,
"at":[x, baseline y], "color":[r,g,b] or null (darkest in the rect), "bg": null (median of the rect's border)}]"""
import sys, json, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
im = Image.open(sys.argv[1]).convert('RGB'); a = np.asarray(im).astype(float)
for s in json.load(open(sys.argv[3])):
    x0, y0, x1, y1 = s['rect']
    reg = a[y0:y1, x0:x1].reshape(-1, 3)
    ring = np.concatenate([a[y0 - 2, x0:x1], a[y1 + 1, x0:x1], a[y0:y1, x0 - 2], a[y0:y1, x1 + 1]])
    bg = tuple(int(v) for v in (s.get('bg') or np.median(ring, 0)))
    col = tuple(int(v) for v in (s.get('color') or reg[np.argsort(reg.sum(1))[max(0, len(reg) // 60)]]))
    layer = im.copy(); d = ImageDraw.Draw(layer)
    d.rectangle([x0, y0, x1, y1], fill=bg)
    f = ImageFont.truetype(s['font'], s['size'])
    d.text(tuple(s['at']), s['text'], font=f, fill=col, anchor='ls')
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rectangle([x0 - 1, y0 - 1, x1 + 1, y1 + 1], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(0.8))
    layer = layer.filter(ImageFilter.GaussianBlur(s.get('soft', 0.35)))
    im = Image.composite(layer, im, m)
im.save(sys.argv[2], quality=95)
