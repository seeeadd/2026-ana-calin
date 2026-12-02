"""Wordmarks, lockups, seals, icons for the three directions. Every function returns (svg_body, box)
where box = (x, y, w, h) in the body's own units, so callers can scale and place it."""
from marks import *

def place(body, box, x, y, h=None, w=None):
    """scale a (body, box) to height h (or width w) with its top-left at x, y"""
    bx, by, bw, bh = box
    s = (h / bh) if h else (w / bw)
    return f'<g transform="translate({x:.2f} {y:.2f}) scale({s:.5f}) translate({-bx:.2f} {-by:.2f})">{body}</g>', (bw * s, bh * s)

def wrap_svg(item, pad=0.0, title='The Exit Lab', h=None, bg=None, defs=''):
    body, (x, y, w, hh) = item
    p = pad * max(w, hh) if pad < 1 else pad
    vb = (x - p, y - p, w + 2 * p, hh + 2 * p)
    H = h or vb[3]
    W = H * vb[2] / vb[3]
    bgr = f'<rect x="{vb[0]}" y="{vb[1]}" width="{vb[2]}" height="{vb[3]}" fill="{bg}"/>' if bg else ''
    return svg(vb, bgr + body, W, H, title=title, defs=defs)

# =====================================================================================
# A · THE DOORWAY: wordmark in Instrument Serif; the dot of the i is a tiny arched door
# =====================================================================================
A_ADJ = {'Th': -0.022, 'he': -0.004, 'e ': -0.035, ' E': -0.012, 'Ex': -0.012, 'xi': 0.004, 'it': -0.004,
         't ': -0.03, ' L': -0.008, 'La': -0.042, 'ab': -0.008}

def _arch_tittle(cx, ybot, w, h):
    r = w / 2
    return (f'M{cx-r:.2f} {ybot:.2f} V{ybot-h+r:.2f} A{r:.2f} {r:.2f} 0 0 1 {cx+r:.2f} {ybot-h+r:.2f} V{ybot:.2f} Z')

def A_word(pp, size=100, text='The Exit Lab', x=0, y=0, ital_the=False):
    """one line; returns body, box (baseline at y)"""
    ii = text.index('i')
    d, w, gl = text_d(SERIF, text, size, x, y, track=-0.004, adj=A_ADJ, subs={ii: 'dotlessi'})
    gi = [p for p in gl if p['i'] == ii][0]
    cx = gi['x'] + 0.1135 * size
    t = _arch_tittle(cx, y - 0.598 * size, 0.098 * size, 0.128 * size)
    body = f'<path d="{d}" fill="{pp["text"]}"/><path d="{t}" fill="{pp["tittle"]}"/>'
    return body, (x, y - 0.742 * size, w, 0.754 * size)

def A_word_compact(pp, size=100):
    """two lines: a small italic 'The' over 'Exit Lab'"""
    b2, box2 = A_word(pp, size, 'Exit Lab', 0, 0)
    ts = size * 0.46
    d1, w1, _ = text_d(SERIF_I, 'The', ts, 0.02 * size, -0.80 * size, track=0.0)
    body = f'<path d="{d1}" fill="{pp["text"]}"/>' + b2
    top = -0.80 * size - 0.74 * ts
    return body, (0, top, box2[2], -top + 0.012 * size)

def A_endorse(pp, size, x, y, anchor='start', kind='with'):
    if kind == 'with':
        d, w, _ = text_d(SERIF_I, 'with Ana Calin', size, x, y, anchor=anchor)
        return f'<path d="{d}" fill="{pp["sub"]}"/>', w
    d, w, _ = text_d(MAN(700), 'A HOW WE GROW PROGRAM', size, x, y, track=0.2, anchor=anchor)
    return f'<path d="{d}" fill="{pp["sub"]}"/>', w

# =====================================================================================
# B · THE SUNFLOWER FLASK: Manrope ExtraBold lowercase; the i is a stem with her sunflower for a dot
# =====================================================================================
B_ADJ = {'e ': -0.012, ' e': 0.0, 't ': -0.008, ' l': 0.0, 'xi': -0.008, 'it': -0.004, 'la': -0.012}
B_TRACK = -0.032

def B_word(pp, size=100, text='the exit lab', x=0, y=0, face=None):
    ii = text.index('i')
    d, w, gl = text_d(MAN(800), text, size, x, y, track=B_TRACK, adj=B_ADJ, subs={ii: 'dotlessi'})
    gi = [p for p in gl if p['i'] == ii][0]
    cx = gi['x'] + (160 + 432) / 2 / 2000 * size
    hs = 0.37 * size
    cy = y - 0.54 * size - 0.215 * size
    show_face = (size >= 40) if face is None else face
    flower = sunflower(cx, cy, hs, sun=pp.get('flower', SUN2), ink=pp['line'] if not pp.get('mono') else pp['text'], face=show_face)
    body = f'<path d="{d}" fill="{pp["text"]}"/>' + flower
    top = cy - hs / 2 - 0.01 * size
    return body, (x, top, w, y - top + 0.02 * size)

def B_word_compact(pp, size=100):
    b1, box1 = B_word(pp, size, 'the exit', 0, 0)
    d2, w2, _ = text_d(MAN(800), 'lab', size, 0, 0.86 * size, track=B_TRACK)
    body = b1 + f'<path d="{d2}" fill="{pp["text"]}"/>'
    return body, (0, box1[1], max(box1[2], w2), 0.86 * size + 0.02 * size - box1[1])

def B_endorse(pp, size, x, y, anchor='start'):
    """'with' in her italic serif, then her own signature"""
    dw, ww, _ = text_d(SERIF_I, 'with', size, 0, 0)
    sh = size * 1.25
    sig, sw_ = signature(0, 0, sh, pp['sig'])
    gap = size * 0.28
    total = ww + gap + sw_
    if anchor == 'middle':
        x -= total / 2
    elif anchor == 'end':
        x -= total
    body = (f'<g transform="translate({x:.2f} {y:.2f})"><path d="{dw}" fill="{pp["sub"]}"/>'
            f'<g transform="translate({ww+gap:.2f} {-sh*0.78:.2f})">{sig}</g></g>')
    return body, total

# =====================================================================================
# C · THE LAB BLOCK: "the exit" light over "lab" heavy, knocked out of her dark
# =====================================================================================
def C_stack(pp, width=226.0, light_w=300):
    """'the exit' set to the block's width, over the block. returns body, box (top-left 0,0)"""
    blk, (bw, bh) = C_block(pp)
    # size "the exit" so it spans the block's width
    _, w1 = layout(MAN(light_w), 'the exit', 100, track=-0.01)
    s1 = bw / w1 * 100
    m = metrics(MAN(light_w), s1)
    asc = 0.735 * s1
    d1, w1b, _ = text_d(MAN(light_w), 'the exit', s1, 0, asc, track=-0.01)
    gap = s1 * 0.14
    y0 = asc + gap
    body = f'<path d="{d1}" fill="{pp["text"]}"/><g transform="translate(0 {y0:.2f})">{blk}</g>'
    return body, (0, 0, bw, y0 + bh)

def C_inline(pp, h=100.0, light_w=330):
    """one line: 'the exit' and the small block: for headers and running text"""
    d_lab, w_lab = C_lab()
    s = h * 0.74 / C_A
    pad_x, pad_b = h * 0.12, h * 0.26 - 0
    bh = h
    lab_h = C_A * s
    fs = h * 0.66
    d1, w1, _ = text_d(MAN(light_w), 'the exit', fs, 0, h * 0.87, track=-0.01)
    gap = h * 0.2
    bx = w1 + gap
    bw = w_lab * s + 2 * pad_x
    blk = f'<rect x="{bx:.2f}" y="0" width="{bw:.2f}" height="{bh:.2f}" rx="{h*0.08:.2f}" fill="{pp["block"]}"'
    lab = f'<path transform="translate({bx+pad_x:.2f} {h*0.87:.2f}) scale({s:.5f})" d="{d_lab}" '
    if pp.get('mono'):   # one colour: letters cut out of the block
        k = uid('ci')
        body = (f'<path d="{d1}" fill="{pp["text"]}"/>'
                f'<mask id="{k}" maskUnits="userSpaceOnUse" x="{bx:.2f}" y="0" width="{bw:.2f}" height="{bh:.2f}">'
                f'<rect x="{bx:.2f}" y="0" width="{bw:.2f}" height="{bh:.2f}" fill="#fff"/>{lab}fill="#000"/></mask>'
                f'{blk} mask="url(#{k})"/>')
    else:
        body = f'<path d="{d1}" fill="{pp["text"]}"/>{blk}/>{lab}fill="{pp["letters"]}"/>'

    return body, (0, 0, bx + bw, bh)

def C_endorse(pp, size, x, y, anchor='start', kind='with'):
    t = 'with Ana Calin' if kind == 'with' else 'A HOW WE GROW PROGRAM'
    tr = 0.0 if kind == 'with' else 0.2
    d, w, _ = text_d(MAN(600 if kind == 'with' else 700), t, size, x, y, track=tr, anchor=anchor)
    return f'<path d="{d}" fill="{pp["sub"]}"/>', w


# =====================================================================================
# LOCKUPS
# =====================================================================================
def mark_item(d, pp, tier=None):
    if d == 'A':
        t = tier or 'mark'
        b, defs = A_mark(pp, t)
        return b, A_BOX[t], defs
    if d == 'B':
        t = tier or 'mark'
        b, defs = B_mark(pp, t)
        return b, B_BOX[t], defs
    b, (w, h) = C_block(pp)
    return b, (0, 0, w, h), ''

def word_item(d, pp, size=100, compact=False):
    if d == 'A':
        return A_word_compact(pp, size) if compact else A_word(pp, size)
    if d == 'B':
        return B_word_compact(pp, size) if compact else B_word(pp, size)
    return C_inline(pp, size * 0.72) if not compact else C_stack(pp)

def endorse(d, pp, size, x, y, anchor='start', kind='with'):
    if d == 'A':
        return A_endorse(pp, size, x, y, anchor, kind)
    if d == 'B':
        if kind == 'with':
            return B_endorse(pp, size, x, y, anchor)
        return A_endorse(pp, size, x, y, anchor, 'hwg')
    return C_endorse(pp, size, x, y, anchor, kind)

def lockup_h(d, pp, H=100.0, sub=None, tier=None):
    """horizontal: the mark, then the wordmark (and an optional small line under it). Height H = mark height."""
    if d == 'C':
        wb, wbox = C_inline(pp, H * 0.62)
        parts = [wb]
        W, Ht = wbox[2], wbox[3]
        if sub:
            sb, sw_ = endorse('C', pp, H * 0.17, 0, Ht + H * 0.22, kind=sub)
            parts.append(sb)
            W = max(W, sw_)
            Ht = Ht + H * 0.27
        return ''.join(parts), (0, 0, W, Ht), ''
    mb, mbox, defs = mark_item(d, pp, tier)
    m, (mw, mh) = place(mb, mbox, 0, 0, h=H)
    gap = H * (0.2 if d == 'A' else 0.16)
    if d == 'A':
        S = H * 0.66
        cap = 0.72 * S
        if sub:
            es = H * 0.2
            blockh = cap + H * 0.16 + es * 0.72
            base = (H - blockh) / 2 + cap
        else:
            base = H / 2 + cap / 2 + H * 0.02
        wb, wbox = A_word(pp, S, x=mw + gap, y=base)
    else:
        S = H * 0.5
        xh = 0.54 * S
        if sub:
            es = H * 0.17
            base = H * 0.56
        else:
            base = H * 0.63
        wb, wbox = B_word(pp, S, x=mw + gap, y=base)
    parts = [m, wb]
    W = mw + gap + wbox[2]
    if sub:
        es = H * (0.2 if d == 'A' else 0.16)
        sb, sw_ = endorse(d, pp, es, mw + gap + (0.01 * S), base + H * (0.27 if d == 'A' else 0.31), kind=sub)
        parts.append(sb)
        W = max(W, mw + gap + sw_)
    return ''.join(parts), (0, min(0, wbox[1]), W, max(H, wbox[1] + wbox[3]) - min(0, wbox[1])), defs

def lockup_v(d, pp, W=300.0, sub='with', tier=None):
    """stacked: the mark centred over the wordmark, the small line under"""
    if d == 'C':
        b, box = C_stack(pp)
        s = W / box[2]
        g, (gw, gh) = place(b, box, 0, 0, w=W)
        parts = [g]
        H = gh
        if sub:
            sb, _ = endorse('C', pp, W * 0.075, W / 2, H + W * 0.14, anchor='middle', kind=sub)
            parts.append(sb)
            H += W * 0.17
        return ''.join(parts), (0, 0, W, H), ''
    t = tier or ('scene' if d == 'A' else 'tall')
    mb, mbox, defs = mark_item(d, pp, t)
    if d == 'A':
        wb, wbox = A_word(pp, 100)
    else:
        wb, wbox = B_word(pp, 100)
    ws = W / wbox[2]
    mh = W * (0.62 if d == 'A' else 0.78)
    m, (mw, mhh) = place(mb, mbox, 0, 0, h=mh)
    mx = (W - mw) / 2 + (W * 0.045 if (d == 'A' and t == 'scene') else 0)
    m, _ = place(mb, mbox, mx, 0, h=mh)
    gy = mh + W * 0.07
    w, (ww, wh) = place(wb, wbox, 0, gy, w=W)
    parts = [m, w]
    H = gy + wh
    if sub:
        es = W * (0.075 if d == 'A' else 0.07)
        sb, _ = endorse(d, pp, es, W / 2, H + es * 1.55, anchor='middle', kind=sub)
        parts.append(sb)
        H += es * (1.75 if d == 'A' else 1.9)
    return ''.join(parts), (0, 0, W, H), defs

def cobrand(d, pp, H=100.0):
    """her How We Grow wordmark, a hairline, then the Exit Lab lockup: for formal places (certificate, workbook)"""
    hb, hw = hwg(0, 0, H, ink=pp['text'] if pp['text'] != CREAM else CREAM, yel=SUN2, block=None if pp['text'] != CREAM else ESP)
    if pp['text'] == CREAM:   # on her dark: the block turns sunflower, letters espresso
        hb, hw = hwg(0, 0, H, ink=CREAM, yel=ESP, block=SUN2)
    gap = H * 0.3
    line = f'<rect x="{hw+gap:.2f}" y="{H*0.06:.2f}" width="{max(1.0, H*0.012):.2f}" height="{H*0.88:.2f}" fill="{pp["text"]}" opacity=".35"/>'
    lb, lbox, defs = lockup_h(d, pp, H * (0.78 if d != 'C' else 0.95))
    ly = (H - lbox[3]) / 2 - lbox[1]
    g = f'<g transform="translate({hw + 2*gap:.2f} {ly:.2f})">{lb}</g>'
    return hb + line + g, (0, min(0, ly + lbox[1]), hw + 2 * gap + lbox[2], max(H, ly + lbox[1] + lbox[3])), defs

# =====================================================================================
# SEALS (certificate, stamps, slides): R = 100, centred on 0,0
# =====================================================================================
FOIL = dict(a='#FBE38A', b='#E7B415', c='#FFF1B0', d='#C48A00', ink='#7A5200', hi='#FFF8D8')

def _foil_defs(gid):
    return (f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="{FOIL["c"]}"/><stop offset=".28" stop-color="{FOIL["b"]}"/>'
            f'<stop offset=".52" stop-color="{FOIL["a"]}"/><stop offset=".78" stop-color="{FOIL["d"]}"/>'
            f'<stop offset="1" stop-color="{FOIL["b"]}"/></linearGradient>')

def _serrated(R, n=60, depth=4.0):
    P = []
    for k in range(2 * n):
        a = math.pi * k / n
        r = R if k % 2 == 0 else R - depth
        P.append((r * math.sin(a), -r * math.cos(a)))
    return poly_d(P)

def _petal_edge(R, n=22, pr=10.5):
    """a sunflower edge: n round petals around a disc"""
    P = []
    for k in range(n * 16):
        a = 2 * math.pi * k / (n * 16)
        bump = abs(math.cos(n * a / 2))
        r = R - pr + pr * 1.0 * bump ** 0.55
        P.append((r * math.sin(a), -r * math.cos(a)))
    return P

def seal(d, pp, style='colour'):
    """style: colour | mono | foil. Returns body, box, defs."""
    defs = ''
    parts = []
    mono_ = style == 'mono'
    foil = style == 'foil'
    fg = pp['text']
    if foil:
        gid = uid('fg')
        defs += _foil_defs(gid)
        fill = f'url(#{gid})'
        tcol, lcol = FOIL['ink'], FOIL['ink']
    top_t, bot_t = 'THE EXIT LAB', ('WITH ANA CALIN' if d != 'B' else 'HOW WE GROW')
    if d == 'A':
        band = BLUE if style == 'colour' else ('none' if mono_ else fill)
        tc = CREAM if style == 'colour' else (fg if mono_ else FOIL['ink'])
        lc = INK if style == 'colour' else (fg if mono_ else FOIL['ink'])
        if foil:
            parts.append(f'<path d="{_serrated(100, 64, 4.2)}" fill="{fill}"/>')
            parts.append(f'<circle r="90" fill="none" stroke="{FOIL["hi"]}" stroke-width="1.2" opacity=".9"/>')
            parts.append(f'<circle r="89" fill="none" stroke="{lc}" stroke-width="1.1" opacity=".55"/>')
        else:
            parts.append(f'<circle r="96" fill="{band}"/>')
            parts.append(f'<path d="{brush(circle_pts(0,0,96,0,360,160)[:-1], 3.2, seed=41)}" fill="{lc}" fill-rule="evenodd"/>')
            parts.append(f'<circle r="90.5" fill="none" stroke="{tc}" stroke-width="1.1" opacity="{.9 if mono_ else .7}"/>')
        inner_fill = CREAM if style == 'colour' else ('none' if mono_ else 'none')
        parts.append(f'<circle r="66" fill="{inner_fill}"/>')
        parts.append(f'<path d="{brush(circle_pts(0,0,66,0,360,140)[:-1], 2.6, seed=42)}" fill="{lc}" fill-rule="evenodd"/>')
        parts.append(f'<g fill="{tc}">{arc_text(MAN(800), top_t, 15.0, 72.5, 0, track=0.2)}'
                     f'{arc_text(MAN(800), bot_t, 11.2, 73.6, 180, track=0.24, bottom=True)}</g>')
        for ang in (90, 270):
            x, y = 79 * math.sin(math.radians(ang)), -79 * math.cos(math.radians(ang)) + 0
            if style == 'colour':
                parts.append(sunflower(x, y, 13.5, sun=SUN2, ink=INK))
            else:
                parts.append(f'<g transform="translate({x:.2f} {y:.2f})"><circle r="3.4" fill="{tc}"/></g>')
        sp = pal('cream', {}) if style == 'colour' else (mono(fg, 'none') if mono_ else mono(FOIL['ink'], 'none'))
        if foil:
            sp = dict(sp, sky='none', shade='none', step='none', knob='none', panel='none', flower='none', pot=FOIL['ink'], bub='none')
        if mono_:
            sp = dict(sp, sky='none', shade='none', step='none', knob='none', panel=pp.get('bg', 'none'), flower='none', bub='none')
        mb, defs2 = A_mark(sp, 'scene')
        defs += defs2
        bx, by, bw, bh = A_BOX['scene']
        s = 92 / bw
        parts.append(f'<g transform="translate({-46+2:.2f} {-bh*s/2-2:.2f}) scale({s:.4f}) translate({-bx} {-by})">{mb}</g>')
        return ''.join(parts), (-100, -100, 200, 200), defs
    if d == 'B':
        edge = _petal_edge(99, 22, 9.5)
        efill = SUN if style == 'colour' else ('none' if mono_ else fill)
        lc = INK if style == 'colour' else (fg if mono_ else FOIL['ink'])
        parts.append(f'<path d="{poly_d(edge)}" fill="{efill}"/>')
        parts.append(f'<path d="{brush(edge[:-1], 3.0, seed=51, step=0.6)}" fill="{lc}" fill-rule="evenodd"/>')
        if foil:
            parts.append(f'<circle r="86" fill="none" stroke="{FOIL["hi"]}" stroke-width="1.1"/>')
        inner_fill = CREAM if style == 'colour' else 'none'
        parts.append(f'<circle r="63" fill="{inner_fill}"/>')
        parts.append(f'<path d="{brush(circle_pts(0,0,63,0,360,140)[:-1], 2.8, seed=52)}" fill="{lc}" fill-rule="evenodd"/>')
        parts.append(f'<g fill="{lc}">{arc_text(MAN(800), top_t, 14.6, 69.5, 0, track=0.2)}'
                     f'{arc_text(MAN(800), bot_t, 11.6, 70.4, 180, track=0.26, bottom=True)}</g>')
        for ang in (90, 270):
            x, y = 75.5 * math.sin(math.radians(ang)), -75.5 * math.cos(math.radians(ang))
            parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.3" fill="{lc}"/>')
        sp = pal('cream', {}) if style == 'colour' else (mono(lc, 'none'))
        if style != 'colour':
            sp = dict(sp, glass='none', flower='none', hi='none', bub='none')
        mb, defs2 = B_mark(sp, 'tall')
        defs += defs2
        bx, by, bw, bh = B_BOX['tall']
        s = 104 / bh
        parts.append(f'<g transform="translate({-bw*s/2:.2f} {-bh*s/2 - 1:.2f}) scale({s:.4f}) translate({-bx} {-by})">{mb}</g>')
        return ''.join(parts), (-100, -100, 200, 200), defs
    # C
    lc = SUN if style == 'colour' else (fg if mono_ else FOIL['ink'])
    disc = ESP if style == 'colour' else ('none' if mono_ else fill)
    if foil:
        parts.append(f'<path d="{_serrated(100, 64, 4.2)}" fill="{fill}"/>')
    else:
        parts.append(f'<circle r="97" fill="{disc}"/>')
        parts.append(f'<circle r="97" fill="none" stroke="{lc if mono_ else ESP}" stroke-width="3"/>')
    parts.append(f'<circle r="89" fill="none" stroke="{lc}" stroke-width="1.6"/>')
    parts.append(f'<circle r="62" fill="none" stroke="{lc}" stroke-width="1.6"/>')
    parts.append(f'<g fill="{lc}">{arc_text(MAN(800), top_t, 14.2, 68.5, 0, track=0.22)}'
                 f'{arc_text(MAN(800), bot_t, 10.8, 69.4, 180, track=0.26, bottom=True)}</g>')
    for ang in (90, 270):
        x, y = 75.5 * math.sin(math.radians(ang)), -75.5 * math.cos(math.radians(ang))
        parts.append(sunflower(x, y, 12, sun=SUN2, ink=INK) if style == 'colour' else f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.2" fill="{lc}"/>')
    if style == 'colour':
        sp = dict(pal('dark', {}), text=CREAM)
    elif mono_:
        sp = mono(lc, 'none')          # letters cut out of the block, inset so the l keeps its edge
    else:
        sp = dict(text=lc, block=lc, letters=FOIL['a'])
    b, box = C_stack(sp)
    s = 66 / box[2]
    parts.append(f'<g transform="translate({-box[2]*s/2:.2f} {-box[3]*s/2:.2f}) scale({s:.4f})">{b}</g>')
    return ''.join(parts), (-100, -100, 200, 200), defs

# =====================================================================================
# ICONS (favicon, app, avatar): a 64 grid
# =====================================================================================
TILES = {
    'A': dict(tile=ESP, sky=SUN, sea=BLUE, leaf=BLUE, step=CREAM, shade='#3E6E9E', disk='#FFF3C4'),
    'B': dict(tile=BLUE, glass=WHITE, water=BLUE_D, line=INK, flower=SUN),
    'C': dict(tile=ESP, letters=SUN),
}
def icon(d, R=14, face=True):
    t = dict(TILES[d])
    if d == 'B':
        t['face'] = face
    fn = {'A': A_icon, 'B': B_icon, 'C': C_icon}[d]
    return fn(None, t, R), (0, 0, 64, 64)

def avatar(d):
    """400 x 400, safe inside a circle crop"""
    if d == 'A':
        p = dict(pal('dark', {}), step=CREAM)
        mb, defs = A_mark(p, 'mark')
        g, _ = place(mb, A_BOX['mark'], 0, 0, h=250)
        bx, by, bw, bh = A_BOX['mark']
        w = bw * 250 / bh
        return (f'<rect width="400" height="400" fill="{ESP}"/><g transform="translate({200-w/2:.1f} 72)">{g}</g>'), (0, 0, 400, 400), defs
    if d == 'B':
        p = dict(pal('cream', {}), water=BLUE_D, line=INK)
        mb, defs = B_mark(p, 'mark')
        g, _ = place(mb, B_BOX['mark'], 0, 0, h=270)
        bx, by, bw, bh = B_BOX['mark']
        w = bw * 270 / bh
        return f'<rect width="400" height="400" fill="{BLUE}"/><g transform="translate({200-w/2:.1f} 64)">{g}</g>', (0, 0, 400, 400), defs
    b, box = C_stack(dict(pal('dark', {}), text=CREAM))
    s = 230 / box[2]
    return (f'<rect width="400" height="400" fill="{ESP}"/>'
            f'<g transform="translate({200-115:.1f} {200 - box[3]*s/2:.1f}) scale({s:.4f})">{b}</g>'), (0, 0, 400, 400), ''
