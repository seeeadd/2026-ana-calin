#!/usr/bin/env python3
"""Regenerate the three data files lib.py reads, from Ana's own assets (run once; build.py does not need it).

    python3 tools/offer-art/brand/extract.py

_sunflower.json  her sunflower (head, eyes, mouth, stem, leaf): the traced paths of the hero sunflower on /program/
                 (tools/offer-pages/parts/v6-hero.html), themselves traced from her How We Grow mark
_sig.txt         her signature "Ana Calin" (tools/offer-pages/parts/sig.html, the filled ink path)
_hwg.json        her How We Grow wordmark, traced from img/how-we-grow-wordmark.png with OpenCV; the black block is
                 kept as a clean rectangle, "how we" and "grow" are traced
"""
import os, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))

s = open(os.path.join(ROOT, 'tools/offer-pages/parts/v6-hero.html')).read()
sf = {}
m = re.search(r'<g id="hwg-head"><path d="([^"]+)" fill="#FFC300"/><path d="([^"]+)" fill="#1A1412" fill-rule="evenodd"/></g>', s)
sf['head_fill'], sf['head_ink'] = m.group(1), m.group(2)
sf['stem'] = re.search(r'<path class="sb-stem" d="([^"]+)"', s).group(1)
m = re.search(r'<g class="sb-leaf"><path d="([^"]+)" fill="#FFC300"/><path d="([^"]+)" fill="#1A1412" fill-rule="evenodd"/></g>', s)
sf['leaf_fill'], sf['leaf_ink'] = m.group(1), m.group(2)
sf['eyes'] = re.search(r'<path class="sf-eyes" d="([^"]+)"', s).group(1)
sf['mouth'] = re.search(r'<path class="sf-mouth" d="([^"]+)"', s).group(1)
json.dump(sf, open(os.path.join(HERE, '_sunflower.json'), 'w'))

g = open(os.path.join(ROOT, 'tools/offer-pages/parts/sig.html')).read()
open(os.path.join(HERE, '_sig.txt'), 'w').write(
    re.search(r'<g mask="url\(#sigm\)" class="ink" filter="url\(#sigink\)"><path d="([^"]+)"', g).group(1))

import numpy as np, cv2
from PIL import Image
im = np.array(Image.open(os.path.join(ROOT, 'img/how-we-grow-wordmark.png')).convert('RGBA')).astype(float) / 255
a, r, gg, b = im[..., 3], im[..., 0], im[..., 1], im[..., 2]
lum = r * 0.3 + gg * 0.59 + b * 0.11
dark = a * (1 - np.clip((lum - 0.15) / 0.35, 0, 1))
yel = a * np.clip((r - 0.5) / 0.4, 0, 1) * np.clip((0.5 - b) / 0.4, 0, 1)
dark[96:, :] = 0
S = 8
def trace(mask, blur, eps):
    big = cv2.resize((mask * 255).astype(np.uint8), None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC)
    big = cv2.GaussianBlur(big, (0, 0), blur)
    _, th = cv2.threshold(big, 127, 255, cv2.THRESH_BINARY)
    cs, _ = cv2.findContours(th, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    d = []
    for c in cs:
        if cv2.contourArea(c) < S * S * 2:
            continue
        p = cv2.approxPolyDP(c, eps, True).reshape(-1, 2) / S
        d.append('M' + ' '.join(f'{x:.2f} {y:.2f}' for x, y in p) + 'Z')
    return ''.join(d)
json.dump({'w': 412, 'h': 285, 'block': [0, 98, 412, 187], 'dark': trace(dark, S * 0.9, 2.0), 'yel': trace(yel, S * 1.1, 2.0)},
          open(os.path.join(HERE, '_hwg.json'), 'w'))
print('extracted')
