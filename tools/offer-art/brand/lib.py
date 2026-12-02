"""Shared drawing library for The Exit Lab brand (tools/offer-art/brand/).

Text is outlined from Ana's own font files (assets/fonts/g) with the fonts' pair kerning plus our own
per-pair spacing; her sunflower, her signature and her How We Grow wordmark come from her own assets.
Nothing here is an AI image.
"""
import math, os, re, json
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.varLib.instancer import instantiateVariableFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
FONTS = os.path.join(ROOT, 'assets', 'fonts', 'g')

# ---------- Ana's colours (playbook clients/ana-calin.md) ----------
SUN, SUN2 = '#FFD400', '#FFC300'          # sunflower; her How We Grow yellow
INK, ESP, ESP2, ESP3 = '#1A1412', '#2B1F12', '#3D2C18', '#523B20'
CREAM, PAPER, WHITE = '#FFF8EE', '#FFFCF7', '#FFFFFF'
BLUE, BLUE_D, BLUE_T = '#1B63A9', '#134A7D', '#BFD7EC'
PINK, PINK_INK = '#F72585', '#D81B6E'
INK3 = '#7A6A60'

# ---------- fonts ----------
SERIF = ('instrument-serif-normal-c008db.woff2', None)
SERIF_I = ('instrument-serif-italic-26082c.woff2', None)
def MAN(w): return ('manrope-normal-b222d8.woff2', w)

_cache = {}
def font(spec):
    if spec not in _cache:
        name, wght = spec
        f = TTFont(os.path.join(FONTS, name))
        if wght is not None and 'fvar' in f:
            f = instantiateVariableFont(f, {'wght': wght})
        _cache[spec] = dict(f=f, gs=f.getGlyphSet(), cmap=f.getBestCmap(), upm=f['head'].unitsPerEm,
                            pairs=_kern_pairs(f))
    return _cache[spec]

def _kern_pairs(f):
    pairs = {}
    if 'GPOS' not in f:
        return pairs
    for lk in f['GPOS'].table.LookupList.Lookup:
        subs = lk.SubTable
        if lk.LookupType == 9:
            subs = [s.ExtSubTable for s in subs if s.ExtensionLookupType == 2]
        elif lk.LookupType != 2:
            continue
        for st in subs:
            cov = st.Coverage.glyphs
            if st.Format == 1:
                for g1, ps in zip(cov, st.PairSet):
                    for pv in ps.PairValueRecord:
                        v = getattr(pv.Value1, 'XAdvance', 0) or 0
                        if v and (g1, pv.SecondGlyph) not in pairs:
                            pairs[(g1, pv.SecondGlyph)] = v
            elif st.Format == 2:
                pairs.setdefault('__cls__', []).append((set(cov), st.ClassDef1.classDefs, st.ClassDef2.classDefs, st.Class1Record))
    return pairs

def _kern(pairs, a, b):
    if (a, b) in pairs:
        return pairs[(a, b)]
    for cov, c1, c2, recs in pairs.get('__cls__', []):
        if a in cov:
            v = getattr(recs[c1.get(a, 0)].Class2Record[c2.get(b, 0)].Value1, 'XAdvance', 0) or 0
            if v:
                return v
    return 0

def layout(spec, text, size, track=0.0, adj=None, subs=None):
    """Glyph placements for text. track and adj values are in em; adj maps 'ab' (a pair of characters,
    or 'i:ab' for the i-th occurrence) to extra space before b. subs maps an index to a glyph name."""
    F = font(spec)
    adj, subs = adj or {}, subs or {}
    sc = size / F['upm']
    out, x, prev, prevch = [], 0.0, None, None
    for i, ch in enumerate(text):
        g = subs.get(i) or F['cmap'].get(ord(ch))
        if g is None:
            continue
        if prev:
            x += _kern(F['pairs'], prev, g) * sc
            x += adj.get(prevch + ch, 0) * size + adj.get(f'{i}', 0) * size
        out.append(dict(g=g, ch=ch, i=i, x=x, w=F['gs'][g].width * sc))
        x += F['gs'][g].width * sc + track * size
        prev, prevch = g, ch
    width = x - track * size
    return out, width

def glyph_d(spec, g, size, x, y, drop_top_contour=False):
    F = font(spec)
    sc = size / F['upm']
    pen = SVGPathPen(F['gs'])
    F['gs'][g].draw(TransformPen(pen, (sc, 0, 0, -sc, x, y)))
    return pen.getCommands()

def glyph_bounds(spec, g, size):
    F = font(spec)
    bp = BoundsPen(F['gs'])
    F['gs'][g].draw(bp)
    sc = size / F['upm']
    b = bp.bounds or (0, 0, 0, 0)
    return (b[0] * sc, -b[3] * sc, b[2] * sc, -b[1] * sc)   # svg coords (y down), baseline at 0

def text_d(spec, text, size, x=0, y=0, track=0.0, adj=None, subs=None, anchor='start'):
    gl, w = layout(spec, text, size, track, adj, subs)
    if anchor == 'middle':
        x -= w / 2
    elif anchor == 'end':
        x -= w
    d = ' '.join(glyph_d(spec, p['g'], size, x + p['x'], y) for p in gl)
    for p in gl:
        p['x'] += x
    return d, w, gl

def metrics(spec, size):
    f = font(spec)['f']
    os2 = f['OS/2']
    u = font(spec)['upm']
    return dict(cap=os2.sCapHeight * size / u, xh=os2.sxHeight * size / u)

def arc_text(spec, text, size, r, center_deg=0, track=0.0, bottom=False, adj=None):
    """Glyphs on a circle of radius r (the baseline for the top, the cap line for the bottom), centred on
    center_deg (0 = top, clockwise). Returns svg <path> elements."""
    F = font(spec)
    gl, w = layout(spec, text, size, track, adj)
    sc = size / F['upm']
    span = w / r
    cap = metrics(spec, size)['cap']
    parts = []
    for p in gl:
        mid = p['x'] + p['w'] / 2
        pen = SVGPathPen(F['gs'])
        if not bottom:
            ang = math.radians(center_deg) - span / 2 + mid / r
            F['gs'][p['g']].draw(TransformPen(pen, (sc, 0, 0, -sc, -p['w'] / 2, 0)))
            rot = math.degrees(ang)
        else:
            ang = math.radians(center_deg) + span / 2 - mid / r
            F['gs'][p['g']].draw(TransformPen(pen, (sc, 0, 0, -sc, -p['w'] / 2, cap)))
            rot = math.degrees(ang) + 180
        cx, cy = r * math.sin(ang), -r * math.cos(ang)
        parts.append(f'<path transform="translate({cx:.2f} {cy:.2f}) rotate({rot:.2f})" d="{pen.getCommands()}"/>')
    return ''.join(parts)

def arc_span(spec, text, size, r, track=0.0):
    _, w = layout(spec, text, size, track)
    return math.degrees(w / r)

# ---------- her own art ----------
_SF = json.load(open(os.path.join(HERE, '_sunflower.json')))
SF_CX, SF_CY, SF_W = 635.5, 460.5, 683.0   # head centre and width in the trace's units

def sunflower(cx, cy, size, sun=SUN2, ink=INK, face=True, stem=False, leaf=True, face_col=None, rot=0):
    """Ana's own sunflower, traced from her How We Grow mark (the same paths as the hero on /program/).
    size = width of the head."""
    s = size / SF_W
    fc = face_col or ink
    parts = []
    if stem:
        parts.append(f'<path d="{_SF["stem"]}" fill="{ink}"/>')
        if leaf:
            parts.append(f'<path d="{_SF["leaf_fill"]}" fill="{sun}"/><path d="{_SF["leaf_ink"]}" fill="{ink}" fill-rule="evenodd"/>')
    parts.append(f'<path d="{_SF["head_fill"]}" fill="{sun}"/><path d="{_SF["head_ink"]}" fill="{ink}" fill-rule="evenodd"/>')
    if face:
        parts.append(f'<path d="{_SF["eyes"]}" fill="{fc}"/><path d="{_SF["mouth"]}" fill="{fc}"/>')
    r = f' rotate({rot})' if rot else ''
    return f'<g transform="translate({cx:.2f} {cy:.2f}){r} scale({s:.5f}) translate({-SF_CX} {-SF_CY})">{"".join(parts)}</g>'

SIG_D = open(os.path.join(HERE, '_sig.txt')).read()
SIG_W, SIG_H = 1590.1, 246.3     # her signature "Ana Calin", traced from her ink (page pink)
def signature(x, y, height, col=PINK_INK):
    """Her signature with its top-left at x, y; height of the whole signature box."""
    s = height / SIG_H
    return f'<g transform="translate({x:.2f} {y:.2f}) scale({s:.5f}) translate(-3.7 -3.8)"><path d="{SIG_D}" fill="{col}" fill-rule="evenodd"/></g>', SIG_W * s

_HWG = json.load(open(os.path.join(HERE, '_hwg.json')))
def hwg(x, y, height, ink=INK, yel=SUN2, block=None):
    """Her How We Grow wordmark (traced from img/how-we-grow-wordmark.png). Returns (svg, width)."""
    s = height / _HWG['h']
    bx, by, bw, bh = _HWG['block']
    blk = block or ink
    body = (f'<path d="{_HWG["dark"]}" fill="{ink}" fill-rule="evenodd"/>'
            f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="{blk}"/>'
            f'<path d="{_HWG["yel"]}" fill="{yel}" fill-rule="evenodd"/>')
    return f'<g transform="translate({x:.2f} {y:.2f}) scale({s:.5f})">{body}</g>', _HWG['w'] * s

# ---------- svg helpers ----------
def svg(vb, body, w=None, h=None, title='The Exit Lab', defs=''):
    x0, y0, vw, vh = vb
    w = w or vw
    h = h or vh
    d = f'<defs>{defs}</defs>' if defs else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.2f} {y0:.2f} {vw:.2f} {vh:.2f}" '
            f'width="{w:.1f}" height="{h:.1f}" role="img" aria-label="{title}"><title>{title}</title>{d}{body}</svg>')

def pts(points):
    return ' '.join(f'{x:.2f} {y:.2f}' for x, y in points)

def poly_d(points, close=True):
    return 'M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in points) + (' Z' if close else '')

def smooth_d(points, close=True, t=0.5):
    """Catmull-Rom through points, as cubic beziers."""
    n = len(points)
    P = points
    d = f'M{P[0][0]:.2f} {P[0][1]:.2f}'
    rng = range(n) if close else range(n - 1)
    for i in rng:
        p0 = P[(i - 1) % n] if close or i > 0 else P[i]
        p1, p2 = P[i], P[(i + 1) % n]
        p3 = P[(i + 2) % n] if close or i + 2 < n else p2
        c1 = (p1[0] + (p2[0] - p0[0]) * t / 3, p1[1] + (p2[1] - p0[1]) * t / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * t / 3, p2[1] - (p3[1] - p1[1]) * t / 3)
        d += f' C{c1[0]:.2f} {c1[1]:.2f} {c2[0]:.2f} {c2[1]:.2f} {p2[0]:.2f} {p2[1]:.2f}'
    return d + (' Z' if close else '')

_uid = [0]
def uid(p='u'):
    _uid[0] += 1
    return f'{p}{_uid[0]}'

# ---------- hand-inked lines (her sunflower's line: weight that breathes, edges that are not machine-true) ----------
import random as _random

def _noise(seed, n=4, base=1.0):
    r = _random.Random(seed)
    comps = [(r.uniform(0.6, 1.0) / (k + 1), base * (k + 1) * r.uniform(0.8, 1.25), r.uniform(0, 6.283)) for k in range(n)]
    tot = sum(a for a, _, _ in comps)
    return lambda t: sum(a * math.sin(6.283 * f * t + p) for a, f, p in comps) / tot

def resample(points, step=0.5, closed=True):
    P = list(points) + ([points[0]] if closed else [])
    out = []
    for (x0, y0), (x1, y1) in zip(P, P[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        n = max(1, int(L / step))
        for k in range(n):
            t = k / n
            out.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t))
    if not closed:
        out.append(P[-1])
    return out

def _normals(P, closed):
    N = []
    n = len(P)
    for i in range(n):
        a = P[i - 1] if (closed or i > 0) else P[i]
        b = P[(i + 1) % n] if (closed or i < n - 1) else P[i]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        N.append((-dy / L, dx / L))
    return N

def _fmt(P):
    return 'M' + ' '.join(f'{x:.2f} {y:.2f}' for x, y in P) + 'Z'

def brush(points, w, seed=1, closed=True, wv=0.13, jit=0.07, step=0.45, taper=0.0, freq=1.7):
    """A filled ink line along points (a polyline). w = mean width (svg units)."""
    P = resample(points, step, closed)
    if not closed:
        pass
    n = len(P)
    N = _normals(P, closed)
    nw, nj = _noise(seed, base=freq), _noise(seed + 101, base=freq * 1.4)
    L = [0.0]
    for a, b in zip(P, P[1:]):
        L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    tot = L[-1] or 1
    outer, inner = [], []
    for i, ((x, y), (nx, ny)) in enumerate(zip(P, N)):
        t = L[i] / tot
        ww = w * (1 + wv * nw(t))
        if taper and not closed:
            e = min(t, 1 - t) / taper
            ww *= 0.55 + 0.45 * min(1, e)
        j = jit * nj(t) * w
        outer.append((x + nx * (ww / 2 + j), y + ny * (ww / 2 + j)))
        inner.append((x - nx * (ww / 2 - j), y - ny * (ww / 2 - j)))
    if closed:
        return _fmt(outer) + ' ' + _fmt(inner[::-1])
    # round caps
    def cap(c, nrm, r, flip):
        out = []
        a0 = math.atan2(nrm[1], nrm[0])
        for k in range(1, 8):
            a = a0 + (math.pi * k / 8) * (-1 if flip else 1)
            out.append((c[0] + r * math.cos(a), c[1] + r * math.sin(a)))
        return out
    d0 = (P[1][0] - P[0][0], P[1][1] - P[0][1])
    r_end = math.hypot(outer[-1][0] - inner[-1][0], outer[-1][1] - inner[-1][1]) / 2
    r_beg = math.hypot(outer[0][0] - inner[0][0], outer[0][1] - inner[0][1]) / 2
    c_end = ((outer[-1][0] + inner[-1][0]) / 2, (outer[-1][1] + inner[-1][1]) / 2)
    c_beg = ((outer[0][0] + inner[0][0]) / 2, (outer[0][1] + inner[0][1]) / 2)
    pts_ = outer + cap(c_end, N[-1], r_end, True) + inner[::-1] + cap(c_beg, (-N[0][0], -N[0][1]), r_beg, True)
    return _fmt(pts_)

def arch_pts(x0, x1, yb, ys, n=40, closed=True):
    r = (x1 - x0) / 2
    cx = (x0 + x1) / 2
    P = [(x0, yb), (x0, ys)]
    for k in range(1, n):
        a = math.pi - math.pi * k / n
        P.append((cx + r * math.cos(a), ys - r * math.sin(a)))
    P += [(x1, ys), (x1, yb)]
    return P

def rrect_pts(x, y, w, h, r, n=8):
    P = []
    for cx, cy, a0 in ((x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)):
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n)
            P.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return P

def circle_pts(cx, cy, r, a0=0, a1=360, n=90):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
