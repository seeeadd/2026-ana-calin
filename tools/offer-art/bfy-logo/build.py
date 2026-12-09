#!/usr/bin/env python3
"""Built For You logo (Dec 9). A sibling of The Exit Lab flask: her sunflower, growing out of an open parcel box
(the whole launch, packed and handed to you). Wordmark: the Lab's lowercase Manrope ExtraBold, her sunflower on the i.

    python3 tools/offer-art/bfy-logo/build.py     # writes the SVGs here and copies the page ones to img/bfy/brand/

Sean, Dec 9: "add logos here. also make a logo for built for you after"
"""
import os, sys, shutil
OUTDIR = HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'offer-art', 'brand', 'round2'))
from variants import *          # round-2 library: P, flask, B_word, brush, sunflower, place, wrap_svg ...
HERE = OUTDIR

BOX = '#F72585'      # the page's pink
BOX_D = '#C8146F'    # inside of the box
TAPE = '#FFF8EE'

def parcel(pp, sw=3.0):
    """her sunflower with stem and leaf, standing in an open box. box (x, y, w, h) like the flask's 'tall' tier."""
    mono_ = pp.get('mono')
    fill = pp['line'] if mono_ else BOX
    inner = pp['bg'] if mono_ else BOX_D
    x0, x1, yt, yb = 26.0, 74.0, 80.0, 122.0
    parts = []
    # back of the box (the inside), seen through the opening
    parts.append(f'<path d="M{x0+3} {yt} L{x0+7} {yt-6} H{x1-7} L{x1-3} {yt} Z" fill="{inner}"/>')
    # sunflower: stem and leaf go down into the box
    parts.append(sunflower(50.0, 27.0, 50.0, sun=pp['flower'], ink=pp['line'], stem=True, leaf=True))
    # flaps, opened out
    lf = [(x0, yt), (x0 - 9, yt - 9.5), (x0 + 6, yt - 12), (x0 + 9, yt - 6)]
    rf = [(x1, yt), (x1 + 9, yt - 9.5), (x1 - 6, yt - 12), (x1 - 9, yt - 6)]
    for k, f in enumerate((lf, rf)):
        parts.append(f'<path d="{poly_d(f)}" fill="{fill}"/><path d="{brush(f, sw*0.85, seed=81+k)}" fill="{pp["line"]}" fill-rule="evenodd"/>')
    # the front of the box
    fr = [(x0, yt), (x1, yt), (x1 - 1.0, yb), (x0 + 1.0, yb)]
    parts.append(f'<path d="{poly_d(fr)}" fill="{fill}"/>')
    if not mono_:
        # tape across the front and a little light on the left edge
        parts.append(f'<path d="M45 {yt+0.5} H55 V{yb-0.5} H45 Z" fill="{TAPE}" opacity=".9"/>')
        parts.append(f'<path d="M{x0+4} {yt+5} V{yb-6}" stroke="#FF7AB8" stroke-width="1.8" stroke-linecap="round" opacity=".9"/>')
    parts.append(f'<path d="{brush(fr, sw, seed=83, wv=.16)}" fill="{pp["line"]}" fill-rule="evenodd"/>')
    # a heart on the tape: for you
    hc = 50, yt + 20
    if not mono_:
        parts.append(f'<path d="M{hc[0]} {hc[1]+4.2} C {hc[0]-6.5} {hc[1]-0.5}, {hc[0]-4.2} {hc[1]-6.2}, {hc[0]} {hc[1]-2.6} '
                     f'C {hc[0]+4.2} {hc[1]-6.2}, {hc[0]+6.5} {hc[1]-0.5}, {hc[0]} {hc[1]+4.2} Z" fill="{PINK}"/>')
    return ''.join(parts), (15.0, 1.0, 70.0, 123.5), ''

def word(pp, size=100, x=0, y=0):
    """B_word with room for the descender of the y (the Lab's wordmark has none)"""
    b, (bx, by, bw, bh) = B_word(pp, size, text='built for you', x=x, y=y)
    return b, (bx, by, bw, bh + 0.22 * size)

def lockup(pp, H=100.0):
    mb, mbox, defs = parcel(pp)
    m, (mw, mh) = place(mb, mbox, 0, 0, h=H)
    gap, S, base = H * 0.14, H * 0.5, H * 0.63
    wb, wbox = word(pp, S, x=mw + gap, y=base)
    return m + wb, (0, min(0, wbox[1]), mw + gap + wbox[2], max(H, wbox[1] + wbox[3]) - min(0, wbox[1])), defs

C, K = P('cream'), P('dark')
T = 'Built For You'
def out(name, s):
    open(os.path.join(HERE, name), 'w').write(s)
mb = parcel(C)
out('mark.svg', wrap_svg((mb[0], mb[1]), 0.02, h=140, title=T))
out('mark-dark.svg', wrap_svg((parcel(K)[0], mb[1]), 0.02, h=140, title=T))
wb, wbox = word(C, 100); out('wordmark.svg', wrap_svg((wb, wbox), 0.01, h=120, title=T))
wb, wbox = word(K, 100); out('wordmark-dark.svg', wrap_svg((wb, wbox), 0.01, h=120, title=T))
b, box, d = lockup(C); out('lockup.svg', wrap_svg((b, box), 0.02, h=120, title=T))
b, box, d = lockup(K); out('lockup-dark.svg', wrap_svg((b, box), 0.02, h=120, title=T))
dst = os.path.join(ROOT, 'img', 'bfy', 'brand'); os.makedirs(dst, exist_ok=True)
for n in ('mark.svg', 'wordmark.svg', 'wordmark-dark.svg', 'lockup.svg', 'lockup-dark.svg'):
    shutil.copy(os.path.join(HERE, n), os.path.join(dst, n))
print('ok')
