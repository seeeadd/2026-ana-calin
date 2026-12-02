#!/usr/bin/env python3
"""The Exit Lab brand: three directions, each with its wordmark, logomark, lockups, colours, icons and seals.

    python3 tools/offer-art/brand/build.py
        writes A/ B/ C/ (every SVG), use-stamp-*.html, board-*.html, compare.html
    NODE_PATH=$HOME/AnaVideo/work/node_modules node tools/offer-art/brand/shoot.js
        renders the favicons and avatars (png), the mark in use (header, order card, certificate, stamp)
        and board-A.png, board-B.png, board-C.png, compare.png

Everything is vector drawn here (lib.py, marks.py, system.py). Text is outlined from Ana's own font files; her
sunflower, signature and How We Grow wordmark come from her own assets. Nothing is placed on a page.
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from system import *

DIRS = {
    'A': dict(
        name='The Doorway', it='a door that opens toward you',
        one='A Cycladic door swung open toward you, with her sea and her light on the other side.',
        why=['Every house in her village has this door: a round-topped arch in thick whitewash, painted Greek blue. '
             'Here it stands open toward you. It is the most literal Exit, and the calmest of the three.',
             'The wordmark is Instrument Serif, the face of her pages, kerned by hand. The dot of the i is the same '
             'arched door, small. Large, a blue pot of her sunflowers stands by the step.'],
        details=[('The wall has depth', 'You see the thickness of the whitewash inside the arch, the way Sean asked for doors to open in 3D'),
                 ('Her ink line', 'Every outline is hand-inked with the weight breathing, the same line as her sunflower'),
                 ('Greek blue leads', 'Sunflower is the light through the door; her espresso is the favicon tile')],
        word_note='Instrument Serif, kerned by hand. The dot of the i is a tiny arched door in Greek blue.',
        compact_note='A small italic “The” over “Exit Lab”, for narrow places: phone headers, slide corners.',
        mark_note='Three cuts of one drawing: the scene with her potted sunflower (seals, covers), the door (24 to 128 px), the tile (16 to 64 px).',
        icon_note='A lit doorway on her espresso: the brightest shape is the way out. At 16 px it is an arch of light with a blue door.',
        stamp_ink='#1D4F8C', stamp_name='Greek blue ink',
        seal_style='colour',
    ),
    'B': dict(
        name='The Sunflower Flask', it='How We Grow’s lab',
        one='Her own sunflower, head, stem and leaf, planted in a lab flask of Greek-blue water.',
        why=['Her mark is not redrawn: the head, stem and leaf are her traced How We Grow sunflower. It now grows from a '
             'round lab flask, drawn in the same ink line, so the program reads as hers on sight, and as a lab.',
             'The wordmark is lowercase ExtraBold, like her How We Grow, and the i is a stem with her sunflower for a dot. '
             '“with Ana Calin” is her own signature, in her pink.'],
        details=[('Real glass', 'The water bends the stem where it enters, and the glass carries a white gouache highlight'),
                 ('A sunflower seal', 'The seal’s edge is a ring of petals, so even the certificate is a sunflower'),
                 ('Its own tab', 'Her sunflower on Greek blue, never mistaken for the How We Grow sunflower on yellow or The Exit Plan’s cartoon')],
        word_note='Manrope ExtraBold, lowercase like How We Grow, tracked tight. The i is a stem; her sunflower is its dot.',
        compact_note='Two lines, “the exit” over “lab”, the same build as her How We Grow, for square places.',
        mark_note='Two cuts: her whole mark in the flask (seals, covers, stamps), and the head resting in the flask’s mouth (header and lockups).',
        icon_note='Her sunflower over a white flask on Greek blue. Below 32 px the face drops and the yellow flower carries it.',
        stamp_ink='#C8146F', stamp_name='her pink ink',
        seal_style='colour',
    ),
    'C': dict(
        name='The Lab Block', it='a sister to How We Grow',
        one='A light “the exit” over a heavy “lab” block, built exactly like her How We Grow wordmark.',
        why=['Built the way her parent brand is built: a light line over heavy letters knocked out of a block, flush to '
             'its top and sides like “grow”. Put next to How We Grow it reads as one family.',
             'The “lab” letters are drawn for this: heavy and condensed to sit beside “grow”, and their counters are tiny '
             'Greek doorways. The block is her espresso, not black.'],
        details=[('Family first', 'How We Grow and The Exit Lab side by side read as one house'),
                 ('Custom letters', '“lab” is drawn, not typed: the counters of a and b are arched doors'),
                 ('The risk', 'It reads as a sub-brand more than its own logo, and the mark is type: at 16 px “lab” only just holds')],
        word_note='“the exit” in Manrope Light set to the block’s width; “lab” drawn by hand, flush to the block like “grow”.',
        compact_note='One line, “the exit” and a small block, for headers and running text.',
        mark_note='The block is the mark. The seal sets it inside a ring for certificates and stamps.',
        icon_note='“lab” in sunflower on espresso. Readable at 32 px; at 16 px it is a shape more than a word.',
        stamp_ink='#2B1F12', stamp_name='espresso ink',
        seal_style='colour',
    ),
}

def out(d, name, content):
    os.makedirs(os.path.join(HERE, d), exist_ok=True)
    open(os.path.join(HERE, d, name), 'w').write(content)

def W(item, pad=0.04, h=None, bg=None, title='The Exit Lab'):
    """item = (body, box) or (body, box, defs)"""
    if len(item) == 3:
        body, box, defs = item
    else:
        (body, box), defs = item, ''
    return wrap_svg((body, box), pad, h=h, bg=bg, title=title, defs=defs)

C_ = pal('cream', {})
K_ = pal('dark', {})
S_ = pal('sun', {})
M_ = mono(INK, CREAM)
MR = mono(CREAM, ESP)
MB = mono(BLUE, CREAM)

manifest = {}
for d in 'ABC':
    f = {}
    # ---- marks ----
    if d == 'C':
        for nm, p in (('mark', C_), ('mark-dark', K_), ('mark-one-colour', M_)):
            b, (w, h) = C_block(p)
            f[nm] = W((b, (0, 0, w, h)), 0, h=300)
        f['mark-large'] = f['mark']
    else:
        big = 'scene' if d == 'A' else 'tall'
        for nm, p, tier in (('mark', C_, 'mark'), ('mark-large', C_, big), ('mark-dark', K_, 'mark'),
                            ('mark-large-dark', K_, big), ('mark-one-colour', M_, big), ('mark-one-colour-small', M_, 'mark')):
            b, box, defs = mark_item(d, p, tier)
            f[nm] = W((b, box, defs), 0.02, h=400)
    # ---- wordmarks ----
    f['wordmark'] = W(word_item(d, C_, 100), 0.01, h=120)
    f['wordmark-dark'] = W(word_item(d, K_, 100), 0.01, h=120)
    f['wordmark-compact'] = W(word_item(d, C_, 100, compact=True), 0.01, h=200)
    # ---- lockups ----
    f['lockup-horizontal'] = W(lockup_h(d, C_, 100), 0.02, h=120)
    f['lockup-horizontal-with'] = W(lockup_h(d, C_, 100, sub='with'), 0.02, h=120)
    f['lockup-horizontal-dark'] = W(lockup_h(d, K_, 100), 0.02, h=120)
    f['lockup-horizontal-sun'] = W(lockup_h(d, S_, 100), 0.02, h=120)
    f['lockup-horizontal-one-colour'] = W(lockup_h(d, M_, 100), 0.02, h=120)
    f['lockup-horizontal-reversed'] = W(lockup_h(d, MR, 100), 0.02, h=120)
    f['lockup-horizontal-blue'] = W(lockup_h(d, MB, 100), 0.02, h=120)
    f['lockup-stacked'] = W(lockup_v(d, C_, 300), 0.03, h=420)
    f['lockup-stacked-dark'] = W(lockup_v(d, K_, 300), 0.03, h=420)
    f['lockup-stacked-sun'] = W(lockup_v(d, S_, 300), 0.03, h=420)
    f['lockup-stacked-one-colour'] = W(lockup_v(d, M_, 300), 0.03, h=420)
    f['lockup-stacked-reversed'] = W(lockup_v(d, MR, 300), 0.03, h=420)
    f['lockup-stacked-hwg'] = W(lockup_v(d, C_, 300, sub='hwg'), 0.03, h=420)
    f['cobrand'] = W(cobrand(d, C_, 100), 0.02, h=120)
    f['cobrand-dark'] = W(cobrand(d, K_, 100), 0.02, h=120)
    # ---- seals ----
    f['seal'] = W(seal(d, C_, 'colour'), 0.005, h=400)
    f['seal-foil'] = W(seal(d, C_, 'foil'), 0.005, h=400)
    f['stamp'] = W(seal(d, dict(C_, text=INK), 'mono'), 0.005, h=400)
    f['stamp-ink'] = W(seal(d, dict(C_, text=DIRS[d]['stamp_ink']), 'mono'), 0.005, h=400)
    f['stamp-lockup-ink'] = W(lockup_h(d, mono(DIRS[d]['stamp_ink'], 'none'), 100), 0.02, h=120)
    # ---- icons ----
    b, box = icon(d)
    f['favicon'] = svg((0, 0, 64, 64), b, 64, 64)
    b16, _ = icon(d, face=False)
    f['favicon-small'] = svg((0, 0, 64, 64), b16, 16, 16)
    f['avatar'] = W(avatar(d), 0, h=400)
    # ---- the page header at its real size: mark 34 px, wordmark at the header's 23 px ----
    if d == 'C':
        f['header-lockup'] = W((C_inline(C_, 30.0)[0], C_inline(C_, 30.0)[1]), 0, h=30)
    else:
        b, box, defs = mark_item(d, C_, 'mark')
        f['header-mark'] = W((b, box, defs), 0, h=34)
        wb, wbox = word_item(d, C_, 25 if d == 'A' else 21.5)
        f['header-word'] = W((wb, wbox), 0, h=wbox[3])
    for nm, s in f.items():
        out(d, nm + '.svg', s)
    manifest[d] = sorted(n + '.svg' for n in f)
json.dump(manifest, open(os.path.join(HERE, 'files.json'), 'w'), indent=1)

# =====================================================================================
# the rubber stamp scene (rendered by shoot.js into X/use-stamp.png)
# =====================================================================================
STAMP_HTML = '''<!doctype html><html><head><meta charset="utf-8"><title>Stamp {d}</title>
<style>
@font-face{{font-family:'Hand';src:url(/assets/fonts/g/nothing-you-could-do-normal-ee8741.woff2) format('woff2')}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#ddd}}
#s{{position:relative;width:1200px;height:800px;overflow:hidden;background:#B58A5A url(/tools/film/tex/kraft.webp) center/cover}}
#s::after{{content:"";position:absolute;inset:0;background:radial-gradient(120% 90% at 40% 40%,transparent 55%,rgba(60,35,10,.28));pointer-events:none}}
.card{{position:absolute;left:640px;top:96px;width:470px;height:600px;background:#FBF4E6 url(/tools/film/tex/paper-cream.webp) center/cover;
  transform:rotate(4.5deg);box-shadow:0 2px 2px rgba(60,35,10,.18),0 26px 40px -20px rgba(60,35,10,.55)}}
.card::before{{content:"";position:absolute;left:0;right:0;top:0;height:120px;background:linear-gradient(rgba(255,255,255,.18),transparent)}}
.hole{{position:absolute;left:50%;top:30px;width:22px;height:22px;margin-left:-11px;border-radius:50%;background:#9C7448;box-shadow:inset 0 2px 3px rgba(0,0,0,.35)}}
.ink{{position:absolute;mix-blend-mode:multiply}}
.ink img{{display:block;width:100%;filter:url(#inkf)}}
.note{{position:absolute;font:34px/1.1 'Hand',cursive;color:#3D332E;transform:rotate(-3deg)}}
.rule{{position:absolute;left:44px;right:44px;height:1.5px;background:rgba(43,31,18,.28)}}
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
<div id="s">
  <div class="ink" style="left:92px;top:118px;width:470px;transform:rotate(-8deg);opacity:.92"><img src="{d}/stamp-ink.svg"></div>
  <div class="card"><i class="hole"></i>
    <div class="ink" style="left:54px;top:120px;width:362px;transform:rotate(-1.5deg)"><img src="{d}/stamp-lockup-ink.svg"></div>
    <i class="rule" style="top:300px"></i><i class="rule" style="top:360px"></i><i class="rule" style="top:420px"></i>
    <div class="note" style="left:60px;top:254px">Day 1 · Jan 5</div>
    <div class="ink" style="left:262px;top:430px;width:150px;transform:rotate(9deg);opacity:.85"><img src="{d}/stamp-ink.svg"></div>
  </div>
</div>
<script>document.fonts.ready.then(()=>Promise.all([...document.images].map(i=>i.complete?0:new Promise(r=>{{i.onload=i.onerror=r}})))).then(()=>document.body.dataset.ready=1)</script>
</body></html>'''
for i, d in enumerate('ABC'):
    open(os.path.join(HERE, f'use-stamp-{d}.html'), 'w').write(STAMP_HTML.format(d=d, seed=11 + i, seed2=5 + i))

# =====================================================================================
# boards
# =====================================================================================
CSS = '''
@font-face{font-family:'Instrument Serif';src:url(/assets/fonts/g/instrument-serif-normal-c008db.woff2) format('woff2')}
@font-face{font-family:'Instrument Serif';font-style:italic;src:url(/assets/fonts/g/instrument-serif-italic-26082c.woff2) format('woff2')}
@font-face{font-family:'Manrope';src:url(/assets/fonts/g/manrope-normal-b222d8.woff2) format('woff2');font-weight:200 800}
:root{--sun:#FFD400;--ink:#1A1412;--ink2:#3D332E;--ink3:#7A6A60;--esp:#2B1F12;--cream:#FFF8EE;--paper:#FFFCF7;--line:#E6DCCD;
  --blue:#1B63A9;--pink:#D81B6E;--sand:#F4EDE2}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#E9E2D6;font-family:Manrope,sans-serif;color:var(--ink);-webkit-font-smoothing:antialiased}
.sheet{width:1600px;padding:72px 80px 64px;background:#F7F1E7;position:relative}
.sheet::after{content:"";position:absolute;inset:0;background:url(/img/vip/paint/tx-grain.webp);background-size:600px;opacity:.13;mix-blend-mode:multiply;pointer-events:none}
.kick{font:800 12.5px Manrope;letter-spacing:.22em;text-transform:uppercase;color:var(--pink)}
h1{font:400 92px/.95 'Instrument Serif',serif;letter-spacing:-.025em;margin-top:14px}
h1 em{font-style:italic;color:var(--blue)}
h2{font:400 44px/1 'Instrument Serif',serif;letter-spacing:-.015em}
h2 em{font-style:italic;color:var(--blue)}
.sec{margin-top:64px}
.sec>header{display:flex;align-items:baseline;justify-content:space-between;gap:40px;padding-bottom:18px;border-bottom:1.5px solid #E2D6C4;margin-bottom:24px}
.sec>header p{font:500 16px/1.5 Manrope;color:var(--ink3);max-width:640px;text-align:right}
.num{font:400 22px 'Instrument Serif',serif;color:#B9A88C;margin-right:14px}
.lab{font:700 12px Manrope;color:var(--ink3);letter-spacing:.02em}
.note{font:500 14.5px/1.5 Manrope;color:var(--ink2);margin-top:12px}
.note b{color:var(--ink)}
.card{position:relative;border-radius:22px;background:var(--paper);box-shadow:0 0 0 1px var(--line) inset,0 18px 30px -26px rgba(70,45,20,.45);padding:22px}
.card.dk{background:var(--esp);box-shadow:0 18px 30px -24px rgba(40,25,10,.6)}
.card.sn{background:var(--sun)}
.card.bl{background:#1B63A9}
.card .lab{position:absolute;left:20px;top:18px}
.card.dk .lab{color:#BCA886}
.card.bl .lab{color:#CFE0F2}
.center{display:grid;place-items:center}
img{display:block}
.grid{display:grid;gap:20px}
.intro{display:grid;grid-template-columns:1fr 560px;gap:60px;align-items:end;padding-bottom:40px;border-bottom:1.5px solid #E2D6C4}
.intro .one{font:italic 400 34px/1.15 'Instrument Serif',serif;color:var(--ink2);margin-top:22px;max-width:760px}
.intro .why p{font:500 17px/1.6 Manrope;color:var(--ink2)}
.intro .why p+p{margin-top:12px}
.det{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:28px}
.det div{border-top:2px solid var(--ink);padding-top:12px}
.det b{display:block;font:800 15px Manrope;margin-bottom:4px}
.det span{font:500 14.5px/1.5 Manrope;color:var(--ink2)}
.hero{display:grid;grid-template-columns:1fr 470px;gap:20px;margin-top:40px}
.hero .card{height:640px}
.px{image-rendering:pixelated}
.fav{display:flex;align-items:flex-end;gap:26px}
.fav figure{display:flex;flex-direction:column;align-items:center;gap:8px}
.fav figcaption{font:700 11.5px Manrope;color:var(--ink3)}
.tabs{border-radius:12px;background:#E3DDD4;padding:9px 9px 0;display:flex;gap:6px}
.tabs.dk{background:#24201C}
.tab{height:36px;border-radius:10px 10px 0 0;background:#FFFDF8;display:flex;align-items:center;gap:9px;padding:0 13px;font:600 13.5px Manrope;color:var(--ink2);width:200px;white-space:nowrap}
.tab.off{background:transparent;color:#7d756c;width:160px}
.tabs.dk .tab{background:#3A3531;color:#EEE}
.tabs.dk .tab.off{background:transparent;color:#9a928a}
.tab img{width:16px;height:16px}
.use img{width:100%;border-radius:14px}
.shot{border-radius:16px;overflow:hidden;box-shadow:0 0 0 1px var(--line),0 22px 36px -26px rgba(70,45,20,.55)}
.foot{margin-top:56px;padding-top:18px;border-top:1.5px solid #E2D6C4;font:500 14px/1.6 Manrope;color:var(--ink3)}
.foot code{font:600 13px ui-monospace,Menlo,monospace;color:var(--ink2)}
'''

def board(d):
    D = DIRS[d]
    big = 'mark-large'
    fav_note = D['icon_note']
    wide_word = d != 'C'
    hero_left = f'<img src="{d}/lockup-stacked.svg" style="height:{500 if d!="C" else 470}px">'
    hero_right = f'<img src="{d}/lockup-stacked-dark.svg" style="height:{430 if d!="C" else 400}px">'
    # marks row
    if d == 'C':
        marks = f'''
      <div class="card center" style="height:330px"><span class="lab">The block</span><img src="C/mark.svg" style="height:190px"></div>
      <div class="card center" style="height:330px"><span class="lab">The seal</span><img src="C/seal.svg" style="height:270px"></div>
      <div class="card dk center" style="height:330px"><span class="lab">On her dark</span><img src="C/mark-dark.svg" style="height:190px"></div>'''
    else:
        marks = f'''
      <div class="card center" style="height:330px"><span class="lab">Large: covers, seals, stamps</span><img src="{d}/mark-large.svg" style="height:{232 if d=="A" else 262}px;margin-top:16px"></div>
      <div class="card center" style="height:330px"><span class="lab">The mark: 24 to 128 px</span><img src="{d}/mark.svg" style="height:{220 if d=="A" else 244}px;margin-top:16px"></div>
      <div class="card dk center" style="height:330px"><span class="lab">On her dark</span><img src="{d}/mark-dark.svg" style="height:{220 if d=="A" else 244}px;margin-top:16px"></div>'''
    header_img = f'{d}/use-header.png'
    sh = 250 if d != 'C' else 222
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>The Exit Lab · Direction {d} · {D["name"]}</title>
<style>{CSS}</style></head><body>
<div class="sheet" id="sheet">
  <div class="intro">
    <div>
      <div class="kick">The Exit Lab · brand direction {d}</div>
      <h1>{D["name"]}, <em>{D["it"]}</em></h1>
      <p class="one">{D["one"]}</p>
    </div>
    <div class="why">{''.join(f'<p>{p}</p>' for p in D["why"])}</div>
  </div>
  <div class="det">{''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in D["details"])}</div>

  <div class="hero">
    <div class="card center"><span class="lab">Primary, stacked · on cream</span>{hero_left}</div>
    <div class="card dk center"><span class="lab">On her espresso</span>{hero_right}</div>
  </div>

  <section class="sec">
    <header><h2><span class="num">01</span>The wordmark</h2><p>{D["word_note"]}</p></header>
    <div class="grid" style="grid-template-columns:1.35fr 1fr">
      <div class="card center" style="height:300px"><span class="lab">Primary</span><img src="{d}/wordmark.svg" style="{'width:640px' if d!='C' else 'height:96px'}"></div>
      <div class="card center" style="height:300px"><span class="lab">Compact</span><img src="{d}/wordmark-compact.svg" style="height:{170 if d!='C' else 230}px"></div>
    </div>
    <p class="note" style="margin-top:14px"><b>Compact:</b> {D["compact_note"]}</p>
    <div class="grid" style="grid-template-columns:1fr 1fr;margin-top:20px">
      <div class="card center" style="height:250px"><span class="lab">With Ana</span><img src="{d}/lockup-horizontal-with.svg" style="height:{110 if d!='C' else 96}px"></div>
      <div class="card center" style="height:250px"><span class="lab">With How We Grow, her parent brand</span><img src="{d}/cobrand.svg" style="height:{92 if d!='C' else 92}px"></div>
    </div>
    <p class="note"><b>How the names sit:</b> “with Ana Calin” sits under the name in {'her italic serif' if d=='A' else ('her own signature' if d=='B' else 'Manrope')}, at about a quarter of its size. How We Grow never merges into the mark: it stands to the left as her parent brand, after a hairline, on the certificate, the workbook and the receipt.</p>
  </section>

  <section class="sec">
    <header><h2><span class="num">02</span>The logomark</h2><p>{D["mark_note"]}</p></header>
    <div class="grid" style="grid-template-columns:1fr 1fr 1fr">{marks}</div>
    <div class="grid" style="grid-template-columns:1.1fr 1fr;margin-top:20px">
      <div class="card" style="height:330px;padding:56px 30px 26px">
        <span class="lab">Favicon and app icon, true size, then the 16 px enlarged</span>
        <div class="fav" style="margin-top:14px">
          <figure><img src="{d}/favicon-64.png" width="64" height="64"><figcaption>64</figcaption></figure>
          <figure><img src="{d}/favicon-32.png" width="32" height="32"><figcaption>32</figcaption></figure>
          <figure><img src="{d}/favicon-16.png" width="16" height="16"><figcaption>16</figcaption></figure>
          <figure><img class="px" src="{d}/favicon-16.png" width="128" height="128"><figcaption>16 px, at 8x</figcaption></figure>
          <figure><img src="{d}/avatar-400.png" width="128" height="128" style="border-radius:50%"><figcaption>Social avatar</figcaption></figure>
        </div>
        <p class="note" style="max-width:640px">{fav_note}</p>
      </div>
      <div class="card" style="height:330px;padding:56px 26px 26px">
        <span class="lab">In the browser tab</span>
        <div class="tabs" style="margin-top:12px"><span class="tab"><img src="{d}/favicon-16.png">The Exit Lab</span><span class="tab off"><img src="/img/fav/favicon-32.png">The Exit Plan</span><span class="tab off"><img src="/img/mark.png">How We Grow</span></div>
        <div class="tabs dk" style="margin-top:14px"><span class="tab"><img src="{d}/favicon-16.png">The Exit Lab</span><span class="tab off"><img src="/img/fav/favicon-32.png">The Exit Plan</span><span class="tab off"><img src="/img/mark.png">How We Grow</span></div>
        <p class="note">Beside her other two tabs, The Exit Plan (her cartoon) and How We Grow (her sunflower), in a light and a dark browser.</p>
      </div>
    </div>
  </section>

  <section class="sec">
    <header><h2><span class="num">03</span>Lockups and colour</h2><p>Horizontal for headers, receipts and emails; stacked for covers, slides and squares. Cream, her espresso, her sunflower, and one colour for print and stamps.</p></header>
    <div class="grid" style="grid-template-columns:repeat(3,1fr)">
      <div class="card center" style="height:220px"><span class="lab">On cream</span><img src="{d}/lockup-horizontal.svg" style="height:{86 if d!='C' else 70}px"></div>
      <div class="card dk center" style="height:220px"><span class="lab">On espresso</span><img src="{d}/lockup-horizontal-dark.svg" style="height:{86 if d!='C' else 70}px"></div>
      <div class="card sn center" style="height:220px"><span class="lab">On sunflower</span><img src="{d}/lockup-horizontal-sun.svg" style="height:{86 if d!='C' else 70}px"></div>
      <div class="card center" style="height:220px"><span class="lab">One colour, ink</span><img src="{d}/lockup-horizontal-one-colour.svg" style="height:{86 if d!='C' else 70}px"></div>
      <div class="card dk center" style="height:220px"><span class="lab">One colour, reversed</span><img src="{d}/lockup-horizontal-reversed.svg" style="height:{86 if d!='C' else 70}px"></div>
      <div class="card center" style="height:220px"><span class="lab">One colour, Greek blue</span><img src="{d}/lockup-horizontal-blue.svg" style="height:{86 if d!='C' else 70}px"></div>
    </div>
    <div class="grid" style="grid-template-columns:repeat(4,1fr);margin-top:20px">
      <div class="card center" style="height:330px"><span class="lab">Stacked, cream</span><img src="{d}/lockup-stacked.svg" style="height:{sh}px;margin-top:14px"></div>
      <div class="card sn center" style="height:330px"><span class="lab">Stacked, sunflower</span><img src="{d}/lockup-stacked-sun.svg" style="height:{sh}px;margin-top:14px"></div>
      <div class="card center" style="height:330px"><span class="lab">Stacked, one colour</span><img src="{d}/lockup-stacked-one-colour.svg" style="height:{sh}px;margin-top:14px"></div>
      <div class="card dk center" style="height:330px"><span class="lab">Stacked, reversed</span><img src="{d}/lockup-stacked-reversed.svg" style="height:{sh}px;margin-top:14px"></div>
    </div>
  </section>

  <section class="sec">
    <header><h2><span class="num">04</span>Clear space and minimum size</h2><p>Keep the space of one <b>x</b> clear all round. Below the minimum, switch to the next cut rather than shrinking.</p></header>
    <div class="grid" style="grid-template-columns:1.4fr 1fr">
      <div class="card center" style="height:340px"><span class="lab">Clear space</span><img src="{d}/clearspace.svg" style="height:{250 if d!='C' else 285}px"></div>
      <div class="card" style="height:340px;padding:60px 30px 26px"><span class="lab">Minimum size</span><img src="{d}/minsize.svg" style="width:100%"></div>
    </div>
  </section>

  <section class="sec">
    <header><h2><span class="num">05</span>In use</h2><p>Rendered from the real pages: the sticky header on /program/ at its 34 px, the order card, her guarantee certificate, and a rubber stamp on kraft and a card. Nothing is placed on a page.</p></header>
    <div class="shot"><img src="{header_img}" style="width:100%"></div>
    <p class="lab" style="margin-top:10px">The sticky header on /program/, at 1440 px, as it renders (mark 34 px tall).</p>
    <div class="grid" style="grid-template-columns:600px 1fr;margin-top:24px">
      <div><div class="shot"><img src="{d}/use-order.png" style="width:100%;-webkit-mask-image:linear-gradient(#000 78%,transparent);mask-image:linear-gradient(#000 78%,transparent)"></div><p class="lab" style="margin-top:10px">The order card on /program/, under her How We Grow head.</p></div>
      <div><div class="shot"><img src="{d}/use-stamp.png" style="width:100%"></div><p class="lab" style="margin-top:10px">Rubber stamp, {D["stamp_name"]}, on kraft and on a card.</p></div>
    </div>
    <div class="shot" style="margin-top:24px"><img src="{d}/use-cert.png" style="width:100%"></div>
    <p class="lab" style="margin-top:10px">Her My First Sale Guarantee certificate (mock 07), with this direction’s seal and wordmark.</p>
  </section>

  <div class="foot">Files: <code>tools/offer-art/brand/{d}/</code> (every SVG: marks, wordmarks, lockups in every colour, seal, foil seal, stamp, favicon, avatar, header cuts). Built by <code>build.py</code> from <code>lib.py</code>, <code>marks.py</code>, <code>system.py</code>; rendered by <code>shoot.js</code>. Text outlined from her own font files; her sunflower, signature and How We Grow wordmark from her own assets.</div>
</div>
<script>document.fonts.ready.then(()=>Promise.all([...document.images].map(i=>i.complete?0:new Promise(r=>{{i.onload=i.onerror=r}})))).then(()=>document.body.dataset.ready=1)</script>
</body></html>'''

# ---------- clear space and minimum size diagrams ----------
def clearspace(d):
    p = C_
    if d == 'C':
        b, box = C_stack(p)
        unit = box[2] * 0.2           # x = the width of the l's stem, rounded: a fifth of the block width
        xlab = 'x = the height of “the exit”'
        unit = box[3] * 0.16
    else:
        b, box, defs = lockup_h(d, p, 100)
        unit = 0.72 * 66 if d == 'A' else 0.54 * 50    # x = the cap height (A) / the x-height (B)
        xlab = 'x = the height of the E' if d == 'A' else 'x = the height of the x'
    defs = '' if d == 'C' else defs
    x, y, w, h = box
    u = unit
    pad = u * 1.0
    vb = (x - pad - u * 0.9, y - pad - u * 0.9, w + 2 * pad + u * 1.8, h + 2 * pad + u * 1.8)
    dash = f'stroke="{PINK_INK}" stroke-width="{u*0.035:.2f}" stroke-dasharray="{u*0.12:.2f} {u*0.1:.2f}" fill="none"'
    ls = max(u * 0.34, h * 0.05)
    lab_d, lw, _ = text_d(MAN(700), xlab, ls, x + w / 2, y + h + pad + ls * 1.8, anchor='middle')
    xs = [f'<rect x="{x-pad:.2f}" y="{y-pad:.2f}" width="{w+2*pad:.2f}" height="{h+2*pad:.2f}" {dash}/>',
          f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" stroke="{PINK_INK}" stroke-width="{u*0.02:.2f}" fill="none" opacity=".5"/>']
    for cx, cy in ((x - pad / 2, y + h / 2), (x + w + pad / 2, y + h / 2), (x + w / 2, y - pad / 2)):
        xs.append(f'<rect x="{cx-u/2:.2f}" y="{cy-u/2:.2f}" width="{u:.2f}" height="{u:.2f}" fill="{PINK_INK}" opacity=".14"/>')
        xd, _, _ = text_d(SERIF_I, 'x', u * 0.75, cx, cy + u * 0.18, anchor='middle')
        xs.append(f'<path d="{xd}" fill="{PINK_INK}"/>')
    body = ''.join(xs) + b + f'<path d="{lab_d}" fill="{INK3}"/>'
    return svg(vb, body, 300 * vb[2] / vb[3], 300, defs=defs)

def minsize(d):
    """the cuts and their minimum sizes, drawn at those sizes on a 1:1 px scale"""
    p = C_
    rows = []
    yy = 0
    Wd = 560
    items = []
    if d == 'C':
        items = [('Stacked', 'C_stack', 48, '48 px wide · 14 mm'), ('One line', 'C_inline', 18, '18 px tall · 5 mm'),
                 ('Icon', 'icon', 16, '16 px')]
    elif d == 'B':
        items = [('Horizontal lockup', 'h', 28, '28 px tall · 8 mm'), ('Stacked lockup', 'v', 80, '80 px wide · 22 mm'),
                 ('Mark', 'm', 28, '28 px tall · 8 mm'), ('Icon', 'icon', 16, '16 px (below 28 px, use the icon)')]
    else:
        items = [('Horizontal lockup', 'h', 24, '24 px tall · 7 mm'), ('Stacked lockup', 'v', 72, '72 px wide · 20 mm'),
                 ('Mark', 'm', 20, '20 px tall · 6 mm'), ('Icon', 'icon', 16, '16 px')]
    parts = []
    for name, kind, size, label in items:
        if kind == 'h':
            b, box, defs = lockup_h(d, p, 100)
            g, (gw, gh) = place(b, box, 210, yy, h=size)
        elif kind == 'v':
            b, box, defs = lockup_v(d, p, 300, sub=None)
            g, (gw, gh) = place(b, box, 210, yy, w=size)
        elif kind == 'm':
            b, box, defs = mark_item(d, p, 'mark')
            g, (gw, gh) = place(b, box, 210, yy, h=size)
        elif kind == 'C_stack':
            b, box = C_stack(p); defs = ''
            g, (gw, gh) = place(b, box, 210, yy, w=size)
        elif kind == 'C_inline':
            b, box = C_inline(p); defs = ''
            g, (gw, gh) = place(b, box, 210, yy, h=size)
        else:
            b, box = icon(d); defs = ''
            g, (gw, gh) = place(b, box, 210, yy, h=size)
        n1, _, _ = text_d(MAN(800), name, 14, 0, yy + min(gh, 40) / 2 + 5)
        n2, _, _ = text_d(MAN(600), label, 13, 360, yy + min(gh, 40) / 2 + 5)
        parts.append(f'<defs>{defs}</defs>' + g + f'<path d="{n1}" fill="{INK}"/><path d="{n2}" fill="{INK3}"/>')
        parts.append(f'<rect x="0" y="{yy+gh+12:.1f}" width="{Wd}" height="1" fill="#E2D6C4"/>')
        yy += gh + 26
    return svg((0, -4, Wd, yy + 4), ''.join(parts), Wd, yy + 8)

for d in 'ABC':
    out(d, 'clearspace.svg', clearspace(d))
    out(d, 'minsize.svg', minsize(d))
    open(os.path.join(HERE, f'board-{d}.html'), 'w').write(board(d))

# =====================================================================================
# comparison sheet
# =====================================================================================
REC = dict(
    pick='B', name='The Sunflower Flask',
    why=['It is the only one built from what she already owns: her sunflower is already the How We Grow mark her '
         'readers know, so The Exit Lab is hers on sight, and the flask says “lab” in one look. Nothing to explain.',
         'It works the whole way down and up: her sunflower on Greek blue holds at 16 px and never gets mistaken for the '
         'How We Grow tab; the sunflower-edged seal makes the certificate and the stamps; a sunflower in a flask is the '
         'sticker, the pin and the mug people actually keep.',
         'It carries the fun Sean asked for on the page without going cheap: her own ink line, real glass, her signature.'],
    keep='Second choice: A, the doorway, if Sean wants the calmer, more premium read; its arched door also works as a picture inside the program (a slide, a sticker) whichever mark wins. C only if Ana wants The Exit Lab to read as a How We Grow sub-brand rather than its own name.'
)
COMPARE = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>The Exit Lab · three brand directions</title>
<style>{CSS}
.cols{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:36px}}
.col{{display:flex;flex-direction:column;gap:16px}}
.col h3{{font:400 38px/1 'Instrument Serif',serif;letter-spacing:-.01em}}
.col h3 em{{font-style:italic;color:var(--blue)}}
.col .k{{font:800 12px Manrope;letter-spacing:.2em;color:var(--pink)}}
.col p.o{{font:500 15.5px/1.5 Manrope;color:var(--ink2);min-height:70px}}
.col .card{{height:340px}}
.mini{{display:flex;align-items:flex-end;gap:16px}}
.pc{{display:grid;grid-template-columns:auto 1fr;gap:4px 14px;font:500 14px/1.45 Manrope;color:var(--ink2)}}
.pc b{{font-weight:800;color:var(--ink)}}
.rec{{margin-top:44px;display:grid;grid-template-columns:380px 1fr;gap:40px;align-items:center;background:var(--esp);color:#F6E7C1;border-radius:26px;padding:40px 44px}}
.rec h2{{color:#FFF8EE;font-size:56px}}
.rec h2 em{{color:var(--sun)}}
.rec p{{font:500 16.5px/1.6 Manrope;color:#EADBC0}}
.rec p+p{{margin-top:10px}}
.rec .k{{font:800 12.5px Manrope;letter-spacing:.22em;color:var(--sun)}}
.rec .keep{{margin-top:16px;padding-top:14px;border-top:1px solid rgba(246,231,193,.25);color:#CDBBA2;font-size:15px}}
.hdr{{border-radius:12px;overflow:hidden;box-shadow:0 0 0 1px var(--line)}}
</style></head><body>
<div class="sheet" id="sheet">
  <div class="kick">The Exit Lab · the brand, first round</div>
  <h1>Three directions, <em>side by side</em></h1>
  <p class="one" style="font:italic 400 30px/1.2 'Instrument Serif',serif;color:var(--ink2);margin-top:18px;max-width:1100px">Each one is a full system: wordmark, mark, lockups, colours, favicon, seal and stamp. The boards hold the detail; this sheet holds the decision.</p>
  <div class="cols">
''' + ''.join(f'''
    <div class="col">
      <span class="k">DIRECTION {d}</span>
      <h3>{DIRS[d]["name"]}, <em>{DIRS[d]["it"]}</em></h3>
      <p class="o">{DIRS[d]["one"]}</p>
      <div class="card center"><img src="{d}/lockup-stacked.svg" style="height:{ {'A':270,'B':300,'C':250}[d] }px"></div>
      <div class="hdr"><img src="{d}/use-header-crop.png" style="width:100%"></div>
      <div class="card" style="height:auto;padding:18px 20px"><div class="mini">
        <img src="{d}/favicon-64.png" width="64" height="64"><img src="{d}/favicon-32.png" width="32" height="32"><img src="{d}/favicon-16.png" width="16" height="16">
        <img src="{d}/seal.svg" style="height:120px;margin-left:auto"><img src="{d}/stamp-ink.svg" style="height:120px">
      </div></div>
      <div class="pc">{''.join(f'<b>{a}</b><span>{b}</span>' for a, b in DIRS[d]["details"])}</div>
    </div>''' for d in 'ABC') + f'''
  </div>
  <div class="rec">
    <div><div class="k">MY RECOMMENDATION</div><h2 style="margin-top:12px">Direction {REC["pick"]}, <em>{REC["name"]}</em></h2>
      <img src="{REC["pick"]}/mark-large-dark.svg" style="height:230px;margin-top:26px"></div>
    <div>{''.join(f'<p>{p}</p>' for p in REC["why"])}<p class="keep">{REC["keep"]}</p></div>
  </div>
  <div class="foot">Boards: <code>board-A.png</code>, <code>board-B.png</code>, <code>board-C.png</code> (and their HTML). Files per direction in <code>A/</code>, <code>B/</code>, <code>C/</code>. Nothing is placed on a page yet.</div>
</div>
<script>document.fonts.ready.then(()=>Promise.all([...document.images].map(i=>i.complete?0:new Promise(r=>{{i.onload=i.onerror=r}})))).then(()=>document.body.dataset.ready=1)</script>
</body></html>'''
open(os.path.join(HERE, 'compare.html'), 'w').write(COMPARE)

# a compact reference sheet per direction to attach to Gemini (the boards are too tall to attach well)
SW = {'A': [('Greek blue', BLUE), ('Sunflower', SUN), ('Espresso', ESP), ('Cream', CREAM), ('Ink', INK)],
      'B': [('Sunflower', SUN2), ('Greek blue', BLUE), ('Ink', INK), ('Cream', CREAM), ('Pink (signature)', PINK_INK)],
      'C': [('Espresso', ESP), ('Sunflower', SUN), ('Cream', CREAM), ('Ink', INK)]}
SPELL = {'A': 'Spelled exactly: “The Exit Lab” and “with Ana Calin”; on the seal “THE EXIT LAB” and “WITH ANA CALIN”.',
         'B': 'Spelled exactly, lowercase: “the exit lab”, then “with” and her signature “Ana Calin”; on the seal “THE EXIT LAB” and “HOW WE GROW”.',
         'C': 'Spelled exactly, lowercase: “the exit” over “lab”, and “with Ana Calin”; on the seal “THE EXIT LAB” and “WITH ANA CALIN”.'}
for d in 'ABC':
    sw = ''.join(f'<div class="sw"><i style="background:{c}"></i><b>{n}</b><span>{c}</span></div>' for n, c in SW[d])
    REF = f'''<!doctype html><html><head><meta charset="utf-8"><title>Gemini reference {d}</title><style>{CSS}
#ref{{width:2000px;height:1250px;background:#FFF8EE;position:relative;padding:70px 80px;display:grid;grid-template-columns:820px 1fr;gap:60px}}
.cell{{background:#fff;border-radius:22px;box-shadow:0 0 0 1px var(--line) inset;display:grid;place-items:center;position:relative}}
.cell .lab{{position:absolute;left:20px;top:16px;font-size:15px}}
.sw{{display:flex;align-items:center;gap:12px;font:700 17px Manrope}} .sw i{{width:34px;height:34px;border-radius:8px;box-shadow:0 0 0 1px rgba(0,0,0,.12) inset}} .sw span{{font-weight:600;color:var(--ink3)}}
</style></head><body><div id="ref">
  <div class="cell"><span class="lab">THE MARK AND NAME, EXACT (stacked lockup)</span><img src="{d}/lockup-stacked.svg" style="height:{820 if d!='C' else 700}px;max-width:720px"></div>
  <div style="display:grid;grid-template-rows:300px 420px 1fr;gap:28px">
    <div class="cell"><span class="lab">HORIZONTAL LOCKUP</span><img src="{d}/lockup-horizontal.svg" style="height:{150 if d!='C' else 120}px"></div>
    <div style="display:grid;grid-template-columns:1fr 1fr 220px;gap:28px">
      <div class="cell"><span class="lab">SEAL</span><img src="{d}/seal.svg" style="height:330px"></div>
      <div class="cell"><span class="lab">ONE-COLOUR STAMP</span><img src="{d}/stamp.svg" style="height:330px"></div>
      <div class="cell"><span class="lab">ICON</span><img src="{d}/favicon.svg" style="width:150px"></div>
    </div>
    <div style="display:flex;flex-direction:column;gap:14px;justify-content:center"><div class="kick">The Exit Lab · direction {d}, {DIRS[d]["name"]}</div>{sw}
      <p style="font:500 17px/1.5 Manrope;color:var(--ink2)">{SPELL[d]} Nothing else is written on it.</p></div>
  </div>
</div><script>document.fonts.ready.then(()=>Promise.all([...document.images].map(i=>i.complete?0:new Promise(r=>{{i.onload=i.onerror=r}})))).then(()=>document.body.dataset.ready=1)</script></body></html>'''
    open(os.path.join(HERE, f'gemini-ref-{d}.html'), 'w').write(REF)
print('built', {d: len(v) for d, v in manifest.items()})
