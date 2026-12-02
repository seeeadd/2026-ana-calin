# The Exit Lab brand: Gemini prompts for the physical pieces (Dec 2)

Five prompts that take the drawn brand (tools/offer-art/brand/) into real objects: the stamp on a kraft box, the
workbook cover, an enamel pin, a die-cut sticker and a mug in a Greek kitchen. Claude drew every mark and letter;
Gemini only makes it physical (the material, the light, the room). Sean runs them; Claude checks every result against
the art and saves it.

**Pick the direction first.** Every prompt works for A, B or C: replace `{X}` with the letter. My recommendation is
**B, The Sunflower Flask**; run B first.

| | direction | stamp ink | pin metal |
|---|---|---|---|
| A | The Doorway | Greek blue ink (#1D4F8C) | polished gold lines |
| B | The Sunflower Flask | her pink ink (#C8146F) | black nickel lines |
| C | The Lab Block | espresso ink (#2B1F12) | polished gold lines |

**These are brand mockups, not promises.** Nothing here says members receive a box, a pin or a mug. Don't put any of
them on a page as something people get unless Ana confirms it exists.

## Run order

| # | what | attach (in this order) | aspect, size | save as |
|---|---|---|---|---|
| 1 | Stamp on a kraft box | `{X}/gemini-ref.png`, `{X}/stamp-ink.png`, `{X}/use-stamp.png` | 4:5, 1600 x 2000 | `img/lab/brand/box-{X}.webp` |
| 2 | Workbook cover | `{X}/gemini-ref.png`, `{X}/lockup-stacked.png` | 4:5, 1600 x 2000 | `img/lab/brand/workbook-{X}.webp` |
| 3 | Enamel pin | `{X}/gemini-ref.png`, `{X}/mark-large.png` | 1:1, 1600 x 1600 | `img/lab/brand/pin-{X}.webp` |
| 4 | Die-cut sticker | `{X}/gemini-ref.png`, `{X}/seal.png` | 1:1, 1600 x 1600 | `img/lab/brand/sticker-{X}.webp` |
| 5 | Mug in a Greek kitchen | `{X}/gemini-ref.png`, `{X}/lockup-stacked.png` | 3:2, 2160 x 1440 | `img/lab/brand/mug-{X}.webp` |

All attachments are in `tools/offer-art/brand/`. **Image 1 is always the reference sheet** (`gemini-ref.png`: the
stacked lockup, the horizontal lockup, the seal, the one-colour stamp, the icon, the colours with their hex codes).
**Image 2 is the exact art** to put on the object, as a transparent PNG. The full board (`board-{X}.png`) is too tall to
attach well; open it yourself if you want the context.

## How to run them

1. One Gemini chat per row. Attach the images in the order of the table, paste the prompt, then the **closing block**.
2. Ask for the largest size Gemini offers in the stated aspect ratio.
3. Run 1 first. When its room and light feel right, attach your result as an extra last image on the others and add:
   *"Same house, same light and the same table as the last attached photo, so the set reads as one shoot."*
4. Send each result to Claude. Claude checks the mark against image 2 (every petal, letter and colour), saves it as the
   file in the table (webp, quality 85) and fixes nothing in Gemini that it can fix by compositing.
5. If the mark comes out redrawn, misspelled or recoloured, use the **fallback** at the end. Don't fight it in Gemini.

## Closing block (paste under every prompt)

> Keep the attached art exactly: the same drawing, every line, petal, letter and colour, the same proportions, spelled
> exactly as in image 2. Do not redraw it, restyle it, simplify it, add a tagline or add any other text, logo, icon or
> watermark. The art only takes on the material it is made in (ink in paper fibre, enamel and metal, vinyl, glaze), with
> real light on it. Photorealistic, a real photograph on a full-frame camera, natural light, real soft shadows and
> contact shadows, real materials, slight film grain. The setting is a lived-in whitewashed village house on a Greek
> island: white plaster, blue painted wood, a pale oak or olive-wood table, terracotta and white ceramics, sunflowers
> or bougainvillea only where they fit. Warm, calm, expensive, not staged. No faces. Leave clean space around the
> object so the photo can be cropped.

---

## 1 · The stamp on a kraft box

> A real photograph. Image 1 is the brand sheet. Image 2 is the exact rubber-stamp art, image 3 shows how the ink
> should sit (a stamp, not a print).
>
> A plain kraft mailer box, lid closed, on a pale olive-wood table by a whitewashed wall. On the lid, stamped once by
> hand with a rubber stamp, the art from image 2 in {ink from the table}, about a third of the lid wide, turned about 8
> degrees off straight: the ink sits in the kraft fibres, a little heavier on one side, speckled where the fibre skips
> it, edges very slightly soft. Nothing else is printed on the box. Natural cotton string tied once around it, a single
> sunflower laid across the corner. Late morning sun from a window on the left, a soft stripe of shutter shadow across
> the table.
>
> Camera: 50 mm, three-quarter view from above (about 45 degrees), focus on the stamp.

**Keep exactly:** the stamp art, every letter of the ring text and the drawing in the middle. **Avoid:** a glossy
printed logo, a perfect vector look, a second stamp, a shipping label, tape with words. **Follow-ups:** "The stamp is
too perfect: make the ink uneven like a real hand stamp on kraft, as in image 3." "Make the stamp smaller and turn it
a little more."

**Output:** 4:5, largest size. Saved as `img/lab/brand/box-{X}.webp`, 1600 x 2000.

---

## 2 · The workbook cover

> A real photograph. Image 1 is the brand sheet. Image 2 is the exact lockup to print on the cover.
>
> A printed A4 workbook with a black wire spiral on the left, lying on a wooden desk by a window with blue shutters. The
> cover is thick cream uncoated card (#FFF8EE) with the lockup from image 2 printed in the centre of the upper half,
> about half the cover wide, in its exact colours, matte, the ink sitting in the card. Nothing else is on the cover. A
> pencil and a small glass of water with one sunflower beside it, a little out of focus. Soft daylight from the left.
>
> Camera: 50 mm, from above at a slight angle (about 70 degrees), the whole cover in frame, focus on the lockup.

**Keep exactly:** the lockup, its colours and spelling. **Avoid:** a title or subtitle Gemini invents, a glossy cover,
foil on the drawing, a ring binder. **Follow-up:** "Remove every word that is not in image 2."

**Output:** 4:5. Saved as `img/lab/brand/workbook-{X}.webp`, 1600 x 2000.

---

## 3 · An enamel pin

> A real photograph. Image 1 is the brand sheet. Image 2 is the exact art for the pin.
>
> A hard-enamel pin about 3 cm tall, made from the art in image 2: every ink line becomes raised {metal from the table},
> every colour becomes flat polished enamel in the exact colours of image 2, the pin cut to the drawing's outline. It is
> pinned to an undyed linen tote bag lying on a whitewashed bench, in soft morning light, with a real metal sheen on the
> lines and a small contact shadow under the pin.
>
> Camera: 85 mm macro, close, slightly from the side so the raised metal shows, the pin sharp, the linen soft.

**Keep exactly:** the drawing, the face and the colours of image 2. **Avoid:** glitter, a second pin, a backing card
with text, a cartoonish 3D render. **Follow-up:** "Keep the exact face of the sunflower from image 2" (B) or "keep the
door open exactly as in image 2" (A).

**Output:** 1:1. Saved as `img/lab/brand/pin-{X}.webp`, 1600 x 1600.

---

## 4 · A die-cut sticker

> A real photograph. Image 1 is the brand sheet. Image 2 is the exact art for the sticker.
>
> A matte vinyl sticker of the seal in image 2, about 7 cm across, die-cut to its outline with a thin white border, stuck
> on the closed lid of a silver laptop that rests on a wooden table in a whitewashed room. The vinyl catches a soft
> highlight; its edge is very slightly raised. A cup of Greek coffee at the edge of the frame. Daylight from a window.
>
> Camera: 50 mm, from above at a slight angle, focus on the sticker.

**Keep exactly:** the seal, every letter of its ring text, its colours. **Avoid:** curling corners, other stickers, a
brand logo on the laptop. **Follow-up:** "The ring text must read exactly as in image 2."

**Output:** 1:1. Saved as `img/lab/brand/sticker-{X}.webp`, 1600 x 1600.

---

## 5 · A mug in a Greek kitchen

> A real photograph. Image 1 is the brand sheet. Image 2 is the exact lockup to print on the mug.
>
> A plain white ceramic mug, glossy glaze, with the lockup from image 2 printed on its side facing the camera, about two
> thirds of the mug's height, following the curve of the mug. It stands on the counter of a small Greek village kitchen:
> a whitewashed wall, a window with blue wooden shutters open onto the Aegean in the background, out of focus, a
> terracotta bowl of lemons and a jar with three sunflowers further back. Steam rises from black coffee in the mug.
> Early morning sun from the window, warm, a soft highlight on the glaze.
>
> Camera: 50 mm at counter height, the mug sharp, the window soft behind it.

**Keep exactly:** the lockup, its colours and spelling, the signature exactly as drawn (B). **Avoid:** a second mug, a
hand, text on the wall, a sea that looks like a poster. **Follow-up:** "The print must follow the curve of the mug and
stay the colours of image 2."

**Output:** 3:2. Saved as `img/lab/brand/mug-{X}.webp`, 2160 x 1440.

---

## Fallback: when Gemini changes the mark

Ask Gemini for the same photo with the object blank (the box lid, the cover, the mug side or the laptop lid plain, no
art), then send it to Claude: Claude places the exact art from `tools/offer-art/brand/{X}/` onto it in perspective,
with the material (ink texture, glaze highlight, enamel sheen) added by hand, so the mark stays exact.
