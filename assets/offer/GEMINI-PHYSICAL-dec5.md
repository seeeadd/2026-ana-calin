# The Exit Lab: Gemini prompts for the physical mockups (Dec 5, 2026)

Sean (Dec 5): "other than just the digital version of the mockups, I want to use physical mockups that we will make in
Gemini. We'll make the design, and we're going to put it in the mockup in Gemini, so it's going to be like a real
thing ... They would like to see more of its worth if it's a physical thing that they would buy."

**This replaces** `GEMINI-ALL-PROMPTS.md` (Dec 2) for the product photos. It is simpler: one chat per photo, attach the
design files, paste one prompt. Green screens only as the fix when a word comes out wrong.

The objects come from Winnow's plan (`WINNOW-dec5-plan.md`, part C): a real thing you could hold where the part is a
document or a set (the day pad, the marked printout, the Vault box, the workbook, the certificate in its envelope), and
real devices in real hands where the part is software (the call, the coach, the recordings).

## What you attach

Every design is made. They are in `tools/offer-art/physical/attach/` (and on the pack page), named by prompt number:
`03-a-...png` is the first file for prompt 03. Attach them **in the order listed**, paste the prompt, then paste the
closing block.

## How to run

1. A new Gemini chat for each prompt. The image model, the largest size, **3:2 landscape**.
2. Run **00 (the whole kit) first.** When its table and light look right, attach that photo as the **last** image of
   every later prompt and add: *"Same house, same table, same light and the same props style as the last photo, so the
   set reads as one shoot."*
3. Check the words. Every word on a screen or a page must match the design. If a word changed, a line moved or a logo
   appeared, say: *"Keep everything, but make every screen flat bright green (#00FF00), edge to edge."* Claude then puts
   the exact screen back on, with the room's light and reflection over it.
4. A wrong hand: *"Same photo, fix the hand: five fingers, the thumb on the phone's edge, not on the screen."*
5. Send the results to Claude with their numbers. Claude checks every word at full size, crops each photo for laptop
   and phone, and places it on /program and /join under the file name in the prompt.

Run order: 00, then 06, 07, 04, 01, 02, then 03 and 05.

## Closing block (paste under every prompt)

> A real photograph for a premium product page, shot on a full-frame camera with a 50 mm lens, natural light, real soft
> shadows and contact shadows, real materials (brushed aluminium, glass, heavy matte paper with visible fibre, kraft
> board, linen, oiled olive wood, glazed ceramic), a faint film grain. Every screen and every printed page shows exactly
> the attached design: the same words, letters, numbers, colours and layout, sharp and readable, nothing added, nothing
> removed, nothing translated. Screens face the camera enough to read, with only a soft natural reflection. No logos on
> any device (no Apple logo), no brand names on cups or pens, no text anywhere except on the attached designs. No faces.
> A hand, when there is one, has five fingers, short natural nails and one thin gold ring, and holds a phone by its
> edges with the thumb on the frame, never over the screen. The setting is a calm whitewashed village house on a Greek
> island: white plaster, blue painted wood, a pale olive-wood table, terracotta and white ceramics. Warm, calm,
> expensive, uncluttered, not staged. Leave clean space around the objects so the photo can be cropped to 16:10 and to
> 4:5, with the main object in the centre.

---

## 00 · The whole kit (the hero for "Everything inside", on both pages)

**Attach:** `00-a-laptop-day3.png` (laptop screen) · `00-b-phone-coach.png` (phone screen) · `01-a-day-pad-top.png` (day
pad sheet) · `00-c-workbook-cover.png` (workbook cover) · `04-b-folder-front.png` (the front folder's label) ·
`07-a-certificate.png` (the guarantee).

> Image 1 is a laptop screen, image 2 a phone screen, image 3 the top sheet of a tear-off day pad, image 4 the cover of
> a spiral-bound workbook, image 5 the label on a kraft folder, image 6 a certificate. A three-quarter overhead flat lay
> on a pale olive-wood table by a window with blue wooden shutters, soft morning light from the left. Arranged like a
> product kit laid out to show everything you get, nothing covering anything else's words:
> - at the back, a silver laptop open, its screen showing image 1;
> - to its right, an iPhone lying flat, screen up, showing image 2;
> - front left, a small linen-bound tear-off day pad on a little oak stand, its top sheet showing image 3;
> - in the middle, the spiral-bound A4 workbook, closed, showing image 4;
> - front right, a kraft archive box with its lid off and a row of hanging folders with blue, pink and yellow tabs, the
>   front folder lifted a little, its label showing image 5;
> - leaning on the box, the certificate from image 6 printed on heavy cream cotton card, half out of an opened cream
>   envelope;
> - a small white cup of Greek coffee and one sunflower in a terracotta pot at the back corner.
>
> Camera: about 45 degrees above the table, everything in focus.

**Save as:** `img/lab/real/kit.webp`

## 01 · 30 days, one task a day (the tear-off day pad)

**Attach:** `01-a-day-pad-top.png` (top sheet) · `01-b-day-pad-next.png` (the sheet under it) ·
`01-c-laptop-day1.png` (the laptop behind).

> Image 1 is the top sheet of a tear-off day pad, image 2 the sheet under it, image 3 a laptop screen. Early morning on
> a pale olive-wood kitchen table. In front, a linen-bound tear-off day pad on a small oak stand, its top sheet (image 1)
> being torn off by a hand at the top corner, half lifted, so the next sheet (image 2) shows underneath. Behind it, a
> silver laptop open, its screen showing image 3, softly out of focus. A small cup of Greek coffee, morning sun through
> blue shutters laying soft stripes on the table.
>
> Camera: low three-quarter view, the pad sharp and every word on it readable.

**Save as:** `img/lab/real/01-days.webp`

## 02 · Four live review calls with Ana (the call, and the page she marked)

**Attach:** `02-a-call-screen.png` (the call) · `02-b-printed-offer-marked.png` (the printed page with her pink pen).

> Image 1 is a laptop screen during a video call, image 2 a printed A4 page marked in pink pen. Afternoon, a silver
> laptop open on a wooden desk against a whitewashed wall, its screen showing image 1, square enough to read. In front
> of it lies the printed page from image 2, slightly angled, the pink circles, arrows and handwriting exactly as
> attached, a pink pen across the bottom corner. A white mug and a small olive tree in a terracotta pot.
>
> Camera: slightly above desk height, the screen and the printed page both readable. Light: daylight from the left.

**Save as:** `img/lab/real/02-calls.webp`

## 03 · Ana AI Coach, every day (10 pm, the phone in hand)

**Attach:** `03-a-phone-coach.png` (phone screen) · `03-b-index-card.png` (index card).

> Image 1 is a phone screen, image 2 a handwritten index card. About 10 pm, a kitchen table lit by one warm lamp, the
> window behind deep blue. A woman's hand (no face, an oatmeal knit sleeve) holds an iPhone upright by its edges, the
> screen showing image 1, facing the camera. On the table below, the white index card from image 2, readable, and a cup
> of mint tea.
>
> Camera: close, from just behind the shoulder, the phone screen sharp. Light: one warm lamp from the right.

**Save as:** `img/lab/real/03-coach.webp`

## 04 · The Bonus Vault (a kraft archive box of folders)

**Attach:** `04-a-folder-tabs.png` (three tab labels) · `04-b-folder-front.png` (the front folder's label) ·
`04-c-box-lid-stamp.png` (the mark on the lid).

> Image 1 shows three folder tab labels, image 2 the label on the front folder, image 3 the mark stamped on the lid. A
> sturdy kraft archive box stands on a pale olive-wood table, its lid off and leaning against it, the mark from image 3
> blind-stamped into the lid in dark brown. Inside, about fifteen hanging folders with blue, pink and yellow tabs. Only
> three tabs face the camera and read exactly as image 1; every other tab faces away, blank. The front folder is lifted
> about 4 cm out of the box, its label reading exactly as image 2. Soft daylight, a blue shutter at the edge of the
> frame.
>
> Camera: three-quarter view from slightly above, the front label and the three tabs sharp.

**Save as:** `img/lab/real/04-vault.webp`

## 05 · The Exit Plan recordings (rewatch any time)

**Attach:** `05-a-laptop-recording.png` (laptop screen) · `05-b-sticky-note.png` (sticky note).

> Image 1 is a laptop screen, image 2 a handwritten yellow sticky note. Dusk on a terrace table, a silver laptop open,
> its screen showing image 1 (a video player with the recordings). The yellow sticky note from image 2 is stuck to the
> table just left of the laptop, readable, its corner lifting slightly. A glass of water, a lantern, the sea dark blue
> behind.
>
> Camera: three-quarter view, the screen in focus.

**Save as:** `img/lab/real/05-recordings.webp`

## 06 · The worksheet pack (the spiral workbook)

**Attach:** `06-a-workbook-cover.png` (cover) · `06-b-workbook-spread.png` (an open spread).

> Image 1 is the cover, image 2 a two-page spread of the same workbook. On a pale olive-wood table: the workbook, A4,
> spiral-bound on the left edge, heavy matte paper, lies open flat showing the spread in image 2 exactly, a pencil
> resting in the gutter. A second copy, closed, sits behind it at an angle showing the cover in image 1. Soft daylight,
> one sunflower head lying at the edge.
>
> Camera: about 50 degrees above the table, the open spread fully readable.

**Save as:** `img/lab/real/06-worksheets.webp`

## 07 · My First Sale Guarantee (the certificate in its envelope)

**Attach:** `07-a-certificate.png` (the certificate) · `07-b-wax-seal-mark.png` (the seal's mark).

> Image 1 is a certificate, image 2 the mark for a wax seal. The certificate printed exactly on heavy cream cotton card
> with a soft deckled edge, half out of an opened cream envelope. On the envelope flap, a broken pink wax seal pressed
> with the arch mark from image 2. On a pale olive-wood table, a fountain pen beside it and a small sprig of olive. Soft
> morning light from the left.
>
> Camera: about 60 degrees above the table, every word on the certificate readable.

**Save as:** `img/lab/real/07-guarantee.webp`

---

## Honest captions (NEW COPY, for Ana to approve)

The Lab is online. The photos show each part as an object so people can see it all at once. One line sits under the kit
photo on both pages: *"Shown as objects so you can see it all at once. Everything in The Exit Lab is online."*
Alt text for each photo starts "Pictured as ...". If Ana confirms the worksheets can be printed, the workbook gets
"print it if you like paper".

## To confirm with Ana before any photo goes live

- The day pad says "Day 1 · Your Exit Number" (task 1 of the 30 on the January board). The Lab runs Tue Jan 5 to Mon
  Feb 1, which is 28 calendar days, while the January board numbers 30 days (Days 22 and 23, and 26 and 27, share a
  date). The pages say "30 days": Ana confirms.
- Are the worksheets printable or fillable files?
- The Vault box shows only the three titles we know (Your First $1K After Corporate, Pricing, Workshops that convert).
