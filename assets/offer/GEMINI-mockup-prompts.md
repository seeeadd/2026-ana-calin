# The Exit Lab: Gemini prompts for the seven product mockups

Sean's brief (Dec 1): "very realistic, specific mockups ... for each piece of stuff that they would get ... a physical
product-looking mockup, just like what we did for Jay" and "doing the detail stuff and the design of the stuff, and
then putting it on Gemini to make it like a physical thing with Claude's design."

So Claude made the design of each thing (the real screens and printed pages, in Ana's brand, at 2x). Gemini only makes
it physical: the device, the paper, the light, the room. The design itself must come out unchanged.

## The files to attach

| part | attach first (the layout) | then attach (the exact pixels) |
|---|---|---|
| 01 · 30 days, one task a day | `tools/offer-art/mock/out/mock-01.png` | `out/pieces/mock-01-screen.png`, `mock-01-lock.png` |
| 02 · four live review calls | `out/mock-02.png` | `out/pieces/mock-02-call.png`, `mock-02-notes.png` |
| 03 · Ana AI Coach | `out/mock-03.png` | `out/pieces/mock-03-coach.png`, `mock-03-draft.png`, `mock-03-card.png` |
| 04 · the Bonus Vault | `out/mock-04.png` | `out/pieces/mock-04-vault.png` |
| 05 · The Exit Plan recordings | `out/mock-05.png` | `out/pieces/mock-05-rec.png`, `mock-05-sticky.png` |
| 06 · the worksheet pack | `out/mock-06.png` | `out/pieces/mock-06-cover.png`, `mock-06-spread.png` |
| 07 · First Sale Guarantee | `out/mock-07.png` | `out/pieces/mock-07-cert.png` |

The board (`mock-0N.png`) shows where each thing sits. The pieces are the same screens and pages at full size, so
Gemini can copy the text exactly. Attach them in the order listed; the prompts refer to them as image 1, image 2 and so on.

## How to run them

1. One chat per mockup. Attach the images, paste the prompt, then paste the **closing block** below it.
2. Size: **landscape 16:9, the largest size Gemini offers** (2K or 4K).
3. Make 01 first. When you like its room and light, attach your 01 result as an extra image for the other six and add:
   *"Same house, same light, same table and props style as the last attached photo, so the seven read as one set."*
4. **Save:** send the finished image to Claude (or drop it in the repo); it becomes `img/lab/mock-0N.webp`
   at **2160 x 1215** (the size Jay's mockups use), quality 85, next to the other `img/lab/` art.
5. If any screen or page text comes out changed, blurry or misspelled, don't fight it in Gemini. Use the
   **green-screen fallback** at the end: Gemini makes the scene with flat green screens and Claude lays the exact
   screen back on, matched to the angle (the method the hands photos already use).

## Closing block (paste under every prompt)

> Keep the attached designs exactly: every word, number, colour, font, icon, photo and layout stays as it is in the
> attached images, sharp and readable, as if the real screen or the real printed page was photographed. Do not
> redraw, translate, shorten or invent any text, do not add logos, app icons, watermarks or extra UI. Photorealistic,
> shot on a full-frame camera with a 50 mm lens, natural daylight from a window on the left, soft real shadows and
> contact shadows, real materials (aluminium, glass, paper fibre, wood grain, linen). The setting is a whitewashed
> village house on a Greek island: white plaster walls, blue painted wood, an olive-wood or pale oak table, a terracotta
> or white ceramic cup, a few sunflowers or bougainvillea where they fit, the Aegean visible through a window only if
> the prompt asks for it. Warm, calm, expensive, lived-in, not staged, no people's faces. Leave clean space around the
> objects so the image can be cropped to 16:9.

---

## 01 · 30 days, one task a day (laptop + phone, morning)

**What it shows:** the Day 1 task screen (Tue Jan 5, "Your Exit Number", 30 to 60 minutes, the worksheet filled in:
$3,000, $297, 11 sales a month) and the phone's lock screen the next morning: "Day 2 is unlocked".

> Make a photorealistic product photo from image 1. Image 2 is the exact laptop screen and image 3 is the exact phone
> lock screen.
>
> A silver MacBook Pro, open, on a pale olive-wood table in a whitewashed room, early morning. Image 2 fills the
> laptop display edge to edge. To the right of the laptop, an iPhone with a thin black bezel stands slightly angled on
> the table, its screen showing image 3 (the lock screen with the two notifications from The Exit Lab). Morning sun
> comes through an open window with blue wooden shutters on the left, drawing soft stripes across the table. A small
> cup of Greek coffee on a saucer and a glass jar with three sunflowers at the back edge of the table, slightly out of
> focus. Camera slightly above the table, three-quarter view, the laptop screen big and readable, the phone screen
> fully visible.

**Avoid:** a hand on the keyboard, a second screen, any glare that hides the text, a dark room.

**Follow-ups:** "The laptop screen text must match image 2 word for word; make the screen brighter and flatter."
"Turn the phone a little toward the camera so both notifications read."

**Output:** 16:9, largest size → `img/lab/mock-01.webp` (2160 x 1215).

---

## 02 · Four live review calls with Ana (desktop + notebook, afternoon)

**What it shows:** a live review call (call 2, What to Sell): Ana on camera, sharing the member's offer page and
marking it live ("Lead with this", "Keep $149"), the review order pinned in the chat with "On screen now", and the
notebook page the member wrote during the call.

> Make a photorealistic product photo from image 1. Image 2 is the exact monitor screen. Image 3 is the exact notebook
> page.
>
> A slim external monitor with a thin black bezel on an aluminium stand, on a wooden desk against a whitewashed wall,
> bright afternoon. Image 2 fills the monitor screen edge to edge: a video call with Ana on camera in the top right,
> the shared web page in the middle with pink pen marks, the chat panel with the pinned review order. In front of the
> monitor, lying at a slight angle on the desk, a real spiral notebook open to the page in image 3: blue lines, a pink
> margin, the handwriting in blue and pink ink and the yellow highlighter exactly as attached, with a pen resting
> across the bottom of the page. A white ceramic mug and a small potted olive tree at the edge.

**Avoid:** a second person, a webcam light flare, a keyboard covering the notebook.

**Follow-ups:** "Keep Ana's face on the call exactly as in image 2, do not change her face." "Make the notebook paper
real: slight curl, visible paper fibre, the ink sitting in the paper."

**Output:** 16:9 → `img/lab/mock-02.webp` (2160 x 1215).

---

## 03 · Ana AI Coach, every day (phone in hand at 10 pm + laptop + index card)

**What it shows:** the coach on the phone at 10:01 pm turning "I help mothers back from a career break get hired
again" into "Your first paid role after a career break", and on the laptop the coach reading the launch email as it's
written ("Lead with the CV feedback. It's what your readers asked about."). The index card is the sentence, kept.

> Make a photorealistic product photo from image 1. Image 2 is the exact phone screen, image 3 the exact laptop screen,
> image 4 the exact index card.
>
> Evening, about 10 pm, at a wooden kitchen table lit by one warm table lamp, the window behind dark blue with a few
> village lights. A woman's hand (no face, early 40s, short natural nails, one thin gold ring) holds an iPhone upright
> on the left, its screen showing image 2, bright and readable. Behind it on the right, an open silver MacBook showing
> image 3. In front, lying on the table, a real white index card with the handwriting from image 4 (blue and pink ink,
> yellow highlighter). A half-finished cup of mint tea.

**Avoid:** a face, a blurred phone screen, a cold blue light, a cluttered table.

**Follow-ups:** "The phone screen must be the sharpest thing in the photo." "Keep the yellow message bubbles and the
sunflower avatar exactly as in image 2."

**Output:** 16:9 → `img/lab/mock-03.webp` (2160 x 1215).

---

## 04 · The Bonus Vault (iPad + a kraft gift box)

**What it shows:** the vault library: "The Bonus Vault, 15 extra lessons, workshops and prompt packs", the full
workshop "Your First $1K After Corporate" with Ana's photo, Pricing, Workshops that convert and the six AI prompt
packs, yours on day 1.

> Make a photorealistic product photo from image 1. Image 2 is the exact iPad screen.
>
> An iPad Pro in landscape, thin black bezel, in a slim cream folio case standing on a linen tablecloth, its screen
> showing image 2 edge to edge. Next to it on the right, an open kraft-paper gift box with a pink lid leaning on its
> side and cream tissue paper inside, a round yellow sunflower sticker sealing the tissue, as if the vault had just
> been opened. Soft morning light, a sprig of bougainvillea and a small dish of figs at the back, out of focus.

**Avoid:** anything inside the box that has words on it, a person, a pencil on the screen.

**Follow-ups:** "Keep Ana's photo on the big card exactly as in image 2." "Make the six prompt pack cards stay readable."

**Output:** 16:9 → `img/lab/mock-04.webp` (2160 x 1215).

---

## 05 · The Exit Plan recordings (laptop on a terrace, golden hour)

**What it shows:** the Day 1 recording playing ("Here's the question I missed", her real slide, Ana on camera), all
three days to keep (Day 1 Find your first readers, Day 2 Choose a product worth building a business around, Day 3
From first sale to steady income) and a yellow sticky note with the parts to rewatch.

> Make a photorealistic product photo from image 1. Image 2 is the exact laptop screen, image 3 the exact sticky note.
>
> A silver MacBook Pro open on a small round table on a whitewashed terrace at golden hour, the Aegean and a few
> white houses soft in the background. Image 2 fills the screen edge to edge. A real square yellow sticky note with the
> handwriting from image 3 is stuck on the table to the right of the laptop, slightly curled at one corner. A glass of
> iced coffee and a pair of white wireless earbuds in their open case beside it. Warm low sun from the left, long soft
> shadows.

**Avoid:** sunset glare on the screen, a person, any brand logo on the earbuds or laptop lid.

**Follow-ups:** "The screen must stay bright enough to read in the sun." "Keep the slide text in the player exactly as in image 2."

**Output:** 16:9 → `img/lab/mock-05.webp` (2160 x 1215).

---

## 06 · The worksheet pack (printed spiral workbook)

**What it shows:** the printed pack: the cover ("The worksheet pack", Bonus 3, "This pack belongs to Back to Work")
and an open spread filled in by hand: the offer builder (who it's for, what they get, $149) and Your Exit Number
($3,000, $297 circled, 11 sales a month).

> Make a photorealistic product photo from image 1. Image 2 is the exact cover, image 3 the exact open spread (two A4
> pages).
>
> A printed A4 workbook with a gold wire spiral binding, lying open flat on a pale oak table, showing the spread in
> image 3: matte uncoated paper with a slight warm tooth, the handwriting in blue and pink ink and the yellow
> highlighter sitting in the paper. A second copy, closed, lies under it at an angle on the left, showing the cover in
> image 2. A yellow highlighter with its cap off and a pencil beside the book. Morning light through a shuttered window
> casts soft stripes across the pages. Top-down, slightly angled, so every handwritten word reads.

**Avoid:** glossy paper, a hand, extra printed text, a coffee ring over the writing.

**Follow-ups:** "The handwriting must stay word for word as in image 3." "Make it look printed on real paper, not a screen."

**Output:** 16:9 → `img/lab/mock-06.webp` (2160 x 1215).

---

## 07 · My First Sale Guarantee (framed certificate)

**What it shows:** the guarantee as a certificate: "My First Sale Guarantee. Your first sale, or every penny back.",
the three things to do (all ticked), February 28, 2027, "You bring the work. I carry the risk.", Ana's pink signature
and her pink wax seal.

> Make a photorealistic product photo from image 1. Image 2 is the exact certificate.
>
> The certificate in image 2, printed on heavy cream cotton paper with a soft deckled feel, in a thin natural oak frame
> with a white mat and real glass, leaning against a whitewashed wall on a wooden sideboard. The pink wax seal is a real
> raised wax seal with a little shine. Beside the frame, a small terracotta jug with three sunflowers and a folded
> linen napkin. Bright morning light from the left with a faint reflection on the glass that does not cover any text.
> Straight-on, slightly from above, the whole certificate readable.

**Avoid:** a gold ornate frame, glare over the words, a person, any extra stamps or ribbons.

**Follow-ups:** "Keep Ana's signature exactly as in image 2, in pink." "Make the yellow border pattern a fine printed
guilloche, not embroidery."

**Output:** 16:9 → `img/lab/mock-07.webp` (2160 x 1215).

---

## Green-screen fallback (when Gemini changes the screen text)

Re-run the same prompt with one change: attach only the board (image 1) and replace "showing image 2" with:

> The screen is filled edge to edge with flat, solid, bright green (#00FF00), nothing on it, no reflections, fully
> visible and not covered.

For printed things (06, 07), ask instead for "blank cream paper where the pages are". Send the result to Claude: the
exact piece from `out/pieces/` goes on top, warped to the screen's corners, with the scene's light and grain over it.

## What is a placeholder (needs Ana)

- **Bonus Vault titles:** only "Your First $1K After Corporate", "Pricing" and "Workshops that convert" are real.
  The six packs read "Prompt pack 1" to "Prompt pack 6"; the other lessons in the 15 are not shown. Swap in Ana's
  real titles when she sends them.
- **Review queue on the call (02):** "A newsletter for new teachers", "A parenting newsletter", "A health coaching
  newsletter" are neutral examples (the teacher one is her Day 2 example; the others come from the FAQ's list of
  niches). No real members are named.
- **Times on screens:** the 7:00 lock screen (01) and the 1.25x speed (05) are illustrative. Use the real unlock time
  if the platform has one.
- **The example newsletter** (Back to Work, The Return, $149, Sam, Lena, the $3,000 / $297 / 11 numbers) is the
  page's own example, as on the offer page.
