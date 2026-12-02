#!/usr/bin/env python3
"""The Exit Lab brand, round 2: the flask is the mark, the doorway is a secondary voice.

    python3 tools/offer-art/brand/round2/build.py
        writes primary/ v1/ v2/ v3/ v4/ (every SVG), use-stamp-*.html, gemini-ref.html, board.html
    NODE_PATH=$HOME/AnaVideo/work/node_modules node tools/offer-art/brand/round2/shoot.js
        renders favicons, avatars, the 34 px header on /program/ for every cut, the certificate, the stamps,
        gemini-ref.png and board.png

Round 1 (tools/offer-art/brand/) is left as it was; this imports its library. Nothing is placed on a page.
"""
import os, sys, json
R2 = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, R2)
from variants import *

C2, K2, S2 = P('cream'), P('dark'), P('sun')
MI = M(INK, CREAM)
MR = M(CREAM, ESP)

def W_(item, pad=0.03, h=None, title='The Exit Lab'):
    body, box, defs = item
    return wrap_svg((body, box), pad, h=h, title=title, defs=defs)

def out(d, name, s):
    os.makedirs(os.path.join(R2, d), exist_ok=True)
    open(os.path.join(R2, d, name), 'w').write(s)

# ---------- lockups around any mark (the round-1 B wordmark: lowercase ExtraBold, her sunflower on the i) ----------
def lockup_h2(pp, item, H=100.0, sub=None):
    mb, mbox, defs = item
    m, (mw, mh) = place(mb, mbox, 0, 0, h=H)
    gap = H * 0.16
    S = H * 0.5
    base = H * (0.56 if sub else 0.63)
    wb, wbox = B_word(pp, S, x=mw + gap, y=base)
    parts = [m, wb]
    Wd = mw + gap + wbox[2]
    if sub:
        sb, sw_ = B_endorse(pp, H * 0.16, mw + gap + 0.01 * S, base + H * 0.31)
        parts.append(sb)
        Wd = max(Wd, mw + gap + sw_)
    return ''.join(parts), (0, min(0, wbox[1]), Wd, max(H, wbox[1] + wbox[3]) - min(0, wbox[1])), defs

def lockup_v2(pp, item, Wd=300.0, sub='with', mark_h=None):
    mb, mbox, defs = item
    wb, wbox = B_word(pp, 100)
    mh = mark_h or Wd * 0.78
    m, (mw, _) = place(mb, mbox, 0, 0, h=mh)
    m, _ = place(mb, mbox, (Wd - mw) / 2, 0, h=mh)
    gy = mh + Wd * 0.07
    w, (ww, wh) = place(wb, wbox, 0, gy, w=Wd)
    parts = [m, w]
    Ht = gy + wh
    if sub:
        es = Wd * 0.07
        sb, _ = B_endorse(pp, es, Wd / 2, Ht + es * 1.55, anchor='middle')
        parts.append(sb)
        Ht += es * 1.9
    return ''.join(parts), (min(0, (Wd - mw) / 2), 0, max(Wd, mw), Ht), defs

# ---------- the cuts ----------
CUTS = {
    'primary': dict(name='The flask', short='Primary',
                    fn=lambda p: primary(p, 'tall'), small=lambda p: primary(p, 'mark'),
                    one='Her sunflower planted in a round lab flask. The mark, everywhere, at every size.',
                    use='Everywhere: the header, the favicon (its own cut), the order card, emails, slides, the pin and the mug.',
                    nouse='Never swapped for a door cut below 96 px.',
                    header='the flask and her name, as on the page'),
    'v2': dict(name='The view inside', short='V2',
               fn=lambda p: V2_view(p, 'tall'), small=lambda p: V2_view(p, 'mark'),
               one='The same flask; its glass holds her view: a pale sky, the sun setting into the water, an arched door reflected on the glass.',
               use='The primary’s large cut, from 96 px: the offer page hero, slide titles, the workbook cover, the social avatar.',
               nouse='Below 96 px the view is invisible, so it is simply the primary: no need to swap.',
               header='it is the primary’s silhouette, so it holds; the view inside is lost at this size'),
    'v1': dict(name='Through the door', short='V1',
               fn=V1_door, small=V1_door,
               one='The flask stands on the step of an open arched door, framed by it, the sea and the sun behind.',
               use='From 120 px: the social avatar, stickers, the Day 1 and doors-open slides, the welcome email, the certificate corner.',
               nouse='Not the header, not the favicon, not next to the arch seal (one door per layout).',
               header='the flask shrinks to a third of its size in the primary; use the primary here'),
    'v3': dict(name='On the sill', short='V3',
               fn=V3_sill, small=V3_sill,
               one='The flask on a whitewashed sill in front, the open blue door small in the wall behind.',
               use='Wide places only, from 240 px wide: email banners, the kraft box sticker, a slide divider, the workbook back.',
               nouse='Never as a logo: it is a little scene. Not in the header, not square.',
               header='too wide, and the flask is tiny; use the primary here'),
    'v4': dict(name='The arch seal', short='V4',
               fn=lambda p: V4_arch_seal(p, 'colour'), small=lambda p: V4_arch_seal(p, 'colour'),
               one='A seal shaped like her doorway: “THE EXIT LAB” around the arch, the flask standing inside it.',
               use='From 72 px: the certificate seal, the rubber stamp, stickers, the guarantee, the back of the workbook.',
               nouse='Not the header, not the favicon, not with V1 in one layout.',
               header='the ring text can’t be read at 34 px; use the primary here'),
}

for k, c in CUTS.items():
    if k == 'v4':
        f = {
            'mark': W_(V4_arch_seal({}, 'colour'), 0.01, h=440),
            'mark-dark': W_(V4_arch_seal({}, 'colour'), 0.01, h=440),
            'mark-one-colour': W_(V4_arch_seal(dict(text=INK), 'mono'), 0.01, h=440),
            'seal': W_(V4_arch_seal({}, 'colour'), 0.01, h=440),
            'seal-foil': W_(V4_arch_seal({}, 'foil'), 0.01, h=440),
            'stamp': W_(V4_arch_seal(dict(text=INK), 'mono'), 0.01, h=440),
            'stamp-ink': W_(V4_arch_seal(dict(text='#C8146F'), 'mono'), 0.01, h=440),
            'header-mark': W_(V4_arch_seal({}, 'colour'), 0, h=34),
        }
    else:
        f = {
            'mark': W_(c['fn'](C2), 0.02, h=440),
            'mark-dark': W_(c['fn'](K2), 0.02, h=440),
            'mark-one-colour': W_(c['fn'](MI), 0.02, h=440),
            'mark-reversed': W_(c['fn'](MR), 0.02, h=440),
            'header-mark': W_(c['small'](C2), 0, h=34),
        }
        cs = 1.0
        f['seal'] = W_(petal_seal(c['fn'](C2), 'colour', cscale=cs), 0.005, h=400)
        f['seal-foil'] = f['seal']
        mp = M(INK, 'none'); mp.update(glass='none', flower='none', hi='none', bub='none', view_sky='none', sky2='none', wall='none', shade2='none', step='none', knob='none', panel2='none')
        f['stamp'] = W_(petal_seal(c['fn'](mp), 'mono', fg=INK, cscale=cs), 0.005, h=400)
        mpk = M('#C8146F', 'none'); mpk.update(glass='none', flower='none', hi='none', bub='none', view_sky='none', sky2='none', wall='none', shade2='none', step='none', knob='none', panel2='none')
        f['stamp-ink'] = W_(petal_seal(c['fn'](mpk), 'mono', fg='#C8146F', cscale=cs), 0.005, h=400)
    for n, s in f.items():
        out(k, n + '.svg', s)

# ---------- the primary's system ----------
pm = lambda p: primary(p, 'mark')
pt = lambda p: primary(p, 'tall')
out('primary', 'lockup-horizontal.svg', W_(lockup_h2(C2, pm(C2), 100), 0.02, h=120))
out('primary', 'lockup-horizontal-with.svg', W_(lockup_h2(C2, pm(C2), 100, sub='with'), 0.02, h=120))
out('primary', 'lockup-horizontal-dark.svg', W_(lockup_h2(K2, pm(K2), 100), 0.02, h=120))
out('primary', 'lockup-horizontal-one-colour.svg', W_(lockup_h2(MI, pm(MI), 100), 0.02, h=120))
out('primary', 'lockup-stacked.svg', W_(lockup_v2(C2, pt(C2), 300), 0.03, h=440))
out('primary', 'lockup-stacked-dark.svg', W_(lockup_v2(K2, pt(K2), 300), 0.03, h=440))
out('primary', 'lockup-stacked-sun.svg', W_(lockup_v2(S2, pt(S2), 300), 0.03, h=440))
out('primary', 'lockup-stacked-one-colour.svg', W_(lockup_v2(MI, pt(MI), 300), 0.03, h=440))
out('v2', 'lockup-stacked.svg', W_(lockup_v2(C2, V2_view(C2, 'tall'), 300), 0.03, h=440))
out('v2', 'lockup-stacked-dark.svg', W_(lockup_v2(K2, V2_view(K2, 'tall'), 300), 0.03, h=440))
out('v1', 'lockup-stacked.svg', W_(lockup_v2(C2, V1_door(C2), 300, mark_h=300 * 0.9), 0.03, h=440))
wb, wbox = B_word(C2, 100)
out('primary', 'wordmark.svg', W_((wb, wbox, ''), 0.01, h=120))
wb, wbox = B_word(K2, 100)
out('primary', 'wordmark-dark.svg', W_((wb, wbox, ''), 0.01, h=120))
wb, wbox = B_word(C2, 21.5)
out('primary', 'header-word.svg', W_((wb, wbox, ''), 0, h=wbox[3]))
b, box, defs = icon_flask()
out('primary', 'favicon.svg', svg((0, 0, 64, 64), b, 64, 64, defs=defs))
b, box, defs = icon_flask(face=False)
out('primary', 'favicon-small.svg', svg((0, 0, 64, 64), b, 16, 16, defs=defs))
# avatars: the primary on Greek blue; V1 (the door) on her espresso
def avatar_item(item, bg, hgt, y0):
    mb, mbox, defs = item
    g, (gw, gh) = place(mb, mbox, 0, 0, h=hgt)
    g, _ = place(mb, mbox, 200 - gw / 2, y0, h=hgt)
    return f'<rect width="400" height="400" fill="{bg}"/>' + g, (0, 0, 400, 400), defs
out('primary', 'avatar.svg', W_(avatar_item(primary(dict(C2, water=BLUE_D), 'mark'), BLUE, 280, 60), 0, h=400))
out('v1', 'avatar.svg', W_(avatar_item(V1_door(K2), ESP, 300, 46), 0, h=400))
out('v2', 'avatar.svg', W_(avatar_item(V2_view(dict(C2, water=BLUE_D), 'mark'), BLUE, 280, 60), 0, h=400))

# ---------- the size ladder: which cut at which size ----------
LADDER = [(16, 'icon'), (24, 'primary'), (34, 'primary'), (64, 'primary'), (128, 'v2'), (200, 'v2')]

# ---------- rubber stamp scenes (one impression, her pink ink, on kraft) ----------
STAMP = '''<!doctype html><html><head><meta charset="utf-8"><title>Stamp {k}</title><style>
*{{margin:0;padding:0;box-sizing:border-box}} body{{background:#ddd}}
#s{{position:relative;width:900px;height:640px;overflow:hidden;background:#B58A5A url(/tools/film/tex/kraft.webp) center/cover}}
#s::after{{content:"";position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 55%,rgba(60,35,10,.26));pointer-events:none}}
.ink{{position:absolute;mix-blend-mode:multiply}} .ink img{{display:block;height:100%;filter:url(#inkf)}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs>
<filter id="inkf" x="-3%" y="-3%" width="106%" height="106%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency="1.4" numOctaves="2" seed="{seed}" result="n"/>
 <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -3.2 2.45" result="sp"/>
 <feComposite in="SourceGraphic" in2="sp" operator="in" result="a"/>
 <feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="2" seed="{seed2}" result="m"/>
 <feColorMatrix in="m" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.7 1.95" result="pr"/>
 <feComposite in="a" in2="pr" operator="in" result="b"/>
 <feTurbulence type="fractalNoise" baseFrequency=".06" numOctaves="1" seed="4" result="w"/>
 <feDisplacementMap in="b" in2="w" scale="2.2" xChannelSelector="R" yChannelSelector="G" result="c"/>
 <feComponentTransfer in="c"><feFuncA type="linear" slope=".93"/></feComponentTransfer>
</filter></defs></svg>
<div id="s"><div class="ink" style="left:{left}px;top:{top}px;height:{h}px;transform:rotate(-7deg);opacity:.93"><img src="{k}/stamp-ink.svg"></div></div>
<script>Promise.all([...document.images].map(i=>i.complete?0:new Promise(r=>{{i.onload=i.onerror=r}}))).then(()=>document.body.dataset.ready=1)</script>
</body></html>'''
for i, k in enumerate(CUTS):
    open(os.path.join(R2, f'use-stamp-{k}.html'), 'w').write(STAMP.format(k=k, seed=21 + i, seed2=7 + i, left=200 if k != 'v4' else 300, h=500 if k != 'v4' else 430, top=70 if k != 'v4' else 104))

json.dump({k: sorted(os.listdir(os.path.join(R2, k))) for k in CUTS}, open(os.path.join(R2, 'files.json'), 'w'), indent=1)

# =====================================================================================
# Gemini reference sheet (round 2): the primary, the arch seal, the stamp, the icon, the colours
# =====================================================================================
_r1 = open(os.path.join(os.path.dirname(R2), 'build.py')).read()     # round 1's board CSS, read (not run)
CSS = _r1[_r1.index("CSS = '''") + 9:_r1.index("'''", _r1.index("CSS = '''") + 9)]
SW = [('Sunflower', SUN2), ('Greek blue', BLUE), ('Ink', INK), ('Cream', CREAM), ('Pink (signature)', PINK_INK)]
sw = ''.join(f'<div class="sw"><i style="background:{c}"></i><b>{n}</b><span>{c}</span></div>' for n, c in SW)
REF = f'''<!doctype html><html><head><meta charset="utf-8"><title>Gemini reference, round 2</title><style>{CSS}
#ref{{width:2000px;height:1250px;background:#FFF8EE;position:relative;padding:70px 80px;display:grid;grid-template-columns:780px 1fr;gap:60px}}
.cell{{background:#fff;border-radius:22px;box-shadow:0 0 0 1px var(--line) inset;display:grid;place-items:center;position:relative}}
.cell .lab{{position:absolute;left:20px;top:16px;font-size:15px}}
.sw{{display:flex;align-items:center;gap:12px;font:700 17px Manrope}} .sw i{{width:34px;height:34px;border-radius:8px;box-shadow:0 0 0 1px rgba(0,0,0,.12) inset}} .sw span{{font-weight:600;color:var(--ink3)}}
</style></head><body><div id="ref">
  <div class="cell"><span class="lab">THE MARK AND NAME, EXACT (primary, stacked)</span><img src="primary/lockup-stacked.svg" style="height:840px"></div>
  <div style="display:grid;grid-template-rows:260px 470px 1fr;gap:26px">
    <div class="cell"><span class="lab">HORIZONTAL LOCKUP</span><img src="primary/lockup-horizontal.svg" style="height:140px"></div>
    <div style="display:grid;grid-template-columns:1fr 1fr 1fr 190px;gap:22px">
      <div class="cell"><span class="lab">ARCH SEAL</span><img src="v4/seal.svg" style="height:380px"></div>
      <div class="cell"><span class="lab">ARCH STAMP, ONE COLOUR</span><img src="v4/stamp.svg" style="height:380px"></div>
      <div class="cell"><span class="lab">ROUND SEAL</span><img src="primary/seal.svg" style="width:250px"></div>
      <div class="cell"><span class="lab">ICON</span><img src="primary/favicon.svg" style="width:130px"></div>
    </div>
    <div style="display:flex;flex-direction:column;gap:12px;justify-content:center"><div class="kick">The Exit Lab · round 2 · the flask</div>{sw}
      <p style="font:500 17px/1.5 Manrope;color:var(--ink2)">Spelled exactly, lowercase: “the exit lab”, then “with” and her signature “Ana Calin”; on the seals “THE EXIT LAB”, “WITH ANA CALIN” and “HOW WE GROW”. Nothing else is written on it.</p></div>
  </div>
</div><script>document.fonts.ready.then(()=>Promise.all([...document.images].map(i=>i.complete?0:new Promise(r=>{{i.onload=i.onerror=r}})))).then(()=>document.body.dataset.ready=1)</script></body></html>'''
open(os.path.join(R2, 'gemini-ref.html'), 'w').write(REF)

# =====================================================================================
# the round-2 board
# =====================================================================================
ORDER = ['v2', 'v1', 'v4', 'v3']
VERDICT = {'primary': ('Holds', 'ok'), 'v2': ('Holds', 'ok'), 'v1': ('Doesn’t hold', 'no'), 'v3': ('Doesn’t hold', 'no'), 'v4': ('Doesn’t hold', 'no')}
KEEP = {'v2': ('Keep', 'as the primary’s large cut'), 'v1': ('Keep', 'for the avatar, stickers and slides'),
        'v4': ('Keep', 'as the seal and the stamp'), 'v3': ('Optional', 'a wide illustration, not a logo')}
def var_block(k, n):
    c = CUTS[k]
    v, cls = VERDICT[k]
    kp, kwhy = KEEP[k]
    dk = f'<img src="{k}/mark-dark.svg" style="height:250px">' if k != 'v4' else f'<img src="{k}/mark.svg" style="height:250px">'
    one = f'<img src="{k}/mark-one-colour.svg" style="height:250px">'
    return f'''
  <section class="var">
    <div class="vh">
      <div><span class="num">{n}</span><h2>{c["name"]}</h2><span class="chip {'keep' if kp=='Keep' else 'opt'}">{kp}: {kwhy}</span></div>
      <p class="one">{c["one"]}</p>
      <div class="uses"><p><b>Use:</b> {c["use"]}</p><p><b>Not:</b> {c["nouse"]}</p></div>
    </div>
    <div class="grid" style="grid-template-columns:repeat(3,1fr)">
      <div class="card center" style="height:330px"><span class="lab">On cream</span><img src="{k}/mark.svg" style="height:250px"></div>
      <div class="card dk center" style="height:330px"><span class="lab">On espresso</span>{dk}</div>
      <div class="card center" style="height:330px"><span class="lab">One colour</span>{one}</div>
    </div>
    <div class="grid" style="grid-template-columns:400px 1fr 1fr;margin-top:20px;align-items:stretch">
      <div class="card" style="padding:52px 20px 20px"><span class="lab">The 34 px header on /program/</span>
        <div class="shot" style="margin-top:6px"><img src="{k}/use-header-crop.png" style="width:100%"></div>
        <p class="note"><span class="chip {cls}">{v}</span> {c["header"]}.</p></div>
      <div class="card center" style="height:330px"><span class="lab">Seal</span><img src="{k}/seal.svg" style="height:{250 if k!='v4' else 270}px"></div>
      <div class="card" style="height:330px;padding:0;overflow:hidden"><img src="{k}/use-stamp.png" style="width:100%;height:100%;object-fit:cover"><span class="lab" style="color:#F6E7C1;text-shadow:0 1px 2px rgba(0,0,0,.4)">Rubber stamp, her pink ink, on kraft</span></div>
    </div>
  </section>'''

BOARD = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>The Exit Lab · brand, round 2</title>
<style>{CSS}
.quote{{font:italic 400 30px/1.25 'Instrument Serif',serif;color:var(--ink2);border-left:3px solid var(--sun);padding-left:22px;margin-top:22px;max-width:980px}}
.quote small{{display:block;font:700 13px Manrope;font-style:normal;color:var(--ink3);margin-top:8px;letter-spacing:.02em}}
.chip{{display:inline-block;font:800 12px Manrope;letter-spacing:.04em;border-radius:999px;padding:5px 11px;vertical-align:middle}}
.chip.ok{{background:#DDF2E4;color:#1F7A45}} .chip.no{{background:#FBE1E6;color:#B0213F}}
.chip.keep{{background:#FFF1B3;color:#6B5200}} .chip.opt{{background:#EDE5D8;color:#6E6256}}
.var{{margin-top:56px;padding-top:30px;border-top:1.5px solid #E2D6C4}} .sec + .var{{border-top:none;margin-top:0;padding-top:0}}
.vh{{display:grid;grid-template-columns:430px 1fr 520px;gap:36px;align-items:start;margin-bottom:22px}}
.vh h2{{display:inline;margin-right:14px}}
.vh .chip{{margin-top:12px;display:inline-block}}
.vh .one{{font:italic 400 25px/1.3 'Instrument Serif',serif;color:var(--ink2)}}
.uses p{{font:500 15px/1.5 Manrope;color:var(--ink2)}} .uses p+p{{margin-top:8px}} .uses b{{color:var(--ink)}}
.ladder{{display:grid;grid-template-columns:repeat(6,1fr);gap:16px;align-items:end}}
.ladder figure{{display:flex;flex-direction:column;align-items:center;gap:10px}}
.ladder figcaption{{font:700 12.5px/1.35 Manrope;color:var(--ink3);text-align:center}}
.ladder figcaption b{{display:block;color:var(--ink);font-size:14px}}
.rules{{display:grid;grid-template-columns:repeat(5,1fr);gap:18px;margin-top:26px}}
.rules div{{border-top:2px solid var(--ink);padding-top:12px}} .rules b{{display:block;font:800 15px Manrope;margin-bottom:4px}}
.rules span{{font:500 14.5px/1.5 Manrope;color:var(--ink2)}}
.rec{{margin-top:56px;display:grid;grid-template-columns:420px 1fr;gap:44px;align-items:center;background:var(--esp);border-radius:26px;padding:44px 48px}}
.rec h2{{color:#FFF8EE;font-size:52px}} .rec h2 em{{color:var(--sun)}}
.rec .k{{font:800 12.5px Manrope;letter-spacing:.22em;color:var(--sun)}}
.rec li{{font:500 16.5px/1.55 Manrope;color:#EADBC0;margin-left:18px}} .rec li+li{{margin-top:8px}} .rec li b{{color:#FFF8EE}}
</style></head><body>
<div class="sheet" id="sheet">
  <div class="intro" style="grid-template-columns:1fr 520px">
    <div>
      <div class="kick">The Exit Lab · brand, round 2</div>
      <h1>The flask leads, <em>the door comes in</em></h1>
      <p class="quote">“Is there a way to combine the Exit Lab flask and the doorway? That’s really cute. Maybe the main thing will be the flask. Maybe there are logo variations where the door is present, but I want it to be more focused on the flask.”<small>Sean, Dec 2</small></p>
    </div>
    <div class="why"><p>The flask with her sunflower is the mark. The Cycladic doorway from direction A comes in only as a second voice: always behind the flask, in a thinner line and lighter blues, and only from 96 px up.</p><p>Four ways to combine them, each still read as “the flask” first. The favicon and the 34 px header stay the flask alone.</p></div>
  </div>

  <section class="sec">
    <header><h2><span class="num">01</span>The primary, refined</h2><p>Her sunflower, head, stem and leaf, exactly her mark, planted in the round flask. New in round 2: graduation marks on the glass (the one detail that says lab, not vase) and a meniscus on the water.</p></header>
    <div class="hero" style="margin-top:0">
      <div class="card center"><span class="lab">Primary, stacked · on cream</span><img src="primary/lockup-stacked.svg" style="height:560px"></div>
      <div class="card dk center"><span class="lab">On her espresso</span><img src="primary/lockup-stacked-dark.svg" style="height:470px"></div>
    </div>
    <div class="grid" style="grid-template-columns:1fr 1fr 1.35fr;margin-top:20px">
      <div class="card center" style="height:300px"><span class="lab">One colour</span><img src="primary/lockup-stacked-one-colour.svg" style="height:230px"></div>
      <div class="card center" style="height:300px"><span class="lab">Horizontal, with her signature</span><img src="primary/lockup-horizontal-with.svg" style="height:92px"></div>
      <div class="card" style="height:300px;padding:54px 26px 20px"><span class="lab">Favicon (the flask alone, always), then the 16 px at 8x, the avatar</span>
        <div class="fav" style="margin-top:16px">
          <figure><img src="primary/favicon-64.png" width="64" height="64"><figcaption>64</figcaption></figure>
          <figure><img src="primary/favicon-32.png" width="32" height="32"><figcaption>32</figcaption></figure>
          <figure><img src="primary/favicon-16.png" width="16" height="16"><figcaption>16</figcaption></figure>
          <figure><img class="px" src="primary/favicon-16.png" width="112" height="112"><figcaption>16 at 8x</figcaption></figure>
          <figure><img src="primary/avatar-400.png" width="112" height="112" style="border-radius:50%"><figcaption>Avatar</figcaption></figure>
        </div></div>
    </div>
    <div class="shot" style="margin-top:20px"><img src="primary/use-header.png" style="width:100%"></div>
    <p class="lab" style="margin-top:10px">The sticky header on /program/ at 1440 px, as it renders: the flask 34 px tall, her wordmark at the header’s size.</p>
  </section>

  <section class="sec">
    <header><h2><span class="num">02</span>Four ways the door comes in</h2><p>Each one keeps the flask in the full ink line and the strongest colour; the door is thinner, lighter and behind. Ordered from the closest to the primary to the furthest.</p></header>
  </section>
  {''.join(var_block(k, f'2.{i+1}') for i, k in enumerate(ORDER))}

  <section class="sec">
    <header><h2><span class="num">03</span>The rules, and which cut at which size</h2><p>The flask alone up to 96 px. From 96 px the primary can show its view (V2); the door cuts come in only where there is room for them.</p></header>
    <div class="card" style="padding:56px 30px 30px"><span class="lab">The size ladder, true size</span>
      <div class="ladder">
        <figure><img src="primary/favicon-16.png" width="16" height="16"><figcaption><b>16 px</b>the icon, the flask alone</figcaption></figure>
        <figure><img src="primary/header-mark.svg" style="height:24px"><figcaption><b>24 px</b>primary</figcaption></figure>
        <figure><img src="primary/header-mark.svg" style="height:34px"><figcaption><b>34 px</b>primary (the header)</figcaption></figure>
        <figure><img src="primary/mark.svg" style="height:64px"><figcaption><b>64 px</b>primary</figcaption></figure>
        <figure><img src="v2/mark.svg" style="height:128px"><figcaption><b>96 px and up</b>V2, the view inside</figcaption></figure>
        <figure><div style="display:flex;gap:12px;align-items:flex-end"><img src="v1/mark.svg" style="height:120px"><img src="v4/mark.svg" style="height:110px"></div><figcaption><b>120 px and up</b>V1 and V4, where a door belongs</figcaption></figure>
      </div>
    </div>
    <div class="rules">
      <div><b>The flask is the mark</b><span>Every layout has the flask; no layout has the door alone.</span></div>
      <div><b>The door stays behind</b><span>Thinner line, lighter blues, never in front of the flask, never bigger than it.</span></div>
      <div><b>Door from 96 px up</b><span>Below 96 px (and always in the favicon and the header) use the flask alone.</span></div>
      <div><b>One door per layout</b><span>Never V1 and the arch seal side by side; a page gets one door at most.</span></div>
      <div><b>One colour keeps the order</b><span>The flask’s water stays solid, the door’s sea turns to engraved lines, so the flask still leads.</span></div>
    </div>
  </section>

  <section class="sec">
    <header><h2><span class="num">04</span>In use</h2><p>Her guarantee certificate with the arch seal, and the order card on /program/ with the primary. Rendered from the real files; nothing is placed on a page.</p></header>
    <div class="shot"><img src="v4/use-cert.png" style="width:100%"></div>
    <div class="grid" style="grid-template-columns:600px 1fr;margin-top:24px">
      <div class="shot"><img src="primary/use-order.png" style="width:100%;-webkit-mask-image:linear-gradient(#000 78%,transparent);mask-image:linear-gradient(#000 78%,transparent)"></div>
      <div class="grid" style="grid-template-columns:1fr 1fr">
        <div class="card center"><span class="lab">Avatar with the door (V1)</span><img src="v1/avatar-400.png" style="width:220px;border-radius:50%"></div>
        <div class="card center"><span class="lab">Avatar, primary</span><img src="primary/avatar-400.png" style="width:220px;border-radius:50%"></div>
      </div>
    </div>
  </section>

  <div class="rec">
    <div><div class="k">MY RECOMMENDATION</div><h2 style="margin-top:12px">The flask, <em>and the door where it belongs</em></h2>
      <img src="v2/mark-dark.svg" style="height:240px;margin-top:22px"></div>
    <ul>
      <li><b>Primary: the flask</b>, everywhere, at every size; the favicon and the 34 px header are always the flask alone.</li>
      <li><b>Keep V2, the view inside</b>, as the primary’s large cut from 96 px: it is the door’s idea (the view and the arch, reflected in the glass) without changing the silhouette, so nothing ever has to be swapped.</li>
      <li><b>Keep V4, the arch seal</b>, as the one seal and stamp: the certificate, the rubber stamp, stickers. It is the most “her” door and the flask still stands in the middle.</li>
      <li><b>Keep V1, through the door</b>, for the social avatar, stickers and the Day 1 and doors-open slides, from 120 px.</li>
      <li><b>V3, on the sill</b>, only as a wide illustration (an email banner), never as a logo. I’d drop it if the system should stay small.</li>
    </ul>
  </div>
  <div class="foot">Files: <code>tools/offer-art/brand/round2/</code> (<code>primary/</code>, <code>v1/</code> to <code>v4/</code>: mark on cream, on espresso, one colour, the 34 px header cut, seal, stamp; the primary’s lockups, favicon and avatar). Built by <code>round2/build.py</code> and <code>round2/variants.py</code> on round 1’s library; rendered by <code>round2/shoot.js</code>.</div>
</div>
<script>document.fonts.ready.then(()=>Promise.all([...document.images].map(i=>i.complete?0:new Promise(r=>{{i.onload=i.onerror=r}})))).then(()=>document.body.dataset.ready=1)</script>
</body></html>'''
open(os.path.join(R2, 'board.html'), 'w').write(BOARD)
print('built', list(CUTS))
