# The Exit Lab brand: Gemini prompts for the physical pieces (Dec 2, round 2)

**Round 2 supersedes round 1.** Sean picked the flask: "Maybe the main thing will be the flask. Maybe there are logo
variations where the door is present, but I want it to be more focused on the flask." So every piece below uses the
round-2 primary (her sunflower in the flask), and the arch seal (V4: the flask standing inside her Cycladic doorway)
goes where a door fits a physical piece: the stamp on the kraft box and the die-cut sticker. All files are in
`tools/offer-art/brand/round2/`; the board is `round2/board.png`.

Claude drew every mark and letter. Gemini only makes it physical: the material, the light, the room. Sean runs them;
Claude checks every result against the art and saves it.

**These are brand mockups, not promises.** Nothing here says members receive a box, a pin, a sticker or a mug. Don't
put any of them on a page as something people get unless Ana confirms it exists.

## Run order

| # | what | mark used | attach (in this order) | aspect, size | save as |
|---|---|---|---|---|---|
| 1 | Stamp on a kraft box | arch seal, one colour, her pink ink | `round2/gemini-ref.png`, `round2/v4/stamp-ink.png`, `round2/v4/use-stamp.png` | 4:5, 1600 x 2000 | `img/lab/brand/box.webp` |
| 2 | Workbook cover | primary, stacked | `round2/gemini-ref.png`, `round2/primary/lockup-stacked.png` | 4:5, 1600 x 2000 | `img/lab/brand/workbook.webp` |
| 3 | Enamel pin | primary mark | `round2/gemini-ref.png`, `round2/primary/mark.png` | 1:1, 1600 x 1600 | `img/lab/brand/pin.webp` |
| 4 | Die-cut sticker | arch seal, colour | `round2/gemini-ref.png`, `round2/v4/seal.png` | 1:1, 1600 x 1600 | `img/lab/brand/sticker.webp` |
| 5 | Mug in a Greek kitchen | primary, stacked | `round2/gemini-ref.png`, `round2/primary/lockup-stacked.png` | 3:2, 2160 x 1440 | `img/lab/brand/mug.webp` |

**Image 1 is always the reference sheet** (`round2/gemini-ref.png`: the primary stacked and horizontal, the arch seal,
the arch stamp, the round seal, the icon, the colours with their hex codes). **Image 2 is the exact art** to put on the
object, as a transparent PNG. The board is too tall to attach well; open it yourself for context.

## How to run them

1. One Gemini chat per row. Attach the images in the order of the table, paste the prompt, then the **closing block**.
2. Ask for the largest size Gemini offers in the stated aspect ratio.
3. Run 1 first. When its room and light feel right, attach your result as an extra last image on the others and add:
   *"Same house, same light and the same table as the last attached photo, so the set reads as one shoot."*
4. Send each result to Claude. Claude checks the mark against image 2 (every petal, letter, the flask and its colours),
   saves it as the file in the table (webp, quality 85) and fixes nothing in Gemini that it can fix by compositing.
5. If the mark comes out redrawn, misspelled or recoloured, use the **fallback** at the end. Don't fight it in Gemini.

## Closing block (paste under every prompt)

> Keep the attached art exactly: the same drawing, every line, petal, letter and colour, the same proportions, spelled
> exactly as in image 2. The sunflower's face, the round flask with its blue water and the small marks on the glass
> stay as drawn. Do not redraw it, restyle it, simplify it, add a tagline or add any other text, logo, icon or
> watermark. The art only takes on the material it is made in (ink in paper fibre, enamel and metal, vinyl, glaze),
> with real light on it. Photorealistic, a real photograph on a full-frame camera, natural light, real soft shadows and
> contact shadows, real materials, slight film grain. The setting is a lived-in whitewashed village house on a Greek
> island: white plaster, blue painted wood, a pale oak or olive-wood table, terracotta and white ceramics, sunflowers
> or bougainvillea only where they fit. Warm, calm, expensive, not staged. No faces. Leave clean space around the
> object so the photo can be cropped.

---

## 1 · The arch stamp on a kraft box

> A real photograph. Image 1 is the brand sheet. Image 2 is the exact rubber-stamp art (an arched seal: "THE EXIT LAB"
> around the arch, a sunflower in a flask inside it, "WITH ANA CALIN" across the bottom), image 3 shows how the ink
> should sit (a stamp, not a print).
>
> A plain kraft mailer box, lid closed, on a pale olive-wood table by a whitewashed wall. On the lid, stamped once by
> hand with a rubber stamp, the art from image 2 in deep pink ink (#C8146F), about a third of the lid tall, turned about
> 7 degrees off straight: the ink sits in the kraft fibres, a little heavier on one side, speckled where the fibre skips
> it, edges very slightly soft. Nothing else is printed on the box. Natural cotton string tied once around it, a single
> sunflower laid across the corner. Late morning sun from a window on the left, a soft stripe of shutter shadow across
> the table.
>
> Camera: 50 mm, three-quarter view from above (about 45 degrees), focus on the stamp.

**Keep exactly:** the arch shape, the flask and sunflower inside it, every letter of "THE EXIT LAB" and "WITH ANA
CALIN". **Avoid:** a round stamp, a glossy printed logo, a perfect vector look, a second stamp, a shipping label, tape
with words. **Follow-ups:** "The stamp is too perfect: make the ink uneven like a real hand stamp on kraft, as in image
3." "Keep the top of the stamp a round arch, like a doorway."

**Output:** 4:5, largest size. Saved as `img/lab/brand/box.webp`, 1600 x 2000.

---

## 2 · The workbook cover

> A real photograph. Image 1 is the brand sheet. Image 2 is the exact lockup to print on the cover.
>
> A printed A4 workbook with a black wire spiral on the left, lying on a wooden desk by a window with blue shutters. The
> cover is thick cream uncoated card (#FFF8EE) with the lockup from image 2 printed in the centre of the upper half,
> about half the cover wide, in its exact colours, matte, the ink sitting in the card: her sunflower in the flask, "the
> exit lab" under it, then "with" and her pink signature. Nothing else is on the cover. A pencil and a small glass of
> water with one sunflower beside it, a little out of focus. Soft daylight from the left.
>
> Camera: 50 mm, from above at a slight angle (about 70 degrees), the whole cover in frame, focus on the lockup.

**Keep exactly:** the lockup, its colours, the lowercase spelling and the signature. **Avoid:** a title or subtitle
Gemini invents, a glossy cover, foil on the drawing, a ring binder. **Follow-up:** "Remove every word that is not in
image 2."

**Output:** 4:5. Saved as `img/lab/brand/workbook.webp`, 1600 x 2000.

---

## 3 · An enamel pin

> A real photograph. Image 1 is the brand sheet. Image 2 is the exact art for the pin: her sunflower in a round flask.
>
> A hard-enamel pin about 3.5 cm tall, made from the art in image 2: every ink line becomes raised black nickel metal,
> every colour becomes flat polished enamel in the exact colours of image 2 (sunflower yellow, Greek-blue water, the
> pale glass), the pin cut to the drawing's outline. It is pinned to an undyed linen tote bag lying on a whitewashed
> bench, in soft morning light, with a real metal sheen on the lines and a small contact shadow under the pin.
>
> Camera: 85 mm macro, close, slightly from the side so the raised metal shows, the pin sharp, the linen soft.

**Keep exactly:** the sunflower's face, the flask's round shape, the water line and the small marks on the glass.
**Avoid:** glitter, a second pin, a backing card with text, a cartoonish 3D render. **Follow-up:** "Keep the exact face
of the sunflower from image 2."

**Output:** 1:1. Saved as `img/lab/brand/pin.webp`, 1600 x 1600.

---

## 4 · A die-cut sticker (the arch seal)

> A real photograph. Image 1 is the brand sheet. Image 2 is the exact art for the sticker: an arched seal in Greek blue,
> "THE EXIT LAB" around the arch, the sunflower in its flask standing in a doorway with the sea and the sun behind it,
> "WITH ANA CALIN" across the bottom.
>
> A matte vinyl sticker of image 2, about 8 cm tall, die-cut to its arched outline with a thin white border, stuck on
> the closed lid of a silver laptop that rests on a wooden table in a whitewashed room. The vinyl catches a soft
> highlight; its edge is very slightly raised. A cup of Greek coffee at the edge of the frame. Daylight from a window.
>
> Camera: 50 mm, from above at a slight angle, focus on the sticker.

**Keep exactly:** the arch shape, every letter of the text, the flask and sunflower, the colours. **Avoid:** a round
sticker, curling corners, other stickers, a brand logo on the laptop. **Follow-up:** "The text must read exactly as in
image 2."

**Output:** 1:1. Saved as `img/lab/brand/sticker.webp`, 1600 x 1600.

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

**Keep exactly:** the lockup, its colours, the lowercase spelling and her signature exactly as drawn. **Avoid:** a
second mug, a hand, text on the wall, a sea that looks like a poster. **Follow-up:** "The print must follow the curve
of the mug and stay the colours of image 2."

**Output:** 3:2. Saved as `img/lab/brand/mug.webp`, 2160 x 1440.

---

## Fallback: when Gemini changes the mark

Ask Gemini for the same photo with the object blank (the box lid, the cover, the mug side or the laptop lid plain, no
art), then send it to Claude: Claude places the exact art from `tools/offer-art/brand/round2/` onto it in perspective,
with the material (ink texture, glaze highlight, enamel sheen) added by hand, so the mark stays exact.
