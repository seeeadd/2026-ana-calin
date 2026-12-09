# Built For You: Gemini prompts for the physical mockups (Dec 9, 2026)

Sean (Dec 9): "we might also have to make physical + digital mockups here with winnow + claude + gemini".

Same method as `assets/offer/GEMINI-PHYSICAL-dec5.md`: one Gemini chat per photo, attach the files in the order listed,
paste the prompt, then paste the closing block. Claude never runs Gemini; Sean does, then sends the results back with
their numbers. Claude checks every word at full size, crops for laptop and phone, and places them on /built-for-you/.

**Use Ana's real pages** (Sean, Dec 8: "show Ana's real slide or page, never a stand-in"; Winnow round 1, Dec 9):
the screens are her Exit Plan VIP page, its checkout on a phone and her confirmation page, and the emails are her real
Exit Plan subjects. The `a` to `c` example-brand screens stay in the folder only as a fallback if Sean prefers them.

## What you attach

All in `tools/offer-art/bfy/attach/` (rebuild with `BASE=http://localhost:8765 node tools/offer-art/bfy/render.js`):

| file | what it is |
|---|---|
| `j-real-vip-laptop.png` | laptop screen: Ana's real VIP page (the sales page) |
| `k-real-vip-phone.png` | phone screen: the VIP page's buy button and $67 bar (the checkout) |
| `l-real-confirmation.png` | tablet screen: Ana's real confirmation page (the thank-you page) |
| `a-sales-page.png` | fallback only: the example-brand sales page |
| `b-checkout.png` | phone screen: the example checkout |
| `c-thank-you.png` | tablet screen: the example thank-you page |
| `d-sales-emails.png` | phone screen: three of Ana's real Exit Plan email subjects in an inbox |
| `e-kit-lid.png` | the label on the launch kit box lid |
| `f-kit-tabs.png` | the five folder tabs |
| `g-six-months.png` | a desk calendar card, Feb to Jul |
| `h-sticky-note.png` | the yellow "built for you" note |
| `i-kit-reg.png`, `i-kit-vip.png`, `i-kit-conf.png` | Ana's real Exit Plan pages, for the printed sheets in the box |

## How to run

1. A new Gemini chat for each prompt. The image model, the largest size, **3:2 landscape**.
2. Run **01 first.** When its table and light look right, attach that photo as the **last** image of every later
   prompt and add: *"Same house, same table, same light and the same props style as the last photo, so the set reads
   as one shoot."*
3. Check the words. If a word changed, say: *"Keep everything, but make every screen flat bright green (#00FF00), edge
   to edge."* Claude puts the exact screen back on.
4. A wrong hand: *"Same photo, fix the hand: five fingers, the thumb on the phone's edge, not on the screen."*

## Closing block (paste under every prompt)

> A real photograph for a premium product page, shot on a full-frame camera with a 50 mm lens, real soft shadows and
> contact shadows, real materials (brushed aluminium, glass, heavy matte paper with visible fibre, kraft board, linen,
> oiled olive wood, glazed ceramic), a faint film grain. Every screen and every printed page shows exactly the attached
> design: the same words, letters, numbers, colours and layout, sharp and readable, nothing added, nothing removed,
> nothing translated. Screens face the camera enough to read, with only a soft natural reflection. No logos on any
> device (no Apple logo), no brand names on cups or pens, no text anywhere except on the attached designs. No faces.
> A hand, when there is one, has five fingers, short natural nails and one thin gold ring. The setting is a whitewashed
> village house on a Greek island at blue hour, just after sunset: white plaster, blue painted wood, a pale olive-wood
> table, a window open on a deep blue sea with the last warm light on the horizon, one warm desk lamp on. Calm,
> expensive, uncluttered, not staged. Leave clean space around the objects so the photo can be cropped to 16:10 and to
> 4:5, with the main object in the centre.

(Blue hour, not morning: the upsell page is the night version of her sea, so the photos match it and look different
from the Exit Lab's morning set.)

---

## 01 · The handover (hero, under the receipt card)

**Attach:** `j-real-vip-laptop.png` · `k-real-vip-phone.png` · `l-real-confirmation.png` · `h-sticky-note.png`

> Image 1 is a laptop screen, image 2 a phone screen, image 3 a tablet screen, image 4 a yellow sticky note. A
> three-quarter view of a desk by the open window, as if a finished launch has just been handed over:
> - centre back, a silver laptop open, its screen showing image 1;
> - front right, an iPhone standing in a small oak stand, showing image 2;
> - front left, a tablet lying almost flat on the table, tilted toward the camera, showing image 3;
> - the sticky note from image 4 stuck on the laptop's bezel, top right corner, slightly crooked;
> - a small glass of water and one sunflower in a terracotta pot at the back.
>
> Camera: about 30 degrees above the table, everything in focus.

**Save as:** `img/bfy/real/handover.webp`

## 02 · The launch kit (card 06, "My Exit Plan launch kit")

**Attach:** `e-kit-lid.png` · `f-kit-tabs.png` · `i-kit-reg.png` · `i-kit-vip.png` · `i-kit-conf.png`

> Image 1 is a box lid label, image 2 a row of five folder tabs, images 3 to 5 web pages printed on paper. A kraft
> archive box on the olive-wood table, its lid leaning against the front with the label from image 1 facing the
> camera. Inside, five hanging folders with the coloured tabs from image 2 in that order, left to right. Three printed
> pages fanned out on the table in front of the box: image 3 on the left, image 4 in the middle on top, image 5 on the
> right, each printed full bleed on A4 heavy matte paper, the top edges overlapping a little so every headline shows.
> A brass binder clip on the table.
>
> Camera: about 40 degrees above the table.

**Save as:** `img/bfy/real/kit.webp`

## 03 · Six months with Ana (the "I don't" band)

**Attach:** `g-six-months.png`

> Image 1 is a printed card. It stands in a slim olive-wood desk-calendar stand on the windowsill, facing the camera,
> the deep blue sea behind it out of focus. Printed on heavy cream cotton card, the six pink circles look hand-drawn
> in pink ink. A small terracotta cup beside it.
>
> Camera: straight on, at the card's height, the card filling the middle third of the frame.

**Save as:** `img/bfy/real/six-months.webp`

## 04 · The sales emails (card 04)

**Attach:** `d-sales-emails.png`

> Image 1 is a phone screen. A hand holds an iPhone over the olive-wood table, the phone upright and facing the camera,
> showing image 1. The thumb rests on the phone's left edge, never over the screen. The window and the blue sea are
> soft behind it.
>
> Camera: straight on, slightly above the phone.

**Save as:** `img/bfy/real/emails.webp`

Run order: 01, 02, 03, 04.
