"""Round 2 (Dec 2): the sunflower flask is the mark; the Cycladic doorway comes in only as a secondary voice.

Sean: "Is there a way to combine the Exit Lab flask and the doorway? That's really cute. Maybe the main thing will be the
flask. Maybe there are logo variations where the door is present, but I want it to be more focused on the flask."

PRIMARY   the flask with her traced sunflower, refined (graduation marks, a meniscus on the water)
V1        Through the door: the flask stands on the step of an open arched door, the sea and the sun behind it
V2        The view inside: the flask's glass holds her view (pale sky, the sun setting into the water) and the
          glass reflects an arched door instead of a plain highlight. Same silhouette as the primary.
V3        On the sill: the flask on a whitewashed sill in front, the open blue door small in the wall behind
V4        The arch seal: a seal shaped like a Cycladic doorway, the flask standing inside it

Rule that keeps the flask first: the flask always carries the full ink line and the strongest colour; the door is drawn
with a thinner line, lighter blues and sits behind it. Every function returns (body, box, defs).
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from system import *        # round-1 library: lib, marks, system (unchanged)
import system as S1

SKY2 = '#FFF0C2'           # pale afternoon sky, so her yellow sunflower never sits on yellow
SEA2 = '#3F7FC0'           # the sea behind, a little lighter than the water in the flask
LEAF2 = '#2F72B5'          # the door behind, Greek blue, a touch lighter than the flask's water

def P(kind):
    """palettes for round 2 (adds the door's background colours to round 1's)"""
    if kind == 'cream':
        p = dict(pal('cream', {}), sky2=SKY2, sea2=SEA2, leaf2=LEAF2, wall=WHITE, shade2='#D3E0EC', panel2='#25609E',
                 tick=INK, men='#6FA3D6', view_sky='#FFF2C9', sun2=SUN)
    elif kind == 'dark':
        p = dict(pal('dark', {}), sky2=SKY2, sea2=SEA2, leaf2=LEAF2, wall=CREAM, shade2='#1F3D5C', panel2='#25609E',
                 tick='#120C07', men='#6FA3D6', view_sky='#FFF2C9', sun2=SUN)
    elif kind == 'sun':
        p = dict(pal('sun', {}), sky2='#FFFBEA', sea2=SEA2, leaf2=LEAF2, wall=WHITE, shade2='#E9D9A8', panel2='#25609E',
                 tick=INK, men='#6FA3D6', view_sky='#FFF9E3', sun2=SUN)
    else:
        raise ValueError(kind)
    return p

def M(fg=INK, bg=CREAM):
    p = mono(fg, bg)
    p.update(sky2=bg, sea2=fg, leaf2=fg, wall=bg, shade2=bg, panel2=bg, tick=fg, men=bg, view_sky=bg, sun2=fg)
    return p

# =====================================================================================
# THE FLASK (primary), refined
# =====================================================================================
FBOX = {'tall': (24.0, 1.0, 52.0, 135.5), 'mark': (21.5, 0.5, 57.0, 117.5)}

def flask(pp, tier='tall', view=False, reflect=False, sw=3.0):
    """her sunflower in the round flask. view: the glass holds her sky and the sun setting into the water.
    reflect: the glass reflects an arched door (instead of the plain gouache arc)."""
    mono_ = pp.get('mono')
    if tier == 'tall':
        hx, hy, hs = 50.0, 27.0, 50.0
        lip_y, R, cy = 71.0, 24.0, 110.0
    else:
        hx, hy, hs = 50.0, 28.0, 54.0
        lip_y, R, cy = 58.0, 23.5, 92.0
    nx0, nx1 = 43.5, 56.5
    dyc = math.sqrt(R * R - (50 - nx0) ** 2)
    yj = cy - dyc
    wl = cy - 2.0
    cid = uid('ff')
    fpath = f'M{nx0} {lip_y+3} V{yj:.2f} A{R} {R} 0 1 0 {nx1} {yj:.2f} V{lip_y+3}'
    defs = f'<clipPath id="{cid}"><path d="{fpath} Z"/></clipPath>'
    wave = (f'M{50-R-2} {wl:.2f} C {50-R/2:.2f} {wl-3:.2f}, {50-R/6:.2f} {wl+3:.2f}, 50 {wl:.2f} '
            f'S {50+R/1.6:.2f} {wl-3:.2f}, {50+R+2} {wl:.2f} V{cy+R+4} H{50-R-2} Z')
    wave_top = (f'M{50-R-2} {wl:.2f} C {50-R/2:.2f} {wl-3:.2f}, {50-R/6:.2f} {wl+3:.2f}, 50 {wl:.2f} '
                f'S {50+R/1.6:.2f} {wl-3:.2f}, {50+R+2} {wl:.2f}')
    parts = [f'<path d="{fpath} Z" fill="{pp["view_sky"] if (view and not mono_) else pp["glass"]}"/>']
    sx = 47.6 if tier == 'tall' else 49.2
    stem_top = 79.0 if tier == 'tall' else (lip_y - 2)
    inner = []
    if view and not mono_:
        # the sun setting into the water, inside the glass
        inner.append(f'<circle cx="{50+R*0.34:.2f}" cy="{wl+1:.2f}" r="{R*0.27:.2f}" fill="{pp["sun2"]}"/>')
    inner.append(f'<path d="M{sx:.2f} {stem_top-2:.2f} C {sx-0.4:.2f} {stem_top+8:.2f}, {sx+0.4:.2f} {wl-6:.2f}, {sx:.2f} {wl:.2f}" '
                 f'fill="none" stroke="{pp["line"]}" stroke-width="{sw*0.9:.2f}" stroke-linecap="round"/>')
    inner.append(f'<path d="{wave}" fill="{pp["water"]}"/>')
    if not mono_:
        inner.append(f'<path d="{wave_top}" fill="none" stroke="{pp["men"]}" stroke-width="1.5" transform="translate(0 1.6)" opacity=".9"/>')
        if view:
            # the sun's road on the water
            inner.append(f'<path d="M{50+R*0.2:.2f} {wl+5:.2f} h{R*0.28:.2f} M{50+R*0.25:.2f} {wl+8.5:.2f} h{R*0.18:.2f}" '
                         f'stroke="{pp["sun2"]}" stroke-width="1.4" stroke-linecap="round" opacity=".85"/>')
    inner.append(f'<path d="M{sx+2.6:.2f} {wl+0.5:.2f} C {sx+2.4:.2f} {wl+7:.2f}, {sx+1.6:.2f} {wl+13:.2f}, {sx+0.6:.2f} {wl+17:.2f}" '
                 f'fill="none" stroke="{pp["line"]}" stroke-width="{sw*0.9:.2f}" stroke-linecap="round" opacity="{0.55 if not mono_ else 1}"/>')
    inner.append(f'<circle cx="{50+R*0.38:.2f}" cy="{wl+9:.2f}" r="2.2" fill="none" stroke="{pp["bub"]}" stroke-width="1.3"/>'
                 f'<circle cx="{50+R*0.12:.2f}" cy="{wl+15:.2f}" r="1.4" fill="none" stroke="{pp["bub"]}" stroke-width="1.1"/>'
                 f'<circle cx="{50-R*0.45:.2f}" cy="{wl+6:.2f}" r="1.2" fill="none" stroke="{pp["bub"]}" stroke-width="1"/>')
    parts.append(f'<g clip-path="url(#{cid})">{"".join(inner)}</g>')
    # graduation marks on the glass: the one detail that says "lab", not "vase"
    tk = []
    for k, (dy, L) in enumerate(((-15.0, 5.2), (-10.0, 3.2), (-5.0, 5.2))):
        y = cy + dy
        xr = 50 + math.sqrt(max(0, R * R - dy * dy)) - 4.2
        tk.append(brush([(xr - L, y), (xr, y)], sw * 0.42, seed=60 + k, closed=False))
    parts.append(f'<path d="{" ".join(tk)}" fill="{pp["tick"]}" opacity="{1 if mono_ else .85}"/>')
    # the light on the glass
    if not mono_:
        if reflect:
            # an arched door reflected in the glass, upper left: the exit, seen from inside the lab
            ax, ay, aw, ah = 50 - R * 0.62, cy - R * 0.66, R * 0.30, R * 0.50
            r_ = aw / 2
            door = (f'M{ax:.2f} {ay+ah:.2f} V{ay+r_:.2f} A{r_:.2f} {r_:.2f} 0 0 1 {ax+aw:.2f} {ay+r_:.2f} V{ay+ah:.2f} Z')
            parts.append(f'<g transform="rotate(-14 {ax+aw/2:.2f} {ay+ah/2:.2f})">'
                         f'<path d="{door}" fill="{pp["hi"]}" opacity=".92"/>'
                         f'<path d="M{ax+aw/2:.2f} {ay+r_*0.55:.2f} V{ay+ah-0.6:.2f} M{ax+0.6:.2f} {ay+ah*0.58:.2f} H{ax+aw-0.6:.2f}" '
                         f'stroke="{pp["view_sky"] if view else pp["glass"]}" stroke-width="1.05"/></g>')
        else:
            rr = R - 5.5
            hx0, hy0 = 50 - rr * math.sin(math.radians(60)), cy - rr * math.cos(math.radians(60))
            hx1, hy1 = 50 - rr * math.sin(math.radians(28)), cy - rr * math.cos(math.radians(28))
            parts.append(f'<path d="M{hx0:.2f} {hy0:.2f} A{rr} {rr} 0 0 1 {hx1:.2f} {hy1:.2f}" fill="none" stroke="{pp["hi"]}" '
                         f'stroke-width="2.6" stroke-linecap="round" opacity=".95"/>')
        parts.append(f'<path d="M{nx0+3:.2f} {lip_y+6:.2f} V{yj-1:.2f}" stroke="{pp["hi"]}" stroke-width="1.8" stroke-linecap="round" opacity=".9"/>')
    a0 = math.degrees(math.atan2(yj - cy, nx1 - 50))
    a1 = math.degrees(math.atan2(yj - cy, nx0 - 50)) + 360
    fl = [(nx1, lip_y + 3)] + circle_pts(50, cy, R, a0, a1, 120) + [(nx0, lip_y + 3)]
    parts.append(f'<path d="{brush(fl, sw, seed=31, closed=False, wv=.16)}" fill="{pp["line"]}"/>')
    lip = rrect_pts(nx0 - 3.4, lip_y, nx1 - nx0 + 6.8, 4.8, 2.2, 5)
    parts.append(f'<path d="{poly_d(lip)}" fill="{pp["glass"]}"/><path d="{brush(lip, sw*0.92, seed=32)}" fill="{pp["line"]}" fill-rule="evenodd"/>')
    if tier == 'tall':
        parts.append(sunflower(hx, hy, hs, sun=pp['flower'], ink=pp['line'], stem=True, leaf=True))
    else:
        parts.insert(0, f'<path d="M49.5 {hy+20:.2f} C 49.8 {hy+26:.2f}, 49.2 {lip_y-4:.2f}, 49.2 {lip_y+2:.2f}" fill="none" '
                        f'stroke="{pp["line"]}" stroke-width="{sw*0.95:.2f}" stroke-linecap="round"/>')
        parts.append(sunflower(hx, hy, hs, sun=pp['flower'], ink=pp['line']))
    return ''.join(parts), FBOX[tier], defs

def primary(pp, tier='tall'):
    return flask(pp, tier)

def V2_view(pp, tier='tall'):
    return flask(pp, tier, view=True, reflect=True)

# =====================================================================================
# the doorway, drawn as the background voice (thinner line, lighter blues)
# =====================================================================================
def leaf_pts(x0, x1, yb, ys, H, kx=0.47, p=0.0062, u_in=0.0, v_in=0.0, side='left'):
    W = x1 - x0
    r = W / 2
    def Pt(u, v):
        s = 1 + p * u
        x = (x0 - u * kx) if side == 'left' else (x1 + u * kx)
        return (x, H + ((yb - v) - H) * s)
    vs = yb - ys
    out = [Pt(u_in, v_in), Pt(u_in, vs)]
    rr = r - u_in
    n = 18
    for k in range(1, n):
        a = math.pi - math.pi * k / n
        out.append(Pt(r + rr * math.cos(a), vs + rr * math.sin(a)))
    out += [Pt(W - u_in, vs), Pt(W - u_in, v_in)]
    return out, Pt

def doorway(pp, x0, x1, yb, ys, sw, hz, sun=None, shift=(-5.0, -2.6), side='left', step=True, leaf=True,
            kx=0.47, sea=None, sky=None, seed=70, persp=0.22):
    """an open Cycladic door: arch, wall depth, the view, the open leaf, the step. Returns body, defs."""
    mono_ = pp.get('mono')
    dx, dy = shift
    r = (x1 - x0) / 2
    front = f'M{x0:.2f} {yb:.2f} V{ys:.2f} A{r:.2f} {r:.2f} 0 0 1 {x1:.2f} {ys:.2f} V{yb:.2f} Z'
    back = f'M{x0+dx:.2f} {yb+dy:.2f} V{ys+dy:.2f} A{r:.2f} {r:.2f} 0 0 1 {x1+dx:.2f} {ys+dy:.2f} V{yb+dy:.2f} Z'
    cf, cb = uid('df'), uid('db')
    defs = f'<clipPath id="{cf}"><path d="{front}"/></clipPath><clipPath id="{cb}"><path d="{back}"/></clipPath>'
    view = [f'<rect x="-50" y="-50" width="400" height="{hz+50:.2f}" fill="{sky or pp["sky2"]}"/>']
    if mono_:
        if sun:
            view.append(f'<circle cx="{sun[0]:.2f}" cy="{hz-1.4:.2f}" r="{sun[1]:.2f}" fill="{pp["line"]}"/>'
                        f'<rect x="-50" y="{hz-1.4:.2f}" width="400" height="2.6" fill="{pp["sky2"]}"/>')
        for k in range(7):
            view.append(f'<rect x="-50" y="{hz+1.2+k*4.4:.2f}" width="400" height="2.2" fill="{pp["line"]}"/>')
    else:
        if sun:
            view.append(f'<circle cx="{sun[0]:.2f}" cy="{hz:.2f}" r="{sun[1]:.2f}" fill="{pp["sun2"]}"/>')
        view.append(f'<rect x="-50" y="{hz:.2f}" width="400" height="200" fill="{sea or pp["sea2"]}"/>')
        if sun:
            view.append(f'<path d="M{sun[0]-sun[1]*0.9:.2f} {hz+3.5:.2f} h{sun[1]*1.3:.2f} M{sun[0]-sun[1]*0.4:.2f} {hz+7:.2f} h{sun[1]*0.9:.2f}" '
                        f'stroke="{pp["sun2"]}" stroke-width="1.3" stroke-linecap="round" opacity=".8"/>')
    body = [f'<g clip-path="url(#{cf})"><rect x="-50" y="-50" width="400" height="400" fill="{pp["shade2"]}"/>'
            f'<g clip-path="url(#{cb})">{"".join(view)}</g></g>']
    bp = arch_pts(x0 + dx, x1 + dx, yb + dy, ys + dy)
    body.append(f'<g clip-path="url(#{cf})"><path d="{brush(bp + [(x0 + dx, yb + dy)], sw*0.36, seed=seed+1, wv=.2)}" '
                f'fill="{pp["line"]}" fill-rule="evenodd" opacity="{1 if mono_ else .5}"/></g>')
    fp = arch_pts(x0, x1, yb, ys)
    body.append(f'<path d="{brush(fp, sw, seed=seed+2, closed=False, wv=.16)}" fill="{pp["line"]}"/>')
    if step:
        st = rrect_pts(x0 - 0.2 * r, yb - 0.4, x1 - x0 + 0.4 * r, 0.16 * r + 2.6, 1.6)
        body.append(f'<path d="{poly_d(st)}" fill="{pp["wall"]}"/><path d="{brush(st, sw*0.85, seed=seed+3)}" fill="{pp["line"]}" fill-rule="evenodd"/>')
    if leaf:
        H = ys + (yb - ys) * 0.45
        pp_ = persp / (x1 - x0)
        L, Pt = leaf_pts(x0, x1, yb, ys, H, kx=kx, p=pp_, side=side)
        Lf, _ = leaf_pts(x0, x1, yb, ys, H, kx=kx, p=pp_, side=side, u_in=0.8, v_in=0.8)
        body.append(f'<path d="{poly_d(Lf)}" fill="{pp["leaf2"]}"/>')
        Li, _ = leaf_pts(x0, x1, yb, ys, H, kx=kx, p=pp_, side=side, u_in=0.14 * r, v_in=0.16 * r)
        body.append(f'<path d="{brush(Li, sw*0.42, seed=seed+4, wv=.18)}" fill="{pp["panel2"]}" fill-rule="evenodd"/>')
        body.append(f'<path d="{brush(L, sw, seed=seed+5, wv=.16)}" fill="{pp["line"]}" fill-rule="evenodd"/>')
        k = Pt(2 * r * 0.85, (yb - ys) * 0.55)
        body.append(f'<circle cx="{k[0]:.2f}" cy="{k[1]:.2f}" r="{r*0.07:.2f}" fill="{pp["knob"]}" stroke="{pp["line"]}" stroke-width="{sw*0.4:.2f}"/>')
    return ''.join(body), defs

def place_item(item, x, y, h=None, w=None):
    body, box, defs = item
    g, size = place(body, box, x, y, h=h, w=w)
    return g, size, defs

# =====================================================================================
# V1 · THROUGH THE DOOR: the flask stands on the step of the open arched door
# =====================================================================================
def V1_door(pp):
    """the flask on the step of an open arched door: the arch frames it, the leaf is open to the left, behind"""
    x0, x1, yb, ys = 31.0, 89.0, 128.0, 49.0       # arch 58 wide, its top at y 20
    fb, fbox, fdefs = flask(pp, 'tall')
    fh = 104.0
    s = fh / fbox[3]
    fw = fbox[2] * s
    sw_flask = 3.0 * s
    door, ddefs = doorway(pp, x0, x1, yb, ys, sw_flask * 0.62, hz=97.0, sun=(77.0, 6.8), shift=(-5.0, -2.6),
                          kx=0.2, persp=0.06)
    g, _ = place(fb, fbox, 60 - fw / 2, yb + 2.2 - fh, h=fh)
    return door + g, (8.0, 12.0, 98.0, 124.0), ddefs + fdefs

# =====================================================================================
# V3 · ON THE SILL: the flask in front, the open blue door small in the whitewashed wall behind
# =====================================================================================
def V3_sill(pp):
    mono_ = pp.get('mono')
    fb, fbox, fdefs = flask(pp, 'tall')
    fh = 112.0
    s = fh / fbox[3]
    fw = fbox[2] * s
    sw_flask = 3.0 * s
    # the door behind, smaller and to the right: the flask is closer, so it is the bigger thing
    door, ddefs = doorway(pp, 74.0, 112.0, 106.0, 66.0, sw_flask * 0.55, hz=91.0, sun=(102.0, 4.6), shift=(-3.6, -1.8),
                          side='right', step=False, kx=0.30, seed=90)
    sill = rrect_pts(4.0, 106.0, 118.0, 9.0, 2.4)
    sill_d = (f'<path d="{poly_d(sill)}" fill="{pp["wall"]}"/>'
              f'<path d="{brush(sill, sw_flask*0.8, seed=95)}" fill="{pp["line"]}" fill-rule="evenodd"/>')
    shadow = '' if mono_ else f'<ellipse cx="44" cy="107.2" rx="15" ry="1.8" fill="{INK}" opacity=".16"/>'
    g, _ = place(fb, fbox, 44 - fw / 2, 107.5 - fh, h=fh)
    return door + sill_d + shadow + g, (2.0, -4.0, 122.0, 121.0), ddefs + fdefs

# =====================================================================================
# V4 · THE ARCH SEAL: a seal shaped like her doorway, the flask standing inside it
# =====================================================================================
def _arch_outline(x0, x1, yb, ys, n=80):
    return arch_pts(x0, x1, yb, ys, n)

def V4_arch_seal(pp, style='colour', bottom='WITH ANA CALIN'):
    """box 0..160 x 0..220. style colour | mono | foil"""
    mono_ = style == 'mono'
    foil = style == 'foil'
    defs = ''
    parts = []
    X0, X1, YB, YS = 4.0, 156.0, 214.0, 80.0      # outer arch, r 76
    r = (X1 - X0) / 2
    cx = (X0 + X1) / 2
    if foil:
        gid = uid('vf')
        defs += (f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF1B0"/>'
                 f'<stop offset=".3" stop-color="#E7B415"/><stop offset=".55" stop-color="#FBE38A"/><stop offset=".8" stop-color="#C48A00"/>'
                 f'<stop offset="1" stop-color="#E7B415"/></linearGradient>')
    band = BLUE if style == 'colour' else ('none' if mono_ else f'url(#{gid})')
    ink = INK if style == 'colour' else (pp['text'] if mono_ else '#7A5200')
    tcol = CREAM if style == 'colour' else ink
    outer = _arch_outline(X0, X1, YB, YS)
    parts.append(f'<path d="{poly_d(outer)}" fill="{band}"/>')
    parts.append(f'<path d="{brush(outer, 3.4, seed=81)}" fill="{ink}" fill-rule="evenodd"/>')
    # inner doorway (the field), r 52
    t = 24.0
    ix0, ix1, iyb, iys = X0 + t, X1 - t, YB - 30.0, YS
    inner = _arch_outline(ix0, ix1, iyb, iys)
    infill = CREAM if style == 'colour' else 'none'
    parts.append(f'<path d="{poly_d(inner)}" fill="{infill}"/>')
    # the field: her view, low and quiet, behind the flask
    if style == 'colour':
        cl = uid('vc')
        defs += f'<clipPath id="{cl}"><path d="{poly_d(inner)}"/></clipPath>'
        hz = iyb - 34
        parts.append(f'<g clip-path="url(#{cl})"><rect x="0" y="0" width="160" height="{hz}" fill="{SKY2}"/>'
                     f'<circle cx="{cx+26:.1f}" cy="{hz}" r="11" fill="{SUN}"/>'
                     f'<rect x="0" y="{hz}" width="160" height="60" fill="{SEA2}"/>'
                     f'<path d="M{cx+12:.1f} {hz+5} h22 M{cx+17:.1f} {hz+10} h13" stroke="{SUN}" stroke-width="1.6" stroke-linecap="round" opacity=".8"/></g>')
    parts.append(f'<path d="{brush(inner, 2.6, seed=82)}" fill="{ink}" fill-rule="evenodd"/>')
    # thin rule inside the band
    rule = _arch_outline(X0 + 6.5, X1 - 6.5, YB - 6.5, YS)
    parts.append(f'<path d="{poly_d(rule)}" fill="none" stroke="{tcol}" stroke-width="1" opacity="{.9 if mono_ else .6}"/>')
    # text: THE EXIT LAB around the arch top, the bottom line straight across the sill
    rt = r - t / 2 - 4.2
    parts.append(f'<g transform="translate({cx} {YS})" fill="{tcol}">{arc_text(MAN(800), "THE EXIT LAB", 15.0, rt, 0, track=0.2)}</g>')
    bd, bw, _ = text_d(MAN(800), bottom, 10.6, cx, YB - 11.2, track=0.24, anchor='middle')
    parts.append(f'<path d="{bd}" fill="{tcol}"/>')
    # two small sunflowers where the arch meets its straight sides (colour), dots otherwise
    for sx_ in (X0 + t / 2, X1 - t / 2):
        if style == 'colour':
            parts.append(sunflower(sx_, YS + 20, 13, sun=SUN2, ink=INK))
        else:
            parts.append(f'<circle cx="{sx_:.2f}" cy="{YS+20:.2f}" r="3.2" fill="{tcol}"/>')
    # the flask, the subject
    if style == 'colour':
        fp = P('cream')
    else:
        fp = M(ink, 'none')
        fp.update(glass='none', flower='none', hi='none', bub='none', view_sky='none')
    fb, fbox, fdefs = flask(fp, 'tall')
    defs += fdefs
    fh = 122.0
    g, (fw, _) = place(fb, fbox, 0, 0, h=fh)
    g, _ = place(fb, fbox, cx - fw / 2, iyb - fh + 2, h=fh)
    parts.append(g)
    # the sill under the field
    return ''.join(parts), (0, 0, 160, 220), defs

# =====================================================================================
# a round seal (her petal edge) around any centre drawing: for the primary, V1, V2, V3
# =====================================================================================
def petal_seal(center, style='colour', fg=INK, top='THE EXIT LAB', bot='HOW WE GROW', cscale=1.0):
    """center: (body, box, defs) already drawn in the right palette for the style."""
    defs = ''
    parts = []
    mono_ = style == 'mono'
    edge = S1._petal_edge(99, 22, 9.5)
    efill = SUN if style == 'colour' else 'none'
    lc = INK if style == 'colour' else fg
    parts.append(f'<path d="{poly_d(edge)}" fill="{efill}"/>')
    parts.append(f'<path d="{brush(edge[:-1], 3.0, seed=51, step=0.6)}" fill="{lc}" fill-rule="evenodd"/>')
    inner_fill = CREAM if style == 'colour' else 'none'
    parts.append(f'<circle r="63" fill="{inner_fill}"/>')
    cb, cbox, cdefs = center
    defs += cdefs
    clip = uid('pc')
    defs += f'<clipPath id="{clip}"><circle r="61.6"/></clipPath>'
    bx, by, bw, bh = cbox
    s = min(104 / bh, 112 / bw) * cscale
    parts.append(f'<g clip-path="url(#{clip})"><g transform="translate({-bw*s/2:.2f} {-bh*s/2 - 1:.2f}) scale({s:.4f}) translate({-bx} {-by})">{cb}</g></g>')
    parts.append(f'<path d="{brush(circle_pts(0,0,63,0,360,140)[:-1], 2.8, seed=52)}" fill="{lc}" fill-rule="evenodd"/>')
    parts.append(f'<g fill="{lc}">{arc_text(MAN(800), top, 14.6, 69.5, 0, track=0.2)}'
                 f'{arc_text(MAN(800), bot, 11.6, 70.4, 180, track=0.26, bottom=True)}</g>')
    for ang in (90, 270):
        x, y = 75.5 * math.sin(math.radians(ang)), -75.5 * math.cos(math.radians(ang))
        parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.3" fill="{lc}"/>')
    return ''.join(parts), (-100, -100, 200, 200), defs

# =====================================================================================
# the favicon stays the flask alone (refined: graduation marks drop out at this size)
# =====================================================================================
def icon_flask(face=True, R_=14):
    return B_icon(None, dict(tile=BLUE, glass=WHITE, water=BLUE_D, line=INK, flower=SUN, face=face), R_), (0, 0, 64, 64), ''
