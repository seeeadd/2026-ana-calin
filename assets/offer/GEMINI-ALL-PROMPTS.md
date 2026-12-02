# The Exit Lab: every Gemini prompt, in run order (Dec 2, round 3)

**This file supersedes** `GEMINI-mockup-prompts.md`, `GEMINI-fit-prompts.md` and the hands photos in
`GEMINI-PROMPTS.md`. Those files stay for the record; use this one.

Sean (Dec 2): "I want to make Gemini for each piece of stuff, everything inside the Exit Lab, each of them. I don't want
them to be mere graphics. They should either be real stuff, or we could do mixed media, but mostly I want them
physical, real. Need to fix and make the UI realistic if it's a screen."

Every prompt asks for a **real photograph of real objects in a real room in Greece**. Claude designed every screen
and printed page as real software and real print (`tools/offer-art/mock/`). Gemini makes only the physical world: the
devices, the paper, the light, the room.

**How we read "add your January to the 60 minutes":** the January section on /program is titled *"Your January, 30 to
60 minutes at a time."*, so J1 to J4 cover its four week screens. We also made H for *"It fits in the hours you
already have"* (the evening calendar) in case that was the one he meant. If he meant only one, skip the other.

---

## The method (read once)

**Plan A for every laptop, monitor and iPad screen: the green plate.** Gemini photographs the device with its screen
filled with flat green. Claude then puts the exact screen back on, warped to the screen's corners, with the room's
light, reflection and grain over it. That way no word can come out changed. Attach the board (image 1) only as the
layout reference.

**Phones held in a hand:** the hand holds the phone by its edges, **the thumb on the frame edge, never over the
screen**. Phones get the green plate too, unless the prompt says to attach the screen.

**Paper (notebook, index card, sticky note, workbook, certificate):** attach the exact page; Gemini prints it on real
paper. If the handwriting changes, ask for blank paper and Claude lays the page on.

**Two frames per laptop (G1).**
- **Wide:** the whole scene, 16:9, saved as `img/lab/<name>.webp` at 2160 x 1215.
- **Close-up:** the camera moves in until the left two thirds of the laptop screen fill a **16:10** frame, saved as
  `img/lab/<name>-z.webp` at 1600 x 1000. Keep everything that matters inside the **centre 4:5** (800 x 1000), so the
  phone crop still works. Claude fills it with the `-z` piece: the same window with the page at 150% zoom, menu bar and
  toolbar unchanged.
- The pink dashed rectangle on each board marks the close-up.

**Files.** Boards are in `tools/offer-art/mock/out/` and pieces are in `tools/offer-art/mock/out/pieces/`.

**How to run.**
1. Use one Gemini chat per prompt. Attach what the prompt lists, paste the prompt, then paste the closing block.
2. Ask for the largest size, in the aspect ratio given.
3. Run 0 first. When its room and light feel right, attach your 0 result as an extra last image for every later prompt
   and add: *"Same house, same light, same table and props style as the last attached photo, so the set reads as one
   shoot."*
4. Send each result to Claude. Claude puts the screens on, checks every word against the piece, saves the file named in
   the prompt (webp, quality 85) and wires it into the page.

## Closing block (paste under prompts 0 to 12)

> A real photograph shot on a full-frame camera, natural light, real soft shadows and contact shadows, real materials
> (aluminium, glass, paper fibre, wood grain, linen, ceramic), slight film grain. Every laptop, monitor and iPad screen
> is filled edge to edge with flat, solid, bright green (#00FF00): nothing on it, no reflections, the whole screen
> visible and never covered. Phones show the attached screen exactly, or flat green if the prompt says so; a hand holds
> a phone by its edges with the thumb on the frame edge, never over the screen. Printed pages keep every word and mark
> exactly as attached. No logos on any device (no Apple logo on a lid or back), no brand names on cups, earbuds or
> notebooks. No text anywhere except on the attached pages. The setting is a lived-in whitewashed village house on a
> Greek island: white plaster walls, blue painted wood, a pale oak or olive-wood table, terracotta and white ceramics, a
> few sunflowers or bougainvillea where they fit, the Aegean through a window only when the prompt asks for it. Warm,
> calm, expensive, not staged, no faces unless the prompt says so. Leave clean space around the objects so the photo
> can be cropped.

---

## Run order

| # | what | attach | screens Claude puts on | save as |
|---|---|---|---|---|
| 0 | kit · still life (Day 3 + the coach) | `still.png` | `still-screen.png` / `-z`, `still-coach3.png` | `img/lab/kit-still.webp`, `kit-still-z.webp` |
| H0 | hero · Ana live on Day 2 | `hero.png` | `hero-live.png` | `img/lab/hero-live.webp`, `hero-live-z.webp` |
| 1 | 01 · 30 days, one task a day | `mock-01.png`, `mock-01-lock.png` | `mock-01-screen.png` / `-z` | `img/lab/mock-01.webp`, `mock-01-z.webp` |
| 2 | 02 · four live review calls | `mock-02.png`, `mock-02-notes.png` | `mock-02-call.png` | `img/lab/mock-02.webp` |
| 3 | 03 · Ana AI Coach | `mock-03.png`, `mock-03-card.png` | `mock-03-coach.png`, `mock-03-draft.png` / `-z` | `img/lab/mock-03.webp`, `mock-03-z.webp` |
| 4 | 04 · the Bonus Vault | `mock-04.png` | `mock-04-vault.png` | `img/lab/mock-04.webp` |
| 5 | 05 · The Exit Plan recordings | `mock-05.png`, `mock-05-sticky.png` | `mock-05-rec.png` / `-z` | `img/lab/mock-05.webp`, `mock-05-z.webp` |
| 6 | 06 · the worksheet pack | `mock-06.png`, `mock-06-cover.png`, `mock-06-spread.png` | (paper) | `img/lab/mock-06.webp` |
| 7 | 07 · First Sale Guarantee | `mock-07.png`, `mock-07-cert.png` | (paper) | `img/lab/mock-07.webp` |
| 8 | J1 · Week 1, the replies | `jan-01.png` | `jan-01-inbox.png` / `-z` | `img/lab/jan-01.webp`, `jan-01-z.webp` |
| 9 | J2 · Week 2, the checkout | `jan-02.png` | `jan-02-checkout.png` / `-z` | `img/lab/jan-02.webp`, `jan-02-z.webp` |
| 10 | J3 · Week 3, the offer page | `jan-03.png`, `jan-03-offer.png` | (phone, attached) | `img/lab/jan-03.webp` |
| 11 | J4 · Week 4, the send | `jan-04.png`, `jan-04-replies.png` | `jan-04-send.png` / `-z` | `img/lab/jan-04.webp`, `jan-04-z.webp` |
| 12 | H · the hours you already have | `hours.png`, `hours-cal.png` | (phone, attached) | `img/lab/hours.webp` |
| 13 | Fit · "Join if you" | `img/fav/header-ana.png` | (drawn) | `img/lab/fit-yes.webp` |
| 14 | Fit · "Don't join if you" | `img/fav/header-ana.png` | (drawn) | `img/lab/fit-no.webp` |

**Time continuity (G4).** Each photo's light matches the clock on its screens:
- 0: Thu Jan 7, 9:58 pm
- H0: Wed Dec 9, 7 pm in Greece (noon New York)
- 1: Tue Jan 5, 7:42 am, laptop and phone the same morning
- 2: afternoon
- 3: about 10 pm
- 5: Tue Jan 5, 9:18 pm, evening light (not golden hour)
- J1: Mon Jan 11, 9:43 pm
- J2: Mon Jan 18, 9:12 pm
- J3: morning
- J4: Fri Jan 29, 8:14 am, laptop and phone both at 8:14
- H: Wed Jan 6, 7:41 pm

---

## 0 · Kit: the still life (interim picture for "Everything inside")

**What the screens show:** The Exit Lab on Day 3, *Choose your reader* (two of three steps ticked, "Mothers going back to
work after a career break." on the working page). The phone shows the coach thread: "Is my reader too broad?" /
"Narrow it: mothers going back after a one to five year break." / "That's her. Writing it down."

> A real photograph. Image 1 is the layout. Thursday 9:58 pm, a silver laptop open on a pale olive-wood kitchen table
> in a whitewashed village house, the screen flat green. An iPhone lies on the table to the right of the laptop, face
> up at a slight angle, its screen flat green. A white index card and a pencil beside the phone, a cup of mint tea, one
> warm table lamp, the window behind deep blue with a few village lights.
>
> Camera: 35 mm, three-quarter view from where you would sit, about 30 degrees above the table, laptop screen in focus.
> Light: one warm lamp from the right, the screens' glow on the table.

**Then a second frame (close-up):** *"Same photo, the camera moved in: the left two thirds of the laptop screen fill a
16:10 frame, the edge of the phone just entering at the right, everything important inside the centre 4:5."*

**Output:** 16:9 saved as `img/lab/kit-still.webp` (2160 x 1215), and the 16:10 close-up saved as
`img/lab/kit-still-z.webp` (1600 x 1000).

---

## H0 · Hero: Ana live on Day 2 (her real frame on a laptop)

**What the screen shows:** the call in full screen, speaker view: Ana's real video frame (her studio, the painting wall),
"The Exit Plan · Day 2 · Live", Recording, your own camera off in the corner.

> A real photograph. Image 1 is the layout. 7 pm in a whitewashed village house in Greece: a silver laptop open on a
> wooden table, its screen flat green, a notebook open beside it with a pen, a glass of water, a small vase of
> sunflowers. Dusk outside a window with blue shutters, one warm lamp inside. Someone is about to watch a live workshop.
>
> Camera: 50 mm, eye level with the table, the screen square to the camera and in focus, the room soft behind.
> Light: warm lamp from the left, blue dusk from the window.

**Keep:** Ana's face is never generated: the screen stays green and her real frame goes on afterwards.
**Close-up:** *"Same photo, closer: the screen fills a 16:10 frame."* Claude uses the centre of `hero-live.png`.
**Output:** `img/lab/hero-live.webp` (2160 x 1215) and `img/lab/hero-live-z.webp` (1600 x 1000).

---

## 1 · 30 days, one task a day (laptop + phone, the morning of Day 1)

**What the screens show:** The Exit Lab in Safari on Tue Jan 5: Day 1 · Your Exit Number, unlocked this morning, two
steps ticked, the worksheet ($3,000, $297 chosen, 11 sales a month at $297). The phone is the lock screen at 7:42 with
"Day 1 is unlocked: your Exit Number."

> A real photograph. Image 1 is the layout, image 2 the exact phone screen. Early morning, a silver laptop open on a
> pale olive-wood kitchen table, its screen flat green. To the right, an iPhone lies at a slight angle on the table,
> showing image 2. A small cup of Greek coffee on a saucer and a glass jar with three sunflowers at the back. Morning
> sun through an open window with blue wooden shutters lays soft stripes across the table.
>
> Camera: 35 mm, three-quarter view, about 30 degrees above the table. Light: low warm morning sun from the left.

**Avoid:** a hand on the keyboard, a dark room. **Close-up:** as in 0. **Output:** `img/lab/mock-01.webp` (2160 x 1215)
and `img/lab/mock-01-z.webp` (1600 x 1000).

---

## 2 · Four live review calls with Ana (monitor + notebook, afternoon)

**What the screen shows:** live review call 2 (What to Sell): Ana on camera, her shared window with the member's offer
page, her pink circle "Lead with this" and "Keep $149", the review order pinned in the chat. The notebook page is what
the member wrote during the call.

> A real photograph. Image 1 is the layout, image 2 the exact notebook page. A slim external monitor with a thin black
> bezel on an aluminium stand, on a wooden desk against a whitewashed wall, bright afternoon, the monitor screen flat
> green. In front of it, at a slight angle, a real spiral notebook open to the page in image 2 (blue rules, a pink
> margin, the blue and pink handwriting and the yellow highlighter exactly as attached), a pen across the bottom. A
> white mug and a small potted olive tree at the edge.
>
> Camera: 35 mm, slightly above desk height. Light: soft daylight from a window on the left.

**Avoid:** a second person, a keyboard over the notebook. **Output:** `img/lab/mock-02.webp` (2160 x 1215).

---

## 3 · Ana AI Coach, every day (phone in hand at 10 pm + laptop + index card)

**What the screens show:** the coach at 10:01 pm turning "I help mothers back from a career break get hired again" into
"Your first paid role after a career break", the keyboard up. The laptop shows the coach reading the Day 18 launch
email: "Lead with the CV feedback. It's what your readers asked about." The index card is the sentence, kept.

> A real photograph. Image 1 is the layout, image 2 the exact index card. About 10 pm, a wooden kitchen table lit by one
> warm lamp, the window behind dark blue. A woman's hand (no face; early 40s, short natural nails, one thin gold ring,
> an oatmeal knit sleeve) holds an iPhone upright on the left by its edges, thumb on the frame edge, its screen flat
> green. Behind it on the right, an open silver laptop, screen flat green. The index card from image 2 lies on the
> table in front of the laptop, not over any screen. A half-finished cup of mint tea.
>
> Camera: 50 mm, close, from just behind the shoulder. Light: one warm lamp from the right.

**Close-up:** the laptop screen. **Output:** `img/lab/mock-03.webp` (2160 x 1215) and `img/lab/mock-03-z.webp`
(1600 x 1000).

---

## 4 · The Bonus Vault (iPad + kraft gift box)

**What the screen shows:** The Bonus Vault: "15 extra lessons, workshops and prompt packs", the full workshop "Your
First $1K After Corporate" with Ana's photo, Pricing, Workshops that convert, the six AI prompt packs.

> A real photograph. Image 1 is the layout. An iPad in landscape in a slim cream folio case, standing on a linen
> tablecloth, its screen flat green. To its right, an open kraft-paper gift box with a pink lid leaning on its side and
> cream tissue paper inside, sealed with a round yellow sunflower sticker, as if the vault had just been opened. A sprig
> of bougainvillea and a small dish of figs at the back, out of focus.
>
> Camera: 50 mm, straight on, slightly above. Light: soft morning daylight from the left.

**Output:** `img/lab/mock-04.webp` (2160 x 1215).

---

## 5 · The Exit Plan recordings (laptop, the evening of Day 1)

**What the screen shows:** the Day 1 recording playing in The Exit Lab (her real slide "Here's the question I missed",
Ana on camera), the three days to keep and the moments to jump to. The sticky note lists what to rewatch.

> A real photograph. Image 1 is the layout, image 2 the exact sticky note. Evening on a whitewashed terrace, a silver
> laptop open on a small round table, its screen flat green. A real square yellow sticky note with the handwriting from
> image 2 is stuck to the table on the right, one corner slightly curled. A glass of water and a pair of plain white
> earbuds in an open case beside it, a string of warm lights along the wall.
>
> Camera: 35 mm, three-quarter view. Light: blue evening sky, warm string lights, the screen's glow.

**Avoid:** brand marks on the earbuds or the laptop lid. **Close-up:** the laptop screen. **Output:**
`img/lab/mock-05.webp` (2160 x 1215) and `img/lab/mock-05-z.webp` (1600 x 1000).

---

## 6 · The worksheet pack (printed spiral workbook)

**What the pages show:** the cover ("The worksheet pack", Bonus 3, "This pack belongs to Back to Work") and an open
spread filled in by hand: the offer builder (who it's for, what they get, $149, notes from live review call 2) and Your
Exit Number ($3,000, $297 circled, 11 sales a month).

> A real photograph. Image 1 is the layout, image 2 the exact cover, image 3 the exact open spread (two A4 pages). A
> printed A4 workbook with a gold wire spiral binding lies open flat on a pale oak table, showing the spread in image 3
> on matte uncoated paper with a warm tooth, the handwriting and highlighter sitting in the paper. A second copy,
> closed, lies under it at an angle on the left, showing the cover in image 2. A yellow highlighter with its cap off and
> a pencil beside the book.
>
> Camera: 50 mm, top-down with a slight tilt. Light: morning sun through a shuttered window, soft stripes across the
> pages.

**Avoid:** glossy paper, a hand, a coffee ring over the writing. If the handwriting changes, ask for blank pages.
**Output:** `img/lab/mock-06.webp` (2160 x 1215).

---

## 7 · My First Sale Guarantee (framed certificate)

**What it shows:** "My First Sale Guarantee. Your first sale, or every penny back." The three conditions are ticked
(complete the 30 daily tasks, join at least 3 of the 4 live review calls, send your sales email to at least 10 real
people), with February 28, 2027, "You bring the work. I carry the risk.", Ana's pink signature and her wax seal.

> A real photograph. Image 1 is the layout, image 2 the exact certificate. The certificate from image 2, printed on
> heavy cream cotton paper, in a thin natural oak frame with a white mat and real glass, leaning against a whitewashed
> wall on a wooden sideboard. The pink wax seal is a real raised seal with a little shine. Beside the frame, a small
> terracotta jug with three sunflowers and a folded linen napkin.
>
> Camera: 50 mm, straight on, slightly from above. Light: bright morning light from the left, a faint reflection on
> the glass that covers no text.

**Keep exactly:** Ana's signature, in pink. **Avoid:** a gold ornate frame, extra ribbons or stamps.
**Output:** `img/lab/mock-07.webp` (2160 x 1215).

---

## J1 · Week 1, the replies (laptop, the evening of Day 7)

**What the screen shows:** the example writer's mail app at 9:43 pm on Mon Jan 11, "Inbox · Back to Work": six replies
to "Would you read it?", each tagged (the price, the name, a yes, who it's for), with Lena's "Call it The Return."
open.

> A real photograph. Image 1 is the layout. 9:45 pm, a silver laptop open on the corner of a wooden kitchen table, its
> screen flat green. A child's drawing and two crayons pushed to the side, a glass of water, a phone face down. One warm
> pendant lamp above, the room dim and cosy, a blue shutter closed behind.
>
> Camera: 35 mm, three-quarter view from where you would sit. Light: the warm lamp and the screen's glow.

**Close-up:** the laptop screen. **Output:** `img/lab/jan-01.webp` (2160 x 1215) and `img/lab/jan-01-z.webp`
(1600 x 1000).

---

## J2 · Week 2, the checkout (laptop, Day 14)

**What the screen shows:** the example writer's checkout for The Return ($149.00, six weeks, one payment), a small TEST
MODE label, a masked card, "Paid $149.00" and "Test payment succeeded, $149.00, Visa ending 4242".

> A real photograph. Image 1 is the layout. 9:15 pm, a silver laptop on a small wooden desk under a window with blue
> shutters closed for the night, its screen flat green. An open paper notebook with a pen, a mug of tea, a small lamp
> with a linen shade.
>
> Camera: 35 mm, slightly from the side. Light: warm desk lamp from the left and the screen's glow.

**Avoid:** a bank card in the scene, a hand. **Close-up:** the laptop screen. **Output:** `img/lab/jan-02.webp`
(2160 x 1215) and `img/lab/jan-02-z.webp` (1600 x 1000).

---

## J3 · Week 3, the offer page (phone in hand)

**What the screen shows:** the example offer page on a phone ("Your first paid role after a career break.", the three
things, "Join The Return · $149") with the coach's note arriving: "Lead with the CV feedback. It's what your readers
asked about."

> A real photograph. Image 1 is the layout, image 2 the exact phone screen. A woman's hand (no face; the same hand,
> ring and sleeve as the other photos) holds an iPhone upright by its edges, thumb on the frame edge, never over the
> screen, which shows image 2. Behind it, a café table on a whitewashed terrace in the morning, a cup of Greek coffee
> and a glass of water out of focus, the sea a soft blue line.
>
> Camera: 50 mm, close, the phone about a third of the frame, the screen pin sharp. Light: soft shade, bright morning
> behind.

**If the screen text changes:** run again with the screen flat green; Claude puts image 2 on. **Output:** 4:5 portrait,
saved as `img/lab/jan-03.webp` (1600 x 2000).

---

## J4 · Week 4, the send (laptop + phone, launch morning)

**What the screens show:** the laptop shows the last-call post, published, "Sent at 8:00 AM, emailed to your
subscribers and published on Back to Work", with the clock at 8:14. The phone at 8:14 shows the replies (Jo, Priya,
Sam, Maya).

> A real photograph. Image 1 is the layout, image 2 the exact phone screen. 8:14 am, a silver laptop on a white kitchen
> counter by an open window with blue shutters, its screen flat green. An iPhone lies beside it face up, showing image
> 2. A cup of coffee, a bowl of lemons, morning sun.
>
> Camera: 35 mm, three-quarter view. Light: bright morning sun from the window on the left.

**Close-up:** the laptop screen. **Output:** `img/lab/jan-04.webp` (2160 x 1215) and `img/lab/jan-04-z.webp`
(1600 x 1000).

---

## H · It fits in the hours you already have (the phone's calendar, after dinner)

**What the screen shows:** the calendar for Wednesday, January 6 (Day 2):
- Dinner, 6:00 to 7:00 pm
- The Exit Lab · Day 2: what people already ask you for, 8:30 to 9:15 pm
- List the questions you get asked most, 9:15 to 10:00 pm
- Ask the coach: which one would people pay for?, 10:00 to 10:30 pm

It is 7:41 pm. This is the "I have a job" evening; the page's other two evenings can be shot the same way later.

> A real photograph. Image 1 is the layout, image 2 the exact phone screen. 7:40 pm, a woman's hand (no face; the same
> hand, ring and sleeve) holds an iPhone by its edges, thumb on the frame edge, showing image 2, above a kitchen table
> where dinner has just finished: two plates pushed back, a bowl of salad, a glass of wine, a folded linen napkin, a
> child's cup. Warm lamp light, the window behind deep blue.
>
> Camera: 50 mm, close, over the shoulder, the phone screen pin sharp. Light: one warm lamp, the screen's glow on the
> fingers.

**Output:** 4:5 portrait, saved as `img/lab/hours.webp` (1600 x 2000).

---

## Fit · the two "Is this for you?" column pictures (copied from GEMINI-fit-prompts.md)

These two stay drawn, the one exception to "physical, real". Sean asked for them in the style of Ana's favicon avatar
(Dec 1: "I want it to look like the favicon avatar of Ana and have it in the same way"). The text below is unchanged
except that the files are now saved as webp.

Attach Ana's favicon avatar (`img/fav/header-ana.png`) as the style reference with each prompt.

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

**Output:** 1:1, 2048 x 2048, saved as `img/lab/fit-yes.webp` and `img/lab/fit-no.webp`.

---

## Placeholders that need Ana

**Bonus Vault titles.** Only "Your First $1K After Corporate", "Pricing" and "Workshops that convert" are real. The six
packs read "Prompt pack 1" to "Prompt pack 6".

**The Lab's own web address.** The screens use her real domain with made-up paths (`howwegrowtoday.com/exit-lab/day-1`,
`/coach`, `/bonuses/vault`, `/bonuses/recordings`) because the Lab's platform and address aren't known yet.

**The example writer's details.** All of these are example placeholders, not real accounts:
- the domain `backtowork.co`
- the address `hello@backtowork.co`
- the checkout link `backtowork.thrivecart.com/the-return`
- the newsletter links `backtowork.substack.com/p/the-return` and `/publish/post`
- the country and ZIP on the checkout ("United States", "ZIP 10001")

**The review queue on the call.** "A newsletter for new teachers" is her Day 2 example; "A parenting newsletter" and "A
health coaching newsletter" come from the FAQ's niches. No real members are named.

**Times on screens are illustrative.** They are the clock times listed under time continuity, the player position
18:42, the launch's last day (Fri Jan 29, read from Day 25 "Close"), and "Recording" on the Day 2 call.

**The example newsletter.** Back to Work, The Return, $149, Sam, Lena, Priya, Dana, Jo, Maya and the $3,000 / $297 / 11
numbers are the page's own example, as on /program. The subscriber count is no longer shown anywhere.
