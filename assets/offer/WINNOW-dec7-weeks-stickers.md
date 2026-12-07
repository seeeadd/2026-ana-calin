# Winnow, Dec 7: the four weeks (#weeks), the sticker layer (round 1, a plan)

Sean's words, newest last: "aadd physical mockups heree too without removing the current ones" · "better placement" · "make it have an outline each" · "white bruh i want creative white" · "more creative add design" · "design with winnow ideas". The white die-cut stays (it is his "creative white"). This plan adds the design around it.

**Judged how:** the desktop and phone renders wk-d-1..4 and wk-m-1..4; the contact sheet of Ana's painted pieces; the 1:1 sticker files in img/lab/real/obj. Checks run: 3 (edges), 6 (template count), 11 (six marks), 14 (copy and numbers), 15 (every instance).

## First, a must-fix found while looking (before any decoration)

- **The Week 3 sticker (03-coach-s.webp) still prints Gemini's invented band: "EXIT LAB · SALES, SYSTEMS, & EXIT STRATEGIES FOR THE MODERN ENTREPRENEUR".** It is the same line wiped from kit.webp today. Wipe it to plain paper and border with boxpatch.py, and re-check the other three stickers for any printed line that is not real copy (one correction, every instance).

## Three directions

- **A. Scrapbook:** washi tape on each sticker, a handwritten label and a drawn arrow to the object. Rejected. There is no tape or arrow among Ana's painted pieces, so both would be new art. A drawn arrow is the connector mark (6). Tape on four of four cards is a template.
- **B. Sticker sheet:** each die-cut on a white backing sheet, one corner peeling. Rejected. The backing sheet is a rounded card on cream (mark 5). A peel curl is a generic sticker trope, not Ana's world, and it says nothing about the week.
- **C. On Ana's desk (pick).** Each sticker gets one painted object from her world that does the week's verb (it rests on the sticker, stamps it, marks it), plus one handwritten label in her note hand that names the object. The label words already exist on the page.
  - Why it works for a cold reader: the label tells them what the picture is ("your worksheet pack") without a caption block. The painted object ties a Gemini product shot into the hand-painted world of the rest of the page.
  - It varies by week: different carriers, positions and accents, and Week 4 has no accent. So it is a small kit, not a template.

## The build (C)

**Shared rules**
- `.wr-obj{position:relative}`. Every accent and label is `position:absolute` inside it, so nothing can reach the "You keep" line or the list.
- Raise `padding-top` from 26 px to 46 px at 1440 and 30 px on phone, so a label on the sticker's top edge keeps at least 24 px of clear space under "You keep". On phone nothing pokes more than 10 px past the sticker's box, and nothing touches the card edge (measure in Chromium).
- **Handwriting:** load the existing @font-face from ana-kit.css, Nothing You Could Do (woff2 file, `font-display:swap`). Ink `#3D332E`, 22 px at 1440, 18 px on phone, line-height 1.15, lowercase as written below, never caps. Measure the text only after the font loads.
- **Z-order:** sticker 1, painted accent 2 (lying on the sticker), label carrier 3.
- **Shadow on accents and carriers:** `drop-shadow(0 4px 6px rgba(43,31,18,.18))`. This is smaller than the sticker's, so they read as lying on it.
- **Painted pieces as files, no recolouring.** No emoji, no 5-point stars (the AI mark is the 4-point star, Dec 7 rule). Not dk-postmark ("300 READERS" is a number), postmark ("VIP" is the wrong product) or dk-soldtag ("SOLD" implies a result).

| week | accent (does the verb) | label: carrier, words | 1440 | phone |
|---|---|---|---|---|
| W1 yellow (sticker 250 wide, -2.5°) | **pencil.webp**, lying across the workbook's lower-right corner, -28°, about 40% of it on the sticker. Job: "fill in" | **note-y**, its top-right corner over the sticker's top-right by 28 px, +5°. "your worksheet pack" on 2 lines | pencil 150 w; note 118 w | pencil 104 w; note 92 w |
| W2 blue (420, +2°) | **dk-stamp** ("CHECKED") pressed on the clipboard page's lower right, -8°, fully inside the page so it sits on paper. Job: the week's own words "check it before you build it" | **note-b**, over the laptop's top-left corner by 24 px, -4°. "a live review call" on 2 lines | stamp 92 w; note 124 w | stamp 70 w; note 96 w |
| W3 pink (420, -2.5°) | none. The thread on the phone is the action | **gift-tag** (pink), hanging off the phone's right edge into the gap before the box, +6°, overlapping the sticker by at least 40%. "Ana AI Coach" plus the page's own 4-point star SVG at 16 px in `#FFD400` with a `#1A1412` 1 px stroke, after the words | tag 150 w | tag 112 w, star 13 |
| W4 sand (330, +2°) | none. The wax seal and the easel already act. Restraint at the close | **no carrier.** Bare handwriting on the ground, right of the easel, baseline level with the certificate's middle, -3°. "your guarantee" | 24 px | on phone: under the sticker, centred, 18 px, 8 px gap |

**Phone:** one accent at most per week (W1 pencil, W2 stamp), at the sizes above. If a label carrier at 92 to 112 px covers more than 15% of the sticker's face at 320 wide, move it to the sticker's outside corner, still inside the card padding. Check W1's 210 wide sticker, where that is most likely.

## Checks on the plan

- **Six marks:** no caps eyebrow (the labels are lowercase hand), no numbered labels, no serif italic, no bar, no card behind anything, no connector or arrow. The handwriting sits on painted paper or bare ground, never in a box.
- **Thea's list:**
  - No glow, no emoji, no drawn metaphor: every piece is Ana's own painting.
  - "A made object acts": the pencil lies on the page it fills, the stamp is pressed on the page it checks, the tag hangs off the thing it names.
  - Template count: four carriers (note-y, note-b, gift-tag, none), two accents. Nothing repeats on all four.
- **Truth:** the labels name only what the pictures show, using words already on /join ("worksheet pack", "review call", "Ana AI Coach", "guarantee"). No numbers. "CHECKED" echoes the week's own line.
- **Covering:** nothing reaches the "You keep" line or the list (absolute inside `.wr-obj` plus the padding above). Nothing covers the screen inside the stickers: the pencil sits on the workbook's blank lower corner, the stamp on the page's empty lower area, the W2 note over the laptop's bezel and not its screen. Verify each at 1:1.
- **Edges:** check at 1440, 1280, 820 and 390 that no carrier crosses the card's left padding or the column divider (Sean has rejected cut edges, V4 rule).

## Only Sean decides

- Whether W4 also gets a painted accent: the seal (a second wax seal next to the envelope's is a duplicate, so the default is none).

## Learnings candidates

1. A sticker layer can carry Gemini's invented copy into a new place. Re-run the "invented printed words" check on every crop of the same objects (03-coach-s still had the band line).
2. When a director asks for "more creative" around a made object, give the object a painted companion that does the section's verb and a hand label that names it. That beats more outline effects (to confirm with Sean's reaction).
