# Winnow, Dec 16, round 2: /exit-lab/ hero, the background behind the visual

Sean, in order today: left-text hero "overwhelming"; desk props "big no no"; browser+phone "generic as fuck"; full sun field "too yellow. Holy crap!"; kraft "looks sad now"; butter cream + sunburst stage "I don't like, ask Winnow for better ideas" and "something fresh instead of this one"; "make the background lighter"; "make the heading sans-serif". Built and staying: the centred copy column with the Manrope 800 headline and sun marker, the live review call window, the five pointer labels (dot, line, cream chip; chip row on phones).

**Judged how:** real Chromium (Playwright) at 1440x900, 1024x768 and 390x844 on the live local page, element boxes measured; the two coordinator screenshots (`scratchpad/h3-1440.png`, `h3-390.png`); and five in-memory CSS mocks of the candidate backgrounds injected into the live page (no file edited), at `scratchpad/w/mockA2-1440.png`, `mockA2-390.png` (the pick), `mockD1-1440.png` (concept 2), `mockB-1440.png` (concept 3 done badly in CSS, see why), `mockC-1440.png` (a calendar grid, dropped). Kit alpha checked at 1:1 on each candidate ground (`w/kitclip-full.png`, `w/kit-erode-zl.png`). Stills only; there is no motion in the hero.

---

## 0. Why the last six backgrounds failed (one line each, so the concepts don't repeat them)

- Sun field: colour flooded the section, so nothing was the accent.
- Kraft: the colour left with nothing in its place; beige with brown type has no temperature contrast.
- Butter + sunburst: the rays and the radial glow are clip-art light (CRAFT ✗ "gradient glows laid over things; static glows"), and it was still a yellow-on-cream picture, the same temperature as everything above it.
- What every version shares: **all warm, all yellow-family.** The header, the button, the marker, the kit's yellow shutters, her copper hair and the call window's yellow border are all warm already. The hero has no cool note, so every background variation reads as "more of the same yellow" or "the yellow switched off". Freshness here is a temperature change, not a new shape.

---

## 1. Concept 1 (PICK): "Whitewash and Aegean", a horizon behind the visual

**The idea.** Her village in two flat colours: the whitewashed wall (the copy and the top of the call window) and the sea-blue ground the Lab stands on. The horizon runs behind the kit, so the kit reads as products standing on a surface and Ana's call rises from the wall above it. No shape, no glow, no rays: one straight full-bleed line where white meets blue.

**Background.**
- Wall: `#FFFCF4` (what is live now), flat. Remove the sun wash (`.xr-hero:before`), it is a static glow and the horizon now carries the energy.
- Ground: `#E1EDF8`, full bleed, from the horizon to the hero's bottom, ending in the hero's existing rounded bottom corners (48 px, 32 px on phones), then the page's cream continues.
- Horizon: a hard edge, no line, no gradient, no wave.
- Why not too yellow: zero yellow in the field; yellow stays where Sean approved it (the marker, the button stub, the chips' icons).
- Why not sad: it is light (L about 93), but it is a clear cool blue against warm cream, copper hair and the sun marker: temperature contrast, the thing every earlier version lacked. Blue and white is her village and the Lab's own cover art (the worksheet pack's blue sea, the blue Vault box).
- Why it fits the sans headline: a flat two-tone ground is graphic and modern, like the Manrope 800 headline; the serif-era painted sky would fight it.
- Brand check: Ana blue `#1B63A9` family; her brand file already lists blue tints `#BFD7EC` / `#9DBEDD`. `#E1EDF8` is the lightest step of that family. It is not grey: keep the hue near 210 and do not mix it from the cream (a 14% blue-over-cream mix gives `#DFE7EA`, which is grey; that is the "muddy" trap).

**Composition (unchanged except the ground).** Call window centred, kit in front overlapping its bottom, five pointer chips. The horizon sits at 40% of the kit image's height, which puts it behind the laptop screen, below the worksheet's top edge (about 60 px clear) and above the bottom of the Vault lid (about 20 px clear), so no object edge is tangent to the horizon. The gift strip and the HeySevo line sit on the blue.

**Assets.**
- `img/lab/real/kit.webp` (1600x980, alpha) **replacing** `img/lab/lab-bundle-cut.webp`. This is the most important fix in this round, see 1a.
- `img/real/ana-studio.webp` in the call window (as built).
- `img/bfy/hero-sales.webp` and `img/how-we-grow-wordmark.png` in the strip (as built).

**Labels.** As built (cream chip `#FFFCF5`, 1.5 px espresso border, 3 px offset shadow, espresso dot with a halo, 1.5 px espresso line). The halo ring on the dot must take the colour of whatever it sits on: dots above the horizon `box-shadow:0 0 0 3px #FFFCF4`, but every dot sits on an object anyway, so use `0 0 0 3px #FFFCF5` (cream) for all five, it reads on every object. Re-anchor for the new image (1b). Chips above the horizon sit on cream, chips below on blue; both read (espresso on `#E1EDF8` is about 14:1).

**Mobile (390).** The same horizon at 40% of the kit image; the chip row, the strip and the HeySevo line all sit on the blue. The call window's top sits on the wall. Mock: `scratchpad/w/mockA2-390.png` (horizon at 30% there; use 40%).

### 1a. Swap the kit image (Sean's "fix the text on the mockup")

The hero still uses `lab-bundle-cut.webp`, the early Gemini kit whose printed text is garbled. At 1440 the Vault box plainly reads **"Your First SIK After Corporate"**, and the screen, the day pad and the certificate are pseudo-text ("Gee chore xc no clek…", "4ruary 26, 2022"). That is the AI look in the hero and a false-looking product. `img/lab/real/kit.webp` is the same set with the real text ("Day 3 · Choose your reader", "Your First $1K After Corporate", "Your first sale, or every penny back.", "Day 1 · Your Exit Number"), and it is already on /program/ and /join/.

Its alpha needs one clean-up before it goes on a coloured ground: a baked rectangular shadow sits right of the box (x 1530 to 1600) and a thin white fringe rings the objects. Both are invisible on white and visible on `#E1EDF8`. Recipe, tested here (`scratchpad/w/erode.py`):

```python
from PIL import Image, ImageFilter
im = Image.open('img/lab/real/kit.webp').convert('RGBA').crop((0, 0, 1528, 980))   # cut the baked shadow block
r, g, b, a = im.split()
a = a.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(0.6))        # eat the 2 px white fringe
Image.merge('RGBA', (r, g, b, a)).save('img/lab/real/kit-hero.webp', quality=90)
# and an 800 px copy: kit-hero-m.webp (resize LANCZOS to 800x513)
```

Then crop the result at 1:1 at display size on `#E1EDF8` (worksheet spiral, day pad base, certificate stand, phone) before using it. New size: 1528x980.

Keep the line the client file requires under the kit photo (it is missing from the hero now): "Shown as objects so you can see it all at once. Everything in The Exit Lab is online." 13 px, `rgba(43,31,18,.62)`, centred, 14 px under the chips (on phones, under the chip row).

### 1b. Build spec (CSS-level; replaces the "light cream field" block at the end of lab11.css for the background only)

HTML: wrap the kit image only, so the horizon follows the image in both layouts and the chips keep positioning against `.xr-hkit`:

```html
<div class="xr-hkit">
  <span class="xr-hk-img"><img src="../img/lab/real/kit-hero.webp"
    srcset="../img/lab/real/kit-hero-m.webp 800w, ../img/lab/real/kit-hero.webp 1528w"
    sizes="(max-width:640px) 354px, 760px" alt="(keep the current alt)" width="1528" height="980"></span>
  … the five .l spans unchanged …
</div>
<p class="xr-hk-note">Shown as objects so you can see it all at once. Everything in The Exit Lab is online.</p>
```

CSS:

```css
.xr-hero{background:#FFFCF4;overflow:clip}                 /* keeps its 0 0 48px 48px radius; clip keeps the band inside it */
.xr-hero:before{display:none}                              /* drop the sun wash */
.xr-hk-img{position:relative;display:block}
.xr-hk-img:before{content:"";position:absolute;z-index:-1;top:40%;left:50%;transform:translateX(-50%);
  width:100vw;height:3000px;background:#E1EDF8}             /* the ground; hero isolation keeps it under the call window and kit */
.xr-hkit img{filter:drop-shadow(0 20px 18px rgba(27,70,120,.18))}   /* a cool contact shadow on blue, not brown */
.xr-hkit{padding-bottom:58px}
.xr-hk-note{margin-top:14px;font-size:13px;color:rgba(43,31,18,.62);text-align:center}
.xr-hs{border-top-color:rgba(43,31,18,.22)}
@media (max-width:980px){ .xr-hk-img{flex:0 0 100%} }      /* in the chip-row layout the wrapper takes the image's place */
```

Pointer anchors for `kit-hero.webp` (percent of the `.xr-hkit` box as now; values measured on the image, check each dot lands on its object with an element screenshot):

| chip | dot (left, top) | `--d` at 760 | `--d` at ≤1180 (640) |
|---|---|---|---|
| 30 daily tasks (`.xk-t`, on "Your 30 days" in the app sidebar) | 25.9%, 18.5% | 120px | 100px |
| Worksheet pack (`.xk-w`, on the cover) | 7.9%, 45% | 52px | 44px |
| First Sale Guarantee (`.xk-g`, on the certificate's wooden stand, line down) | 59.2%, 76% | 97px | 80px |
| Bonus Vault (`.xk-v`, on the lid pattern, line right) | 85.1%, 29% | 141px | 119px |
| Ana AI Coach (`.xk-c`, on the phone's chat, line right) | 77.6%, 63% | 198px | 167px |

(The tops are lower than the image percentages because `.xr-hkit` now includes 58 px of padding: image 487 px tall at 760, box 545 px.) After placing: no chip may touch the horizon (keep 16 px clear above or below it; move the dot along its object if needed), and at 1024 the Ana AI Coach chip must end at least 20 px inside the viewport.

### 1c. First screen (1440x900)

Ana's face now lands at about y 850 to 1000, half below the fold. Pull the copy column up 56 px: `.xr-hero{padding-top:96px}` (from 118) and `.xr-hc{padding-top:0}` (from 28). Her eyes then sit inside the first 900 px. At 390x844 the call window's bar is already in the first screen; leave it.

### 1d. What a cold reader gets in 3 seconds

"A real woman on a live call with me, and all of this standing in front of her, in a white-and-blue Greek light. $1,500, starts January 5." The blue is the only new thing; everything Sean approved stays.

---

## 2. Concept 2: "The Lab's name on the wall" (type, not a shape)

**Background.** The wall stays `#FFFCF4` everywhere. Behind the visual, the Lab's own wordmark (`img/lab/brand/wordmark.svg`, the lowercase "the exit lab" with the sunflower i) set 1320 px wide, about 254 px tall, centred on the call window's lower half, in `#E4EDF7` (pale Ana blue). The call window and the kit cover the middle, so "the" and "lab" show on both sides, cut by her picture: the brand behind the product, the way a launch page sets the product name behind the device. Mock: `scratchpad/w/mockD1-1440.png` (a sun-yellow version, `mockD2`, is too loud: it reads as the yellow coming back).

- Not too yellow: no yellow in it. Not sad: big, confident letterforms that rhyme with the Manrope 800 headline (same geometric heavy sans family feel).
- Not a coloured shape: it is the product's name.
- Build: `.xr-hv:after{content:"";position:absolute;z-index:-1;left:50%;top:120px;width:1320px;height:254px;transform:translateX(-50%);background:#E4EDF7;-webkit-mask:url(../img/lab/brand/wordmark.svg) center/contain no-repeat;mask:url(../img/lab/brand/wordmark.svg) center/contain no-repeat}`.
- Labels: unchanged; the worksheet and coach chips may sit over letters, so give chips their cream fill (they have it).
- Mobile: the wordmark would be 354 px wide and fully hidden behind the call window, so it does nothing; on phones set it 620 px wide, `top:250px`, so "the" and "lab" each show a slice at the screen edges, or drop it and use concept 1's ground there.
- Why second: half the word is hidden by design, so a cold reader sees "the … lab" and a stray "x" stem; it is decoration that carries no fact, and Sean may read it as "trying too hard". Concept 1 carries a feeling (her village) and fixes contrast; this one only brands.

## 3. Concept 3: "Sun through her shutters" (light, not a shape)

**Background.** One continuous whitewashed wall (`#FFFCF4` with `img/vip/paint/tx-stucco.webp` tiled at 640 px, `mix-blend-mode:multiply`, opacity .35, so the wall has a plaster tooth). Behind the visual, late sun falls through a pair of shutters onto the wall: a tilted rectangle of warm light about 900x620, made of six bright slats and five slat shadows, soft-edged, at most 45% `#FFE065` at its brightest. The yellow is light on a white wall, the thing her village actually looks like at 5 pm, and it belongs to an object (the window), which is the CRAFT rule for light.

- Assets: the light must be **painted once** as a transparent WebP (the paint engine in `tools/paint/`, or Sean in Gemini from a photo of real shutter light on a white wall), 1800x1240, placed with `background:url(...) center/contain`. Do not build it in CSS: the CSS mock (`scratchpad/w/mockB-1440.png`, skewed gradients plus blur) reads as a yellow smear, and that is exactly the butter glow Sean already turned down.
- Labels: unchanged; all chips sit on white or pale light.
- Mobile: the light shrinks to 520x360 behind the call window only.
- Why third: it is the most beautiful if painted well and the most dangerous if not; it is still yellow-family (so it may read as "the yellow again"), and it needs a new asset before Sean can see it.

**Dropped:** a faint January calendar grid behind the visual (`mockC-1440.png`). At a readable strength it competes with the chips; at a faint strength it reads as nothing. The weeks belong in the timeline section (round 1, fix 9), not behind the hero.

---

## 4. Ranking

1. **Whitewash and Aegean.** Lightest build (one pseudo-element), light as Sean asked, the only option with a temperature change, brand-true, and nothing behind the kit that can be read as a shape or a glow.
2. **The Lab's name on the wall.** Fresh and on-brand, but decorative and half-hidden.
3. **Sun through her shutters.** Needs a painted asset and risks the yellow verdict.

Build 1. If Sean wants more warmth on top of it later, concept 3's light can be added on the wall only (above the horizon); never combine 1 and 2.

## 5. Other things in the hero (found while judging; the call window is being handled separately)

- **The empty "You" tile** in the call window: a placeholder person icon labelled "You", with "You" written twice. It is the emptiest thing in the visual, exactly Sean's "looks very empty" note. Remove it and let the "Your sales page" share tile run the full height of the side column, or put a real thing there. Never a made-up person.
- **Count the calls in the bar:** "Live review call 2 of 4" makes the 4 calls countable (the /program/ wording is "Live review call 2 · 60 minutes"; four calls is on every page). Copy change, so it needs Sean's OK.
- **The lede is three lines**, against Sean's own Dec 16 rule ("hero copy = headline + one line + button + price"). Sean's call; flag it, do not cut his copy.
- **Pointer lines** are a connector mark (six-marks list, #6), but they point at real objects and Sean asked for placed labels; accepted.

## 6. Checks to run on the build

1. Element screenshot of `.xr-hkit` at 1440, 1024 and 390: every dot on its object, no chip on the horizon, no white fringe on the blue.
2. 2x crop of the kit's bottom right (box, phone): no rectangle, no halo.
3. The hero's bottom corners: the blue ends inside the 48 px radius, no square corner showing; no horizontal overflow at 320 (`scrollWidth == innerWidth`).
4. `?offer=ai` and `?offer=full`: the strip changes; the blue must still end evenly below whatever is left.
5. First screen at 1440x900: her eyes above y 900.

## Learnings candidates

1. **Freshness after a run of rejections can be temperature, not shape.** Six warm backgrounds in a row failed (too yellow, sad, butter, sunburst). When the subject, the type and the button are all warm, the fix is one cool field, not another yellow variation. Evidence: today's rejection order, and the mocks `mockA2` vs `mockB`.
2. **Check which kit file a hero uses.** The garbled early Gemini kit (`lab-bundle-cut.webp`, "Your First SIK After Corporate") sat in the hero after the clean `real/kit.webp` was already live on /program/ and /join/. Before passing a product render, read its printed text at display size.
3. **A cut-out that is clean on white can fail on colour.** `kit.webp` carries a baked shadow block and a white fringe that only show on a tinted ground; crop and erode the alpha (recipe above) before moving a cut-out off white.
