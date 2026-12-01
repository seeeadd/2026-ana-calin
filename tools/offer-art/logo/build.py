#!/usr/bin/env python3
"""Three logo options for The Exit Lab, drawn as vector SVG (text outlined from Ana's own font files).

    python3 tools/offer-art/logo/build.py      # writes option-*.svg and options.html here
    NODE_PATH=$HOME/AnaVideo/work/node_modules node tools/offer-art/logo/shoot.js   # options.png (2x)

Option 1  "the exit / lab"  sister wordmark to How We Grow (light line over a heavy block)
Option 2  the sunflower flask  her sunflower smiley growing out of a lab flask, serif wordmark
Option 3  the open-door seal  a round badge in the family of her Exit Number calculator logo
Nothing here is placed on a page.
"""
import math, os, re
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
OUT = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(ROOT, 'assets', 'fonts', 'g')
SUN, INK, ESP, CREAM, BLUE, PINK = '#FFD400', '#1A1412', '#2B1F12', '#FFF8EE', '#1B63A9', '#F72585'

# ---------- fonts: outline text with GPOS pair kerning ----------
_cache = {}
def font(name, wght=None):
    key = (name, wght)
    if key not in _cache:
        f = TTFont(os.path.join(FONTS, name))
        if wght is not None and 'fvar' in f:
            f = instantiateVariableFont(f, {'wght': wght})
        _cache[key] = (f, f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm, kern_pairs(f))
    return _cache[key]

def kern_pairs(f):
    pairs = {}
    if 'GPOS' not in f:
        return pairs
    gpos = f['GPOS'].table
    for lk in gpos.LookupList.Lookup:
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
                c1, c2 = st.ClassDef1.classDefs, st.ClassDef2.classDefs
                pairs.setdefault('__cls__', []).append((set(cov), c1, c2, st.Class1Record))
    return pairs

def kern(pairs, a, b):
    if (a, b) in pairs:
        return pairs[(a, b)]
    for cov, c1, c2, recs in pairs.get('__cls__', []):
        if a in cov:
            v = getattr(recs[c1.get(a, 0)].Class2Record[c2.get(b, 0)].Value1, 'XAdvance', 0) or 0
            if v:
                return v
    return 0

def run(fontspec, text, size, track=0.0):
    """glyph list [(glyphname, x_units)] and total advance in px for text at size; track in em."""
    f, gs, cmap, upm, pairs = font(*fontspec)
    out, x, prev = [], 0.0, None
    for ch in text:
        g = cmap.get(ord(ch))
        if g is None:
            continue
        if prev:
            x += kern(pairs, prev, g)
        out.append((g, x))
        x += gs[g].width + track * upm
        prev = g
    width = (x - track * upm) * size / upm
    return out, width

def text_path(fontspec, text, size, x, y, track=0.0, anchor='start'):
    f, gs, cmap, upm, _ = font(*fontspec)
    glyphs, w = run(fontspec, text, size, track)
    if anchor == 'middle':
        x -= w / 2
    elif anchor == 'end':
        x -= w
    sc = size / upm
    d = []
    for g, gx in glyphs:
        pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, x + gx * sc, y)))
        d.append(pen.getCommands())
    return ' '.join(d), w

def arc_text(fontspec, text, size, r, center_deg, track=0.0, bottom=False):
    """glyphs set on a circle of radius r (baseline), centred on center_deg (0 = top, clockwise)."""
    f, gs, cmap, upm, _ = font(*fontspec)
    glyphs, w = run(fontspec, text, size, track)
    sc = size / upm
    span = w / r  # radians
    parts = []
    for g, gx in glyphs:
        gw = gs[g].width * sc
        mid = gx * sc + gw / 2
        if not bottom:
            ang = math.radians(center_deg) - span / 2 + mid / r
            cx, cy = r * math.sin(ang), -r * math.cos(ang)
            rot = math.degrees(ang)
            pen = SVGPathPen(gs)
            gs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, -gw / 2, 0)))
            parts.append(f'<path transform="translate({cx:.2f} {cy:.2f}) rotate({rot:.2f})" d="{pen.getCommands()}"/>')
        else:
            ang = math.radians(center_deg) + span / 2 - mid / r
            cx, cy = r * math.sin(ang), -r * math.cos(ang)
            rot = math.degrees(ang) + 180
            pen = SVGPathPen(gs)
            gs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, -gw / 2, size * 0.72)))
            parts.append(f'<path transform="translate({cx:.2f} {cy:.2f}) rotate({rot:.2f})" d="{pen.getCommands()}"/>')
    return ''.join(parts)

SERIF = ('instrument-serif-normal-c008db.woff2', None)
def MAN(w): return ('manrope-normal-b222d8.woff2', w)

# Ana's sunflower smiley, exactly as on her pages (index.html symbol #sf, viewBox -60 -60 120 120)
_idx = open(os.path.join(ROOT, 'index.html')).read()
_i = _idx.find('<symbol id="sf"')
SF = _idx[_idx.find('>', _i) + 1:_idx.find('</symbol>', _i)].strip()
def sunflower(cx, cy, size):
    s = size / 120
    return f'<g transform="translate({cx} {cy}) scale({s:.4f})">{SF}</g>'

def svg(w, h, body, vb=None, title='The Exit Lab'):
    vb = vb or f'0 0 {w} {h}'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{body}</svg>')

files = {}

# ================= Option 1: sister wordmark =================
def o1_stack(on_dark=False):
    top_col = CREAM if on_dark else INK
    d1, w1 = text_path(MAN(380), 'the exit', 76, 0, 70, track=-0.01)
    d2, w2 = text_path(MAN(800), 'lab', 168, 26, 236, track=-0.045)
    bw = max(w1, w2 + 52) + 6
    body = (f'<path d="{d1}" fill="{top_col}"/>'
            f'<rect x="0" y="96" width="{bw:.1f}" height="170" rx="6" fill="{ESP if not on_dark else SUN}"/>'
            f'<path d="{d2}" fill="{SUN if not on_dark else ESP}"/>'
            + sunflower(bw - 4, 100, 64))
    return svg(int(bw + 36), 270, body, vb=f'0 0 {bw+36:.0f} 270', title='The Exit Lab, option 1')

def o1_line(h=34, on_dark=False):
    # one line for the header: "the exit" + the "lab" block, block height = h
    top_col = CREAM if on_dark else INK
    fs = h * 0.62
    d1, w1 = text_path(MAN(420), 'the exit', fs, 0, h * 0.73, track=-0.01)
    gap = h * 0.24
    d2, w2 = text_path(MAN(800), 'lab', fs * 1.12, w1 + gap + h * 0.22, h * 0.76, track=-0.035)
    bw = w2 + h * 0.44
    body = (f'<path d="{d1}" fill="{top_col}"/>'
            f'<rect x="{w1+gap:.2f}" y="0" width="{bw:.2f}" height="{h}" rx="{h*0.14:.2f}" fill="{ESP if not on_dark else SUN}"/>'
            f'<path d="{d2}" fill="{SUN if not on_dark else ESP}"/>')
    W = w1 + gap + bw
    return svg(round(W, 1), h, body, vb=f'0 0 {W:.2f} {h}', title='The Exit Lab, option 1')

def o1_icon(px=64):
    d2, w2 = text_path(MAN(800), 'lab', 31, 32, 42, track=-0.04, anchor='middle')
    body = f'<rect width="64" height="64" rx="14" fill="{ESP}"/><path d="{d2}" fill="{SUN}"/>'
    return svg(px, px, body, vb='0 0 64 64', title='The Exit Lab')

# ================= Option 2: the sunflower flask =================
FLASK = f'''
<g stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
  <path d="M41 46 L41 66 L15 107 Q 10 118 22 119 L 78 119 Q 90 118 85 107 L 59 66 L 59 46 Z" fill="#FFFFFF" stroke="none"/>
  <path d="M27 92 C 36 88, 44 95, 52 91 S 66 87, 73 91 L 84 108 Q 88 117 79 118 L 21 118 Q 12 117 16 108 Z" fill="{SUN}" stroke="none"/>
  <path d="M41 46 L41 66 L15 107 Q 10 118 22 119 L 78 119 Q 90 118 85 107 L 59 66 L 59 46" fill="none"/>
  <path d="M36 46 L64 46" />
  <path d="M27 92 C 36 88, 44 95, 52 91 S 66 87, 73 91" fill="none" stroke-width="3.6"/>
  <path d="M63 76 L69 76 M66.5 84 L72 84" stroke-width="3"/>
  <circle cx="38" cy="106" r="3.2" fill="none" stroke-width="2.6"/><circle cx="55" cy="101" r="2.3" fill="none" stroke-width="2.4"/><circle cx="47" cy="80" r="2.2" fill="none" stroke-width="2.4"/>
  <path d="M50 47 C 50 43, 49 41, 50 38" fill="none" stroke-width="4.4"/>
  <path d="M51 44 C 57 38, 66 38, 71 41 C 66 47, 58 48, 51 44 Z" fill="{INK}" stroke-width="2.2"/>
</g>'''
def o2_symbol(cx=0, cy=0, s=1.0):
    # flask 100 x 120 box, sunflower head above the neck
    return f'<g transform="translate({cx} {cy}) scale({s})">{FLASK}{sunflower(50, 12, 58)}</g>'

def o2_lockup(h=34, on_dark=False):
    col = CREAM if on_dark else INK
    s = h / 140  # symbol box is about 100 x 140 (-17 .. 121)
    sym_w = 100 * s
    fs = h * 0.8
    d, w = text_path(SERIF, 'The Exit Lab', fs, sym_w + h * 0.28, h * 0.79, track=-0.012)
    body = o2_symbol(0, 18 * s, s) + f'<path d="{d}" fill="{col}"/>'
    if on_dark:
        body = body.replace(f'stroke="{INK}"', f'stroke="{CREAM}"').replace(f'fill="{INK}" stroke-width="2.4"', f'fill="{CREAM}" stroke-width="2.4"')
    W = sym_w + h * 0.28 + w
    return svg(round(W, 1), h, body, vb=f'0 0 {W:.2f} {h}', title='The Exit Lab, option 2')

def o2_big(on_dark=False):
    col = CREAM if on_dark else INK
    d, w = text_path(SERIF, 'The Exit Lab', 120, 0, 0, track=-0.015, anchor='middle')
    body = o2_symbol(-90, -338, 1.8) + f'<g transform="translate(0 24)"><path d="{d}" fill="{col}"/></g>'
    if on_dark:
        body = body.replace(f'stroke="{INK}"', f'stroke="{CREAM}"').replace(f'fill="{INK}" stroke-width="2.4"', f'fill="{CREAM}" stroke-width="2.4"')
    W = max(w, 160) + 40
    return svg(round(W), 410, body, vb=f'{-W/2:.1f} -380 {W:.1f} 410', title='The Exit Lab, option 2')

def o2_icon(px=64):
    body = f'<circle cx="32" cy="32" r="32" fill="{SUN}"/>' + o2_symbol(10.5, 9.0, 0.43)
    return svg(px, px, body, vb='0 0 64 64', title='The Exit Lab')

# ================= Option 3: the open-door seal =================
def door(sc=1.0, simple=False):
    sw = 4.2 if not simple else 6
    return f'''<g transform="scale({sc})" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">
  <path d="M-27 40 L-27 -14 A27 27 0 0 1 27 -14 L27 40 Z" fill="{SUN}"/>
  <path d="M-27 22 L27 22 L27 40 L-27 40 Z" fill="{BLUE}" stroke="none" opacity=".9"/>
  <path d="M-27 22 L27 22" fill="none" stroke-width="{sw*0.7}"/>
  <path d="M-27 40 L-27 -14 A27 27 0 0 1 27 -14 L27 40 Z" fill="none"/>
  <path d="M-27 -12 L-45 -19 L-45 46 L-27 40 Z" fill="{BLUE}"/>
  <circle cx="-41" cy="16" r="2.6" fill="{CREAM}" stroke="none"/>
  <path d="M-50 40 L50 40" fill="none"/>
  <path d="M-6 6 L30 6 M20 -5 L31 6 L20 17" fill="none" stroke="{PINK}" stroke-width="{sw*1.35}"/>
</g>'''

def o3_badge(R=100):
    ring = arc_text(MAN(800), 'THE EXIT LAB', 19, 74, 0, track=0.16)
    ring_b = arc_text(MAN(800), 'HOW WE GROW', 13.5, 76, 180, track=0.2, bottom=True)
    body = (f'<circle r="{R}" fill="{SUN}" stroke="{INK}" stroke-width="4"/>'
            f'<circle r="64" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>'
            f'<g fill="{INK}">{ring}{ring_b}</g>'
            + sunflower(-82, 0, 22) + sunflower(82, 0, 22)
            + f'<g transform="translate(0 -4)">{door(0.98)}</g>')
    return body

def o3_big():
    return svg(260, 260, o3_badge(), vb='-110 -110 220 220', title='The Exit Lab, option 3')

def o3_lockup(h=34, on_dark=False):
    col = CREAM if on_dark else INK
    s = h / 210
    fs = h * 0.8
    d, w = text_path(SERIF, 'The Exit Lab', fs, h + h * 0.26, h * 0.79, track=-0.012)
    body = f'<g transform="translate({h/2} {h/2}) scale({s})">{o3_badge()}</g><path d="{d}" fill="{col}"/>'
    W = h + h * 0.26 + w
    return svg(round(W, 1), h, body, vb=f'0 0 {W:.2f} {h}', title='The Exit Lab, option 3')

def o3_icon(px=64):
    body = (f'<rect width="64" height="64" rx="14" fill="{SUN}"/>'
            f'<g transform="translate(34 30)">{door(0.58, simple=True)}</g>')
    return svg(px, px, body, vb='0 0 64 64', title='The Exit Lab')

files['option-1-wordmark.svg'] = o1_stack()
files['option-1-wordmark-dark.svg'] = o1_stack(True)
files['option-1-header.svg'] = o1_line(34)
files['option-1-favicon.svg'] = o1_icon()
files['option-2-logo.svg'] = o2_big()
files['option-2-logo-dark.svg'] = o2_big(True)
files['option-2-header.svg'] = o2_lockup(34)
files['option-2-favicon.svg'] = o2_icon()
files['option-3-seal.svg'] = o3_big()
files['option-3-header.svg'] = o3_lockup(34)
files['option-3-favicon.svg'] = o3_icon()
for n, s in files.items():
    open(os.path.join(OUT, n), 'w').write(s)
print('\n'.join(sorted(files)))
