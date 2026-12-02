# The Exit Lab: every Gemini prompt, in run order (Dec 2)

**This file supersedes** `GEMINI-mockup-prompts.md`, `GEMINI-fit-prompts.md` and the hands photos in
`GEMINI-PROMPTS.md`. Those files stay for the record; use this one.

Sean (Dec 2): "I want to make Gemini for each piece of stuff, everything inside the Exit Lab, each of them. I don't want
them to be mere graphics. They should either be real stuff, or we could do mixed media, but mostly I want them
physical, real. Need to fix and make the UI realistic if it's a screen."

So every prompt below asks for a **real photograph of real objects in a real room in Greece**. Gemini doesn't design
anything. Claude designed every screen and printed page as realistic UI (macOS menu bar and Safari, iOS status bar and
keyboard, a call app, a messages-style chat, an iPad library, a checkout, a newsletter editor, a calendar), and Gemini
only makes them physical: the device, the paper, the light, the room.

**How we read "add your January to the 60 minutes":** the January section on /program is titled *"Your January, 30 to
60 minutes at a time."* (the four week screens). We made Gemini prompts for that section (J1 to J4), and also one for
*"It fits in the hours you already have"* (the evening calendar, H), in case that is the section he meant. If he meant
only one of them, skip the other.

---

## Run order

| # | what | device or object | attach (in this order) | save as |
|---|---|---|---|---|
| 1 | 01 · 30 days, one task a day | MacBook + iPhone | `mock-01.png`, `mock-01-screen.png`, `mock-01-lock.png` | `img/lab/mock-01.webp` |
| 2 | 02 · four live review calls | monitor + notebook | `mock-02.png`, `mock-02-call.png`, `mock-02-notes.png` | `img/lab/mock-02.webp` |
| 3 | 03 · Ana AI Coach | iPhone in hand + MacBook + index card | `mock-03.png`, `mock-03-coach.png`, `mock-03-draft.png`, `mock-03-card.png` | `img/lab/mock-03.webp` |
| 4 | 04 · the Bonus Vault | iPad + kraft gift box | `mock-04.png`, `mock-04-vault.png` | `img/lab/mock-04.webp` |
| 5 | 05 · The Exit Plan recordings | MacBook on a terrace + sticky note | `mock-05.png`, `mock-05-rec.png`, `mock-05-sticky.png` | `img/lab/mock-05.webp` |
| 6 | 06 · the worksheet pack | printed spiral workbook | `mock-06.png`, `mock-06-cover.png`, `mock-06-spread.png` | `img/lab/mock-06.webp` |
| 7 | 07 · First Sale Guarantee | framed certificate | `mock-07.png`, `mock-07-cert.png` | `img/lab/mock-07.webp` |
| 8 | J1 · Week 1, the replies | MacBook, 9:43 pm | `jan-01.png`, `jan-01-inbox.png` | `img/lab/jan-01.webp` |
| 9 | J2 · Week 2, the checkout | MacBook, 9:12 pm | `jan-02.png`, `jan-02-checkout.png` | `img/lab/jan-02.webp` |
| 10 | J3 · Week 3, the offer page | iPhone in hand | `jan-03.png`, `jan-03-offer.png` | `img/lab/jan-03.webp` |
| 11 | J4 · Week 4, the send | MacBook + iPhone, 8 am | `jan-04.png`, `jan-04-send.png`, `jan-04-replies.png` | `img/lab/jan-04.webp` |
| 12 | H · the hours you already have | iPhone in hand after dinner | `hours.png`, `hours-cal.png` | `img/lab/hours.webp` |
| 13 | Fit · "Join if you" | Ana's avatar style (drawn, see note) | `img/fav/header-ana.png` | `img/lab/fit-yes.webp` |
| 14 | Fit · "Don't join if you" | Ana's avatar style (drawn, see note) | `img/fav/header-ana.png` | `img/lab/fit-no.webp` |

All the attachments are in `tools/offer-art/mock/out/`: the boards (`mock-0N.png`, `jan-0N.png`, `hours.png`) are in
`out/` and the pieces (one screen or page each, 2x, every word sharp) are in `out/pieces/`. The board is image 1 and
shows where everything sits; the pieces are the exact pixels Gemini must keep.

## How to run them

1. One Gemini chat per row. Attach the images in the order of the table, paste the prompt, then paste the
   **closing block** under it.
2. Ask for the largest size Gemini offers, in the aspect ratio each prompt states.
3. Run 01 first. When its room and light feel right, attach your 01 result as an extra last image for every later
   prompt and add: *"Same house, same light, same table and props style as the last attached photo, so the set reads as
   one shoot."*
4. **Save:** send each result to Claude or drop it in the repo. Claude saves it as the file in the table (webp, quality
   85) at the size each prompt states, checks every word against the piece, and wires it into the page.
5. If any screen or page text comes out changed, blurry or misspelled, use the **green-screen fallback** at the end.
   Don't fight it in Gemini.

## Closing block (paste under prompts 1 to 12)

> Keep the attached screens and printed pages exactly: every word, number, colour, font, icon, photo, menu bar and
> layout stays as it is in the attached pieces, sharp and readable, as if the real screen or the real printed page was
> photographed. Do not redraw, translate, shorten or invent any text. Do not add logos, app icons, watermarks, stickers
> or extra interface. Screens are lit from inside, slightly brighter than the room, with a faint natural reflection only
> near the edges, never over the text. Photorealistic, a real photograph shot on a full-frame camera, natural light,
> real soft shadows and contact shadows, real materials (aluminium, glass, paper fibre, wood grain, linen, ceramic),
> slight film grain. The setting is a lived-in whitewashed village house on a Greek island: white plaster walls, blue
> painted wood, a pale oak or olive-wood table, terracotta and white ceramics, a few sunflowers or bougainvillea where
> they fit, the Aegean through a window only when the prompt asks for it. Warm, calm, expensive, not staged, no faces
> unless the prompt says so, no text anywhere except on the attached screens and pages. Leave clean space around the
> objects so the photo can be cropped.

---

## 1 · 30 days, one task a day (MacBook + iPhone, the morning of Day 1)

**What the screens show:** The Exit Lab in Safari on Tue Jan 5: Day 1 · Your Exit Number, unlocked this morning, the
task with two steps ticked, the worksheet ($3,000, $297 chosen, 11 sales a month at $297), Week 1 in the sidebar with
the next days locked. The phone is the next morning's lock screen: "Day 2 is unlocked: what people already ask you
for."

> A real photograph. Image 1 is the layout. Image 2 is the exact laptop screen, image 3 the exact phone screen.
>
> A silver MacBook Air, open, on a pale olive-wood kitchen table in a whitewashed village house, early morning. Image 2
> fills the laptop display edge to edge, including the menu bar at the top. To the right, an iPhone with a thin black
> bezel lies at a slight angle on the table, its screen showing image 3. A small cup of Greek coffee on a saucer and a
> glass jar with three sunflowers at the back of the table, a little out of focus. Morning sun comes through an open
> window with blue wooden shutters on the left and lays soft stripes across the table.
>
> Camera: 35 mm lens, three-quarter view from slightly above (about 30 degrees), focus on the laptop screen.
> Light: low warm morning sun from the left, soft fill from the white walls.

**Keep exactly:** both screens, word for word. **Avoid:** a hand on the keyboard, a second screen, glare over text, a
dark room. **Follow-ups:** "The laptop screen must match image 2 word for word; make it brighter and flatter." "Turn
the phone a little toward the camera so both notifications read."

**Output:** 16:9, largest size. Saved as `img/lab/mock-01.webp`, 2160 x 1215.

---

## 2 · Four live review calls with Ana (monitor + notebook, afternoon)

**What the screen shows:** live review call 2 (What to Sell) in a dark video-call window: Ana on camera (her real
photo), her shared window with the member's offer page, the line she circled in pink ("Lead with this", "Keep $149"),
the review order pinned in the chat ("on screen now", "3 to 5 reviews on every call"). The notebook page is what the
member wrote during the call.

> A real photograph. Image 1 is the layout. Image 2 is the exact monitor screen, image 3 the exact notebook page.
>
> A slim external monitor with a thin black bezel on an aluminium stand, on a wooden desk against a whitewashed wall,
> bright afternoon. Image 2 fills the monitor edge to edge. In front of it, lying at a slight angle, a real spiral
> notebook open to the page in image 3: blue rules, a pink margin, blue and pink handwriting and yellow highlighter
> exactly as attached, a pen across the bottom of the page. A white mug and a small potted olive tree at the edge.
>
> Camera: 35 mm, eye level slightly above the desk, monitor and notebook both in focus. Light: soft daylight from a
> window on the left.

**Keep exactly:** Ana's face exactly as in image 2 (never change it), every word on the call and the notebook.
**Avoid:** a second person, a webcam flare, a keyboard over the notebook. **Follow-up:** "Make the notebook paper real:
slight curl, paper fibre, the ink sitting in the paper."

**Output:** 16:9. Saved as `img/lab/mock-02.webp`, 2160 x 1215.

---

## 3 · Ana AI Coach, every day (iPhone in hand at 10 pm + MacBook + index card)

**What the screens show:** the coach as a messages-style chat at 10:01 pm turning "I help mothers back from a career
break get hired again" into "Your first paid role after a career break", with the keyboard up and the next question
typed ("Which one would people pay for?"). The laptop shows the coach reading the Day 18 launch email: "Lead with the
CV feedback. It's what your readers asked about." The index card is the sentence, kept.

> A real photograph. Image 1 is the layout. Image 2 is the exact phone screen, image 3 the exact laptop screen, image
> 4 the exact index card.
>
> Evening, about 10 pm, at a wooden kitchen table lit by one warm table lamp, the window behind dark blue with a few
> village lights. A woman's hand (no face; early 40s, short natural nails, one thin gold ring, the cuff of an oatmeal
> knit sleeve) holds an iPhone upright on the left, thumb near the keyboard, its screen showing image 2, bright and
> sharp. Behind it on the right, an open silver MacBook showing image 3. In front, on the table, a real white index
> card with the handwriting from image 4. A half-finished cup of mint tea.
>
> Camera: 50 mm, close, from just behind the shoulder, focus on the phone. Light: one warm lamp from the right, the
> screens adding cool light on the hand.

**Keep exactly:** both screens and the card, word for word; the yellow message bubbles and the sunflower avatar.
**Avoid:** a face, a blurred phone screen, a cold blue cast. **Follow-up:** "The phone screen must be the sharpest
thing in the photo."

**Output:** 16:9. Saved as `img/lab/mock-03.webp`, 2160 x 1215.

---

## 4 · The Bonus Vault (iPad + kraft gift box)

**What the screen shows:** The Bonus Vault in Safari on an iPad: "15 extra lessons, workshops and prompt packs", the
full workshop "Your First $1K After Corporate" with Ana's photo, Pricing, Workshops that convert, and the six AI prompt
packs.

> A real photograph. Image 1 is the layout. Image 2 is the exact iPad screen.
>
> An iPad Pro in landscape in a slim cream folio case, standing on a linen tablecloth, its screen showing image 2 edge
> to edge. To its right, an open kraft-paper gift box with a pink lid leaning on its side and cream tissue paper inside,
> sealed with a round yellow sunflower sticker, as if the vault had just been opened. A sprig of bougainvillea and a
> small dish of figs at the back, out of focus.
>
> Camera: 50 mm, straight on, slightly above. Light: soft morning daylight from the left.

**Keep exactly:** Ana's photo on the big card, every title on the screen. **Avoid:** anything inside the box with words
on it, a person, a pencil on the screen.

**Output:** 16:9. Saved as `img/lab/mock-04.webp`, 2160 x 1215.

---

## 5 · The Exit Plan recordings (MacBook on a terrace at golden hour)

**What the screen shows:** the Day 1 recording playing in The Exit Lab (her real slide "Here's the question I missed",
Ana on camera), the three days to keep (Day 1 Find your first readers, Day 2 Choose a product worth building a business
around, Day 3 From first sale to steady income) and the moments to jump to. The sticky note lists what to rewatch.

> A real photograph. Image 1 is the layout. Image 2 is the exact laptop screen, image 3 the exact sticky note.
>
> A silver MacBook Air open on a small round table on a whitewashed terrace at golden hour, the Aegean and a few white
> houses soft in the background. Image 2 fills the screen edge to edge. A real square yellow sticky note with the
> handwriting from image 3 is stuck to the table on the right, one corner slightly curled. A glass of iced coffee and a
> pair of plain white earbuds in an open case beside it.
>
> Camera: 35 mm, three-quarter view, screen in focus, background softly blurred. Light: warm low sun from the left,
> long soft shadows, the screen still bright enough to read.

**Keep exactly:** the slide text and Ana's face in the player. **Avoid:** sunset glare on the screen, a person, any logo
on the earbuds or the laptop lid.

**Output:** 16:9. Saved as `img/lab/mock-05.webp`, 2160 x 1215.

---

## 6 · The worksheet pack (printed spiral workbook)

**What the pages show:** the cover ("The worksheet pack", Bonus 3, "This pack belongs to Back to Work") and an open
spread filled in by hand: the offer builder (who it's for, what they get, $149, notes from live review call 2) and Your
Exit Number ($3,000, $297 circled, 11 sales a month).

> A real photograph. Image 1 is the layout. Image 2 is the exact cover, image 3 the exact open spread (two A4 pages).
>
> A printed A4 workbook with a gold wire spiral binding lying open flat on a pale oak table, showing the spread in
> image 3: matte uncoated paper with a warm tooth, the blue and pink handwriting and yellow highlighter sitting in the
> paper. A second copy, closed, lies under it at an angle on the left, showing the cover in image 2. A yellow highlighter
> with its cap off and a pencil beside the book.
>
> Camera: 50 mm, top-down with a slight tilt, every handwritten word readable. Light: morning sun through a shuttered
> window, soft stripes across the pages.

**Avoid:** glossy paper, a hand, extra printed text, a coffee ring over the writing. **Follow-up:** "Make it look printed
on real paper, not a screen."

**Output:** 16:9. Saved as `img/lab/mock-06.webp`, 2160 x 1215.

---

## 7 · My First Sale Guarantee (framed certificate)

**What it shows:** "My First Sale Guarantee. Your first sale, or every penny back.", the three conditions ticked
(complete the 30 daily tasks, join at least 3 of the 4 live review calls, send your sales email to at least 10 real
people), February 28, 2027, "You bring the work. I carry the risk.", Ana's pink signature and her pink wax seal.

> A real photograph. Image 1 is the layout. Image 2 is the exact certificate.
>
> The certificate in image 2, printed on heavy cream cotton paper, in a thin natural oak frame with a white mat and
> real glass, leaning against a whitewashed wall on a wooden sideboard. The pink wax seal is a real raised wax seal
> with a little shine. Beside the frame, a small terracotta jug with three sunflowers and a folded linen napkin.
>
> Camera: 50 mm, straight on, slightly from above, the whole certificate readable. Light: bright morning light from
> the left, a faint reflection on the glass that covers no text.

**Keep exactly:** Ana's signature, in pink, exactly as in image 2. **Avoid:** a gold ornate frame, glare over the
words, ribbons or extra stamps. **Follow-up:** "The yellow border is a fine printed guilloche, not embroidery."

**Output:** 16:9. Saved as `img/lab/mock-07.webp`, 2160 x 1215.

---

## J1 · Week 1, the replies (MacBook, the evening of Day 7)

**What the screen shows:** the example writer's inbox at 9:43 pm on Mon Jan 11: "You invited 10 people at 8:31 pm",
then six replies, each labelled (Sam: "Would $149 include feedback on my CV?", the price; Lena: "Call it The Return.",
the name; Priya, Dana, Jo, Maya).

> A real photograph. Image 1 is the layout. Image 2 is the exact laptop screen.
>
> 9:45 pm, a silver MacBook Air open on the corner of a wooden kitchen table in a whitewashed house, image 2 filling
> the screen. A child's drawing and two crayons pushed to the side, a glass of water, a phone face down. One warm
> pendant lamp above, the rest of the room dim and cosy, a blue shutter closed behind.
>
> Camera: 35 mm, three-quarter view from where you would sit, screen in focus. Light: the warm lamp plus the glow of
> the screen.

**Keep exactly:** every name, subject, reply and label on the screen. **Avoid:** a face, a messy desk that covers the
screen. **Output:** 16:9. Saved as `img/lab/jan-01.webp`, 2160 x 1215.

---

## J2 · Week 2, the checkout (MacBook, Day 14)

**What the screen shows:** the example writer's own checkout for The Return ($149.00, six weeks, one payment) in test
mode, the test card 4242, "Paid $149.00" and "Payment succeeded, $149.00, Visa ending 4242".

> A real photograph. Image 1 is the layout. Image 2 is the exact laptop screen.
>
> 9:15 pm, a silver MacBook Air on a small wooden desk under a window with blue shutters closed for the night, image 2
> filling the screen. An open paper notebook beside it with a pen, a mug of tea, a small lamp with a linen shade.
>
> Camera: 35 mm, slightly from the side, screen sharp. Light: warm desk lamp from the left plus the screen glow.

**Keep exactly:** the prices, the test card number and the success message. **Avoid:** a real bank card in the scene, a
hand, any other screen. **Output:** 16:9. Saved as `img/lab/jan-02.webp`, 2160 x 1215.

---

## J3 · Week 3, the offer page (iPhone in hand)

**What the screen shows:** the example offer page on a phone ("Your first paid role after a career break.", the three
things, "Join The Return · $149") with Ana AI Coach's note arriving at the top: "Lead with the CV feedback. It's what
your readers asked about."

> A real photograph. Image 1 is the layout. Image 2 is the exact phone screen.
>
> A woman's hand (no face; early 40s, short natural nails, one thin gold ring, an oatmeal knit sleeve) holds an iPhone
> upright, its screen showing image 2, above a café table on a whitewashed terrace in the morning. A cup of Greek
> coffee and a glass of water on the table, out of focus, the sea a soft blue line behind.
>
> Camera: 50 mm, close, phone filling about a third of the frame, screen pin sharp. Light: soft shade, bright morning
> behind.

**Keep exactly:** the notification and the page, word for word. **Avoid:** a face, glare on the screen, a second phone.
**Output:** 4:5 portrait, largest size. Saved as `img/lab/jan-03.webp`, 1600 x 2000.

---

## J4 · Week 4, the send (MacBook + iPhone, launch morning)

**What the screens show:** the last-call post in a newsletter editor ("Last call: The Return closes tonight") with the
dialog "Send to everyone now? This post will be emailed to 1,214 subscribers", the cursor on Send now; the phone shows
the replies 14 minutes later (Jo, Priya, Sam, Maya).

> A real photograph. Image 1 is the layout. Image 2 is the exact laptop screen, image 3 the exact phone screen.
>
> 8 am, a silver MacBook Air on a white kitchen counter by an open window with blue shutters, image 2 on the screen.
> An iPhone lies beside it, face up, showing image 3. A cup of coffee, a bowl of lemons, morning sun.
>
> Camera: 35 mm, three-quarter view, both screens readable. Light: bright morning sun from the window on the left.

**Keep exactly:** both screens, word for word, including 1,214. **Avoid:** a hand on the trackpad, glare. **Output:**
16:9. Saved as `img/lab/jan-04.webp`, 2160 x 1215.

---

## H · It fits in the hours you already have (the phone's calendar, after dinner)

**What the screen shows:** the calendar for Wednesday, January 6 (Day 2): Dinner 6:00 to 7:00 pm, The Exit Lab · Day
2: what people already ask you for 8:30 to 9:15 pm, List the questions you get asked most 9:15 to 10:00 pm, Ask the
coach: which one would people pay for? 10:00 pm. It is 7:41 pm. This is the "I have a job" evening; the page's two
other evenings can be shot the same way later.

> A real photograph. Image 1 is the layout. Image 2 is the exact phone screen.
>
> 7:40 pm, a woman's hand (no face; same hand, ring and sleeve as the other photos) holds an iPhone showing image 2,
> above a kitchen table where dinner has just finished: two plates pushed back, a bowl of salad, a glass of wine, a
> folded linen napkin, a child's cup. Warm lamp light, the window behind deep blue.
>
> Camera: 50 mm, close, over the shoulder, the phone screen pin sharp, the table softly out of focus. Light: one warm
> lamp, the screen glow on the fingers.

**Keep exactly:** every event title and time. **Avoid:** a face, a cold light, food covering the phone. **Output:** 4:5
portrait. Saved as `img/lab/hours.webp`, 1600 x 2000.

---

## Fit · the two "Is this for you?" column pictures (copied from GEMINI-fit-prompts.md)

These two stay drawn, the one exception to "physical, real": Sean asked for them in the style of Ana's favicon avatar
(Dec 1: "I want it to look like the favicon avatar of Ana and have it in the same way"). The text below is unchanged,
except that the files are now saved as webp.

Attach Ana's favicon avatar (`img/fav/header-ana.png`) as the style reference with each prompt. Save the results as
`img/lab/fit-yes.webp` and `img/lab/fit-no.webp` (or send them over) and they go at the top of each column.

### Style block (paste with both)

> Draw in exactly the style of the attached avatar: the same hand-drawn cartoon look, bold warm-black ink outlines of
> the same weight, flat colours with a light crayon texture, big round pink blush on the cheeks, expressive eyes with
> lashes, a big open friendly smile, simple rounded hands. Keep her copper-red long hair, green-hazel eyes and
> freckle-free skin exactly as in the reference so she is recognisably the same character. Palette: sunflower yellow
> #FFD400, Greek blue #1B63A9, hot pink #DF098A, warm cream #FFFCF7, ink #1A1412. Plain cream background (#FFFCF7),
> no scenery beyond the props named, square 1:1, 2048 × 2048, the character centred with generous margin. No text, no
> letters, no logos, no watermark.

### Image 1: "Join if you"

> The same character, in her cosy home in Greece in the evening, sitting at a small wooden table with an open laptop
> and a cup of coffee. She is happily ticking a box on a paper checklist with a pencil, one task done, looking pleased
> and focused. A small sunflower in a jar on the table. Warm lamp light, calm and capable mood: someone who does the
> work one small step at a time.

### Image 2: "Don't join if you"

> The same character, lying back on a sofa with her feet up, scrolling her phone, a closed laptop gathering a little
> dust on the cushion beside her and an untouched checklist on the floor. She looks relaxed and a little sheepish, as
> if waiting for results to arrive on their own. Light and playful, never mean or sad.

**Output:** 1:1, 2048 x 2048. Saved as `img/lab/fit-yes.webp` and `img/lab/fit-no.webp`.

---

## Green-screen fallback (when Gemini changes the screen text)

Run the same prompt with only image 1 attached, and replace "image N fills the screen" with:

> The screen is filled edge to edge with flat, solid, bright green (#00FF00), nothing on it, no reflections, fully
> visible and not covered.

For printed things (6 and 7), ask for "blank cream paper where the pages are". Send the result to Claude: the exact
piece from `out/pieces/` goes back on, warped to the screen's corners, with the scene's light and grain over it.

## Placeholders that need Ana

- **Bonus Vault titles:** only "Your First $1K After Corporate", "Pricing" and "Workshops that convert" are real. The
  six packs read "Prompt pack 1" to "Prompt pack 6".
- **The Lab's own web address:** the screens show `howwegrowtoday.com`, her real domain, because the Lab's platform and
  address aren't known yet. Swap in the real one.
- **The review queue on the call:** "A newsletter for new teachers" (her Day 2 example), "A parenting newsletter" and "A
  health coaching newsletter" (niches from the FAQ) are neutral examples. No real members are named.
- **Times and dates on screens:** the clock times (7:00 and 7:42 am, 9:18, 9:43 and 9:47 pm, 7:41 pm), the player
  position (18:42) and the launch's last day (Fri Jan 29, read from Day 25 "Close") are illustrative.
- **The example newsletter:** Back to Work, The Return, $149, Sam, Lena, Priya, Dana, Jo, Maya, 1,214 subscribers,
  you@backtowork.test and the $3,000 / $297 / 11 numbers are the page's own example, as on /program.
