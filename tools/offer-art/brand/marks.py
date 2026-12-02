"""The three Exit Lab logomarks, drawn as vector. Each function returns an SVG fragment and its box.

A  The Doorway     a Cycladic arched door, open toward you, the Aegean and the light through it
B  The Sunflower Flask   her own sunflower (head, stem and leaf, exactly her mark) planted in a lab flask
C  The Lab Block   a sister to her How We Grow wordmark: custom heavy "lab" knocked out of an espresso block

Palettes are dicts, so the same drawing gives the cream, espresso and one-colour versions.
"""
import math
from lib import *

# ---------------- palettes ----------------
def pal(kind, d):
    """kind: cream | dark | sun | mono (one colour, fg on bg) ; d = direction letter"""
    if kind == 'cream':
        p = dict(bg=CREAM, line=INK, text=INK, sky=SUN, sea=BLUE, disk='#FFF3C4', shade='#C9D9E7', leaf=BLUE,
                 panel=BLUE_D, knob=SUN, step=WHITE, pot=BLUE, flower=SUN2, glass='#EEF5FB', water=BLUE,
                 hi=WHITE, block=ESP, letters=SUN, sub=INK3, accent=BLUE, sig=PINK_INK, tittle=BLUE, bub=WHITE)
    elif kind == 'dark':
        p = dict(bg=ESP, line='#120C07', text=CREAM, sky=SUN, sea=BLUE, disk='#FFF3C4', shade='#1F3D5C', leaf=BLUE,
                 panel=BLUE_D, knob=SUN, step=CREAM, pot=BLUE, flower=SUN2, glass='#F3EBDD', water=BLUE,
                 hi=WHITE, block=SUN, letters=ESP, sub='#CDBBA2', accent=SUN, sig='#FF7AB8', tittle=SUN, bub=WHITE)
    elif kind == 'sun':
        p = dict(bg=SUN, line=INK, text=INK, sky=CREAM, sea=BLUE, disk=SUN, shade='#E9D9A8', leaf=BLUE,
                 panel=BLUE_D, knob=SUN, step=WHITE, pot=BLUE, flower=SUN2, glass='#FFFFFF', water=BLUE,
                 hi=WHITE, block=ESP, letters=SUN, sub=ESP3, accent=BLUE, sig=PINK_INK, tittle=BLUE, bub=WHITE)
    else:  # mono: fg / bg only
        fg, bg = d.get('fg', INK), d.get('bgc', CREAM)
        p = dict(bg=bg, line=fg, text=fg, sky=bg, sea=fg, disk=fg, shade=bg, leaf=fg, panel=bg, knob=bg,
                 step=bg, pot=fg, flower=bg, glass=bg, water=fg, hi=bg, block=fg, letters=bg, sub=fg, accent=fg,
                 sig=fg, tittle=fg, bub=bg, mono=True)
    return p

def mono(fg=INK, bg=CREAM):
    return pal('mono', dict(fg=fg, bgc=bg))

# =====================================================================================
# A · THE DOORWAY
# =====================================================================================
A_F = dict(x0=32.0, x1=68.0, yb=84.0, ys=38.0)          # the front opening (r = 18, top at y 20)
A_SHIFT = (-6.4, -3.4)                                    # back opening: we stand a little left and above
A_H = 58.0                                                # eye level for the leaf's perspective

def _arch_d(x0, x1, yb, ys, dx=0, dy=0):
    r = (x1 - x0) / 2
    return (f'M{x0+dx:.2f} {yb+dy:.2f} V{ys+dy:.2f} A{r:.2f} {r:.2f} 0 0 1 {x1+dx:.2f} {ys+dy:.2f} '
            f'V{yb+dy:.2f} Z')

def _leaf_pts(u_in=0.0, v_in=0.0, kx=0.47, p=0.0062):
    """Outline of the open door leaf, hinged on the left jamb and swung toward us (projected)."""
    x0, x1, yb, ys = A_F['x0'], A_F['x1'], A_F['yb'], A_F['ys']
    W = x1 - x0
    r = W / 2
    def P(u, v):  # u across the leaf from the hinge, v up from the floor
        s = 1 + p * u
        return (x0 - u * kx, A_H + ((yb - v) - A_H) * s)
    u0, u1 = u_in, W - u_in
    v0 = v_in
    vs = yb - ys
    out = [P(u0, v0), P(u0, vs)]
    n = 18
    rr = r - u_in
    for k in range(1, n):
        a = math.pi - math.pi * k / n
        u = r + rr * math.cos(a)
        v = vs + rr * math.sin(a)
        out.append(P(u, v))
    out += [P(u1, vs), P(u1, v0)]
    return out, P

def A_mark(pp, tier='mark', sw=3.5):
    """tier: 'scene' (with her potted sunflower), 'mark' (door, view, step). Box 0..100.
    Lines are hand-inked (lib.brush), the same breathing line as her sunflower."""
    x0, x1, yb, ys = A_F['x0'], A_F['x1'], A_F['yb'], A_F['ys']
    dx, dy = A_SHIFT
    cf, cb = uid('af'), uid('ab')
    front = _arch_d(x0, x1, yb, ys)
    back = _arch_d(x0, x1, yb, ys, dx, dy)
    hz = 61.0
    defs = (f'<clipPath id="{cf}"><path d="{front}"/></clipPath>'
            f'<clipPath id="{cb}"><path d="{back}"/></clipPath>')
    view = [f'<rect x="0" y="0" width="100" height="{hz}" fill="{pp["sky"]}"/>']
    if pp.get('mono'):
        # one colour: the sun as a disc resting on the horizon, the sea as engraved lines
        view.append(f'<circle cx="55.5" cy="{hz-1.6:.1f}" r="6.4" fill="{pp["line"]}"/>')
        view.append(f'<rect x="0" y="{hz-1.6:.1f}" width="100" height="3.2" fill="{pp["sky"]}"/>')
        for k, yy in enumerate((hz + 1.4, hz + 6.2, hz + 11.0, hz + 15.8, hz + 20.6)):
            view.append(f'<rect x="0" y="{yy:.1f}" width="100" height="{2.4 if k < 2 else 2.8}" fill="{pp["line"]}"/>')
    else:
        view.append(f'<circle cx="55.5" cy="{hz}" r="7.2" fill="{pp["disk"]}"/>')
        view.append(f'<rect x="0" y="{hz}" width="100" height="40" fill="{pp["sea"]}"/>')
        if tier == 'scene':
            view.append(f'<path d="M45 {hz+5:.1f} h6 M55 {hz+9:.1f} h8 M47.5 {hz+13.5:.1f} h4" stroke="{pp["disk"]}" stroke-width="1.3" '
                        f'stroke-linecap="round" opacity=".8"/>')
    body = [f'<g clip-path="url(#{cf})"><rect x="0" y="0" width="100" height="100" fill="{pp["shade"]}"/>'
            f'<g clip-path="url(#{cb})">{"".join(view)}</g></g>']
    # the inner edge of the reveal (the back opening): a fine line, the wall's thickness
    bp = arch_pts(x0 + dx, x1 + dx, yb + dy, ys + dy)
    body.append(f'<g clip-path="url(#{cf})"><path d="{brush(bp + [(x0 + dx, yb + dy)], sw*0.36, seed=7, wv=.2)}" fill="{pp["line"]}" '
                f'fill-rule="evenodd" opacity="{1 if pp.get("mono") else .6}"/></g>')
    # front opening outline
    fp = arch_pts(x0, x1, yb, ys)
    body.append(f'<path d="{brush(fp, sw, seed=11, closed=False, wv=.16)}" fill="{pp["line"]}"/>')
    # the whitewashed step
    st = rrect_pts(x0 - 7.5, yb - 0.4, x1 - x0 + 15, 6.4, 1.8)
    body.append(f'<path d="{poly_d(st)}" fill="{pp["step"]}"/>'
                f'<path d="{brush(st, sw*0.82, seed=3)}" fill="{pp["line"]}" fill-rule="evenodd"/>')
    # the leaf, open toward you
    L, P = _leaf_pts()
    body.append(f'<path d="{poly_d(_leaf_pts(0.9, 0.9)[0])}" fill="{pp["leaf"]}"/>')
    Li, _ = _leaf_pts(5.0, 6.0)
    body.append(f'<path d="{brush(Li, sw*0.42, seed=5, wv=.18)}" fill="{pp["panel"]}" fill-rule="evenodd"/>')
    a, b = P(5.0, 40.0), P(31.0, 40.0)
    body.append(f'<path d="{brush([a, b], sw*0.42, seed=6, closed=False)}" fill="{pp["panel"]}"/>')
    body.append(f'<path d="{brush(L, sw, seed=2, wv=.16)}" fill="{pp["line"]}" fill-rule="evenodd"/>')
    k = P(30.5, 25.0)
    body.append(f'<circle cx="{k[0]:.2f}" cy="{k[1]:.2f}" r="2.1" fill="{pp["knob"]}" stroke="{pp["line"]}" stroke-width="{sw*0.42:.2f}"/>')
    if tier == 'scene':
        body.append(_A_pot(pp, sw))
    return ''.join(body), defs

def _A_pot(pp, sw):
    # a Greek-blue pot by the door with her sunflower in it
    px, pb = 84.5, 90.0
    pot = [(px - 8, pb - 13), (px + 8, pb - 13), (px + 6, pb), (px - 6, pb)]
    rim = rrect_pts(px - 9.4, pb - 16.2, 18.8, 3.8, 1.0, 3)
    stem = [(px, pb - 15), (px + 0.5, pb - 22), (px - 0.4, pb - 29), (px - 0.4, pb - 36)]
    lf = (f'M{px+0.2:.1f} {pb-22:.1f} C {px+3:.1f} {pb-28:.1f}, {px+8:.1f} {pb-29:.1f}, {px+10:.1f} {pb-28.5:.1f} '
          f'C {px+8:.1f} {pb-24:.1f}, {px+4:.1f} {pb-21.5:.1f}, {px+0.2:.1f} {pb-22:.1f} Z')
    return (f'<path d="{brush(stem, sw*0.72, seed=21, closed=False, taper=.3)}" fill="{pp["line"]}"/>'
            f'<path d="{lf}" fill="{pp["flower"]}" stroke="{pp["line"]}" stroke-width="{sw*0.62:.2f}" stroke-linejoin="round"/>'
            + sunflower(px - 0.4, pb - 44, 19.5, sun=pp['flower'], ink=pp['line']) +
            f'<path d="{poly_d(pot)}" fill="{pp["pot"]}"/><path d="{brush(pot, sw*0.85, seed=22)}" fill="{pp["line"]}" fill-rule="evenodd"/>'
            f'<path d="{poly_d(rim)}" fill="{pp["pot"]}"/><path d="{brush(rim, sw*0.85, seed=23)}" fill="{pp["line"]}" fill-rule="evenodd"/>')

A_BOX = {'mark': (10.5, 13.0, 69.0, 84.0), 'scene': (10.5, 13.0, 86.0, 84.0)}   # x, y, w, h of the drawing

def A_icon(pp, tile, R=14):
    """App icon / favicon on a 64 grid: her espresso tile, the arch of light with the sea, the open blue door.
    Edges sit on a 4-unit grid so the 16 px cut lands on whole pixels. No outlines."""
    t = tile
    x0, x1, yb, ys = 25.0, 47.0, 50.0, 24.0
    r = (x1 - x0) / 2
    arch = f'M{x0} {yb} V{ys} A{r} {r} 0 0 1 {x1} {ys} V{yb} Z'
    back = f'M{x0-3} {yb-1.5} V{ys-1.5} A{r} {r} 0 0 1 {x1-3} {ys-1.5} V{yb-1.5} Z'
    c, c2 = uid('ai'), uid('aj')
    leaf = f'M{x0} {yb} V{ys} C {x0} {ys-8}, {x0-3.5} {ys-14}, {x0-7} {ys-14} C {x0-10} {ys-14}, {x0-12} {ys-9}, {x0-12} {ys-5} V{yb+5} Z'
    return (f'<rect width="64" height="64" rx="{R}" fill="{t["tile"]}"/>'
            f'<clipPath id="{c}"><path d="{arch}"/></clipPath><clipPath id="{c2}"><path d="{back}"/></clipPath>'
            f'<g clip-path="url(#{c})"><rect width="64" height="64" fill="{t.get("shade", "#9DBEDD")}"/>'
            f'<g clip-path="url(#{c2})"><rect x="0" y="0" width="64" height="38" fill="{t["sky"]}"/>'
            f'<circle cx="38" cy="38" r="4.6" fill="{t.get("disk", "#FFF3C4")}"/>'
            f'<rect x="0" y="38" width="64" height="26" fill="{t["sea"]}"/></g></g>'
            f'<rect x="{x0-4}" y="{yb}" width="{x1-x0+8}" height="4" rx="1" fill="{t["step"]}"/>'
            f'<path d="{leaf}" fill="{t["leaf"]}"/>')

# =====================================================================================
# B · THE SUNFLOWER FLASK
# =====================================================================================
def B_mark(pp, tier='tall', sw=3.0):
    """tier 'tall': her whole mark (head, stem, leaf) planted in a round flask (box 0..100 x 0..140).
    tier 'mark': the head sits in the flask's mouth, leaf peeking (box 0..100 x 0..112)."""
    if tier == 'tall':
        hx, hy, hs = 50.0, 27.0, 50.0
        lip_y, neck_b, R, cy = 71.0, 86.0, 24.0, 110.0
    else:
        hx, hy, hs = 50.0, 28.0, 54.0
        lip_y, neck_b, R, cy = 58.0, 70.0, 23.5, 92.0
    nx0, nx1 = 43.5, 56.5
    dyc = math.sqrt(R * R - (50 - nx0) ** 2)
    yj = cy - dyc
    wl = cy - 2.0  # water line
    cid = uid('bf')
    flask = (f'M{nx0} {lip_y+3} V{yj:.2f} A{R} {R} 0 1 0 {nx1} {yj:.2f} V{lip_y+3}')
    body_clip = f'<clipPath id="{cid}"><path d="{flask} Z"/></clipPath>'
    wave = (f'M{50-R-2} {wl:.2f} C {50-R/2:.2f} {wl-3:.2f}, {50-R/6:.2f} {wl+3:.2f}, 50 {wl:.2f} '
            f'S {50+R/1.6:.2f} {wl-3:.2f}, {50+R+2} {wl:.2f} V{cy+R+4} H{50-R-2} Z')
    parts = []
    # glass body (behind the stem)
    parts.append(f'<path d="{flask} Z" fill="{pp["glass"]}"/>')
    # stem inside the glass, with the water bending it (refraction)
    sx = 47.6 if tier == 'tall' else 49.2
    stem_top = 79.0 if tier == 'tall' else (lip_y - 2)
    parts.append(f'<g clip-path="url(#{cid})">'
                 f'<path d="M{sx:.2f} {stem_top-2:.2f} C {sx-0.4:.2f} {stem_top+8:.2f}, {sx+0.4:.2f} {wl-6:.2f}, {sx:.2f} {wl:.2f}" '
                 f'fill="none" stroke="{pp["line"]}" stroke-width="{sw*0.9:.2f}" stroke-linecap="round"/>'
                 f'<path d="{wave}" fill="{pp["water"]}"/>'
                 f'<path d="M{sx+2.6:.2f} {wl+0.5:.2f} C {sx+2.4:.2f} {wl+7:.2f}, {sx+1.6:.2f} {wl+13:.2f}, {sx+0.6:.2f} {wl+17:.2f}" '
                 f'fill="none" stroke="{pp["line"]}" stroke-width="{sw*0.9:.2f}" stroke-linecap="round" opacity="{0.55 if not pp.get("mono") else 1}"/>'
                 + (f'<circle cx="{50+R*0.38:.2f}" cy="{wl+9:.2f}" r="2.2" fill="none" stroke="{pp["bub"]}" stroke-width="1.3"/>'
                    f'<circle cx="{50+R*0.12:.2f}" cy="{wl+15:.2f}" r="1.4" fill="none" stroke="{pp["bub"]}" stroke-width="1.1"/>'
                    f'<circle cx="{50-R*0.45:.2f}" cy="{wl+6:.2f}" r="1.2" fill="none" stroke="{pp["bub"]}" stroke-width="1"/>')
                 + '</g>')
    # glass highlight (white gouache)
    if not pp.get('mono'):
        a0, a1 = math.radians(205), math.radians(245)
        rr = R - 5.5
        p0 = (50 + rr * math.cos(a0) * -1 * -1, 0)
        hx0, hy0 = 50 - rr * math.sin(math.radians(60)), cy - rr * math.cos(math.radians(60))
        hx1, hy1 = 50 - rr * math.sin(math.radians(28)), cy - rr * math.cos(math.radians(28))
        parts.append(f'<path d="M{hx0:.2f} {hy0:.2f} A{rr} {rr} 0 0 1 {hx1:.2f} {hy1:.2f}" fill="none" stroke="{pp["hi"]}" '
                     f'stroke-width="2.6" stroke-linecap="round" opacity=".95"/>')
        parts.append(f'<path d="M{nx0+3:.2f} {lip_y+6:.2f} V{yj-1:.2f}" stroke="{pp["hi"]}" stroke-width="1.8" stroke-linecap="round" opacity=".9"/>')
    # flask outline and lip
    a0 = math.degrees(math.atan2(yj - cy, nx1 - 50))
    a1 = math.degrees(math.atan2(yj - cy, nx0 - 50)) + 360
    fl = [(nx1, lip_y + 3)] + circle_pts(50, cy, R, a0, a1, 120) + [(nx0, lip_y + 3)]
    parts.append(f'<path d="{brush(fl, sw, seed=31, closed=False, wv=.16)}" fill="{pp["line"]}"/>')
    lip = rrect_pts(nx0 - 3.4, lip_y, nx1 - nx0 + 6.8, 4.8, 2.2, 5)
    parts.append(f'<path d="{poly_d(lip)}" fill="{pp["glass"]}"/><path d="{brush(lip, sw*0.92, seed=32)}" fill="{pp["line"]}" fill-rule="evenodd"/>')
    # the sunflower, her own mark
    if tier == 'tall':
        parts.append(sunflower(hx, hy, hs, sun=pp['flower'], ink=pp['line'], stem=True, leaf=True))
    else:
        # a short stem into the mouth and her leaf peeking out over the lip
        parts.insert(0, f'<path d="M49.5 {hy+20:.2f} C 49.8 {hy+26:.2f}, 49.2 {lip_y-4:.2f}, 49.2 {lip_y+2:.2f}" fill="none" '
                        f'stroke="{pp["line"]}" stroke-width="{sw*0.95:.2f}" stroke-linecap="round"/>')
        parts.append(sunflower(hx, hy, hs, sun=pp['flower'], ink=pp['line']))
    return ''.join(parts), body_clip

B_BOX = {'tall': (24.0, 1.0, 52.0, 135.5), 'mark': (21.5, 0.5, 57.0, 117.5)}

def B_icon(pp, tile, R=14):
    """64 grid: her sunflower head resting in the mouth of a small flask of blue water, on Greek blue."""
    t = tile
    cy, Rb = 48.5, 12.0
    nx0, nx1 = 28.6, 35.4
    dyc = math.sqrt(Rb * Rb - (32 - nx0) ** 2)
    flask = f'M{nx0} 33 V{cy-dyc:.2f} A{Rb} {Rb} 0 1 0 {nx1} {cy-dyc:.2f} V33 Z'
    c = uid('bi')
    return (f'<rect width="64" height="64" rx="{R}" fill="{t["tile"]}"/>'
            f'<path d="{flask}" fill="{t["glass"]}"/>'
            f'<clipPath id="{c}"><path d="{flask}"/></clipPath>'
            f'<g clip-path="url(#{c})"><rect x="0" y="{cy+1.5}" width="64" height="30" fill="{t["water"]}"/></g>'
            f'<path d="{flask}" fill="none" stroke="{t["line"]}" stroke-width="2.6" stroke-linejoin="round"/>'
            + sunflower(32, 20.5, 35, sun=t['flower'], ink=t['line'], face=t.get('face', True)))

# =====================================================================================
# C · THE LAB BLOCK  (custom letters; units: x-height 110, ascender 152)
# =====================================================================================
C_X, C_A, C_S = 110.0, 152.0, 33.0      # x-height, ascender, stem
C_W = 92.0                               # bowl letter width
C_GAP = 11.0

def _rrect(x, y, w, h, rtl, rtr, rbr, rbl):
    return (f'M{x+rtl:.2f} {y:.2f} H{x+w-rtr:.2f} Q{x+w:.2f} {y:.2f} {x+w:.2f} {y+rtr:.2f} V{y+h-rbr:.2f} '
            f'Q{x+w:.2f} {y+h:.2f} {x+w-rbr:.2f} {y+h:.2f} H{x+rbl:.2f} Q{x:.2f} {y+h:.2f} {x:.2f} {y+h-rbl:.2f} '
            f'V{y+rtl:.2f} Q{x:.2f} {y:.2f} {x+rtl:.2f} {y:.2f} Z')

def _counter(x, y, w, h, door=True):
    """a counter shaped like a Greek doorway: a round arch on top, a flat sill at the bottom"""
    r = w / 2
    rb = 2.0 if door else r
    return (f'M{x+w:.2f} {y+h-rb:.2f} V{y+r:.2f} A{r:.2f} {r:.2f} 0 0 0 {x:.2f} {y+r:.2f} V{y+h-rb:.2f} '
            f'Q{x:.2f} {y+h:.2f} {x+rb:.2f} {y+h:.2f} H{x+w-rb:.2f} Q{x+w:.2f} {y+h:.2f} {x+w:.2f} {y+h-rb:.2f} Z')

def C_lab(door=True):
    """'lab' as one evenodd path, baseline at y 0, x from 0. Returns d, width."""
    S, X, A, W, G = C_S, C_X, C_A, C_W, C_GAP
    bt = 27.0          # bowl thickness top and bottom
    rr = 2.5           # the small corner rounding everywhere
    ro = 40.0          # the round side of a bowl
    d = []
    x = 0.0
    d.append(_rrect(x, -A, S, A, rr, rr, rr, rr))                     # l
    x += S + G
    # a (single storey): bowl on the left, stem on the right
    d.append(_rrect(x, -X, W, X, ro, rr, rr, ro))
    cw = W - S - 30.0
    d.append(_counter(x + 30.0, -X + bt, cw, X - 2 * bt, door))
    x += W + G
    # b: stem on the left with the ascender, bowl on the right
    d.append(_rrect(x, -A, S, A, rr, rr, rr, rr))
    d.append(_rrect(x, -X, W, X, rr, ro, ro, rr))
    d.append(_counter(x + S, -X + bt, cw, X - 2 * bt, door))
    x += W
    return ' '.join(d), x

def C_block(pp, pad_b=34.0, door=True):
    """the block with 'lab' flush to its top, left and right edges, like 'grow' in How We Grow.
    On her dark (letters the colour of the ground) the letters sit inset, so the l never melts into the page.
    Returns body, (w, h) with the block's top-left at 0,0."""
    d, w = C_lab(door)
    m = w * 0.075 if pp.get('letters') == pp.get('bg') else 0.0
    W, h = w + 2 * m, C_A + pad_b + m
    if pp.get('mono'):   # one colour: the letters are cut out of the block, so paper or kraft shows through
        k = uid('ck')
        return (f'<mask id="{k}" maskUnits="userSpaceOnUse" x="0" y="0" width="{W:.2f}" height="{h:.2f}">'
                f'<rect width="{W:.2f}" height="{h:.2f}" fill="#fff"/>'
                f'<path transform="translate({m:.2f} {C_A + m:.2f})" d="{d}" fill="#000"/></mask>'
                f'<rect x="0" y="0" width="{W:.2f}" height="{h:.2f}" fill="{pp["block"]}" mask="url(#{k})"/>'), (W, h)
    return (f'<rect x="0" y="0" width="{W:.2f}" height="{h:.2f}" fill="{pp["block"]}"/>'
            f'<path transform="translate({m:.2f} {C_A + m:.2f})" d="{d}" fill="{pp["letters"]}"/>'), (W, h)

def C_icon(pp, tile, R=14):
    d, w = C_lab()
    s = 46.0 / w
    hh = C_A * s
    y = 32 + hh / 2 - 1
    return (f'<rect width="64" height="64" rx="{R}" fill="{tile["tile"]}"/>'
            f'<path transform="translate({32 - w*s/2:.2f} {y:.2f}) scale({s:.4f})" d="{d}" fill="{tile["letters"]}"/>')
