# Winnow, Dec 16: /exit-lab/, the whole page (Sean: "it looks too meh sometimes")

## First: the hero (Sean, newest: "hero should be lot different but still creative", "dont be lazy … represents the entire offer properly. add ana's face if possible")

### The builder's draft, judged as an idea

Keep **her studio portrait breaking out of a cream card into her painted sky**. It gives her face, depth, and one frame broken on purpose. Replace the other two pieces:

- **The wax seal:** if it is `img/vip/paint/seal.webp`, it is the wine-magenta seal Sean's "out of brand" note was about. Use the Lab's own guarantee certificate instead (below).
- **The "Your January" card with three stops:** this is a sidebar widget. It is a rounded card on cream with numbered stops and 60 px thumbnails, two of which don't read: `hero-sales.webp` shrunk to a smudge, and the How We Grow wordmark used as a picture. It shows 3 of the 10 things in the offer, and leaves out the 4 calls, the 30 tasks, Ana AI Coach, the AI tools, HeySevo and the guarantee. A cold reader sees "a timeline". They don't see "everything I get".

Verdict on the draft: half. The idea survives as concept 1's base. "Revise, don't restart."

### Concept 1 (PICK): "Ana, with the whole Lab in front of her"

Her real portrait, with the Lab's real product cut-out set in front of it, overlapping. A founder standing behind her product, built from real files only: Jason's "you see all of what you get", in one picture.

Assets:

- `img/real/ana-studio.webp` (720x1280; smiling, hands together, her painting wall; approved on her pages);
- `img/lab/lab-bundle-cut.webp` (1400x877, alpha: the laptop with the Lab's task app, the day pad, the worksheet pack, the blue Vault box, the guarantee certificate on its easel, the phone with Ana AI Coach);
- `img/bfy/hero-sales.webp` (1440x900, the real Lab sales page) for the page build;
- `img/how-we-grow-wordmark.png` as the sender mark only;
- the painted sky already behind the hero.

Layout at 1440 (container 1200):

- **Left column, 560 wide, top-aligned:**
  - the pill;
  - the pre-line (Manrope 700, 22px);
  - the H1, Instrument Serif 64/1.02, three lines, the sun band on line 2 as now;
  - the sub (Manrope 700, 22px);
  - the lede (18px, max 4 lines);
  - the ticket button (340x64);
  - the countdown line;
  - the price line (15px).
- **Right column, 600 wide:**
  - **The portrait:** 440x600, at the column's right edge, radius 28, 2px ink edge on the photo only. Her head breaks 48 px above the cream card's top into the sky (the builder's move). `object-position: center 22%`, so her face and hands both show.
  - **The kit, overlapping:** 660 wide (about 413 tall), anchored at the column's bottom-left. It covers the portrait's bottom 190 px and runs about 120 px out past the portrait's left edge, into the gutter, so it sits between her and the reader. `filter: drop-shadow(0 18px 22px rgba(43,31,18,.18))`, with no card behind it.
  - **Labels set on the objects:** Manrope 700, 14px, ink, with a 3px `#FFFCF7` text halo. No chips, no lines; each label sits just above its object: "30 daily tasks" (the laptop), "Ana AI Coach" (the phone), "Bonus Vault" (the box), "First Sale Guarantee" (the certificate).
  - **One live tag on the portrait's top-left corner:** the /program/ live-dot style, "4 live review calls with me". Her face is the calls.
- **Build state, under both columns, full 1200 width, one strip 96 tall** (the Built For You hero strip pattern, not a card stack):
  - left half: the real `hero-sales.webp` at 150x94 in a 1.5px ink frame, then "For the next 20: my team builds your sales page";
  - right half: the How We Grow mark at 44 px, then "February: your launch, to about 80,000 How We Grow readers".
  - One line under the strip, 14px grey: "Plus AI tools and my 13 HeySevo tools for 30 days."
  - In the `ai` and `full` states, the strip shows only the AI tools and HeySevo line, and the Lab line moves up.

Layout at 390 (padding 20):

1. the pill, the pre-line (18px), the H1 at 40/1.04 (4 lines), the sub (18px);
2. **the picture block, 350 wide:** the portrait 250x330, centred, head breaking 28 px out of the card; the kit 340 wide overlapping its bottom 110 px; only two labels ("30 daily tasks", "First Sale Guarantee", 13px); the live tag on the portrait;
3. the button, full width (no wrap: `white-space:nowrap`), the countdown, the price;
4. the build strip as two stacked rows (the real page at 96x60, the How We Grow mark at 36 px);
5. the lede last.

At 844 tall, the H1, her face and the top of the kit land in the first screen.

What is biggest and why: the H1 is the largest type, because it carries the promise. Her portrait is the largest picture, because the reader buys four weeks with her. The kit is second: it is the "everything". The price stays at 15px (Jason V01 41:22).

Fladlien rules:

- 2.18 and V01 41:47: see all of what you get at once;
- 2.25: the host's face, never covering the point (the kit covers her lap, never her face);
- 2.2: real where it proves (the real photo, the real product shots, the real page);
- 2.3: the most important words biggest;
- the sourcing ladder: no AI face, no craft props.

What a cold reader gets in 3 seconds: "A real woman, smiling, with a whole program of real things in front of her. It's live with her, it closes Dec 24, and it costs $1,500." It also avoids both things Sean rejected: no sticky notes, tags or handwriting, and no browser frame with a phone over it.

Build notes:

- The kit cut-out is already clean on `#FFFCF7`. Winnow's Dec 7 round 2 passed it at 1:1.
- Keep the floor shadow by filter.
- Crop the portrait at 2x to check the hairline against the sky: nothing on her face or hairline is minor.

### Concept 2: "Four weeks, four calls" (the January strip)

The H1 is centred, as now (Instrument Serif 68, two lines), with the pre-line, sub, button and countdown under it in a 760 column. Then a full-width band, 1200x330, of five tall frames left to right: Week 1, Week 2, Week 3, Week 4, February. Each frame is 224x300 with 20 gaps.

- Each frame holds that week's real screen: `img/lab/flat-03.webp`, `flat-06.webp`, `hero-sales.webp` (Week 3: "my team builds your page"), `flat-02.webp`, then a How We Grow inbox mini for February.
- Over each week frame's bottom-right corner sits a round 72 px crop of `img/real/ana-live-call-edit.webp`, with "Review call 1 … 4 · 60 min" (the /program/ wording). Her face appears four times, so the four calls are countable.
- Under the band, one line: "30 tasks · Ana AI Coach every day · AI tools · HeySevo 30 days · First Sale Guarantee".
- At 390 the band becomes a sideways-scrolling row of the five frames at 200x268 (the scroll hint: the fifth frame cut at the edge, Jason's cut-off wall), placed after the button.

Biggest: the H1. Rules: 2.12 (countable, in the real unit), 2.13 (one visual extended), 2.17 (sideways only for a sequence), 2.10.

3 seconds: "Four weeks, she's on a call with me every week, and it ends with my launch in her newsletter."

Weaker than 1: her face is small (72 px) and the frames are UI screens, which drifts toward Sean's "generic" browser look. It would make a strong timeline section (fix 9), not the hero.

### Concept 3: "Ana with the Lab, photographed" (one Gemini image)

The same composition as concept 1, but one photograph: Ana in her studio at a pale travertine table, the Exit Lab objects laid out in front of her.

- **Layout:** full-bleed hero photo, 1440x760, with the left 45% a calm wall for the text (the H1 in ink on the light wall). The button and countdown sit on the left; a receipt-style line of the offer runs under the image. At 390 the photo is cropped to 390x420 on Ana and the kit, with the text above it.
- **Gemini, Sean runs it.** Attach `img/real/ana-studio.webp`, `img/real/ana-optin-gemini.webp`, `img/lab/lab-bundle-cut.webp` and `img/lab/flat-07.webp`. The prompt: "Keep her face exactly as in the attached photos: same face, copper hair, red lips, smile. She sits behind a pale travertine table in her studio with her pink and turquoise painting behind her, smiling at the camera, hands resting by the objects. On the table, exactly as in the attached product photo: the laptop showing The Exit Lab, the spiral worksheet pack, the day pad, the blue Exit Lab box, the framed First Sale Guarantee on a small easel, a phone. Soft window light from the left, real iPhone photo, slight grain, not an ad. The left 45% of the frame is a plain warm-white wall with nothing on it. 16:9." Avoid list: a changed face, extra objects, invented text on the objects, a glossy studio look.

Biggest: the photo. Rule: 2.2 (the product shown as one real scene).

3 seconds: the same as concept 1, and the most premium-looking of the three.

Not picked: it puts an AI image of Ana's face in the first screen. Ana once asked to swap an AI photo of herself for a real one, and Sean's AI Ana image is already planned for the close. Use it only if Sean and Ana both say yes. Concept 1 gets most of the effect from real pixels.

---

## The rest of the round

**Verdict:** not yet. PASS after fixes 1 to 9. The page has the reference's structure and Ana's palette, and the hero, the six-ways grid and the receipt hold up next to /program/ and /built-for-you/. The "meh" comes from sameness, not from the colours. Nearly every section is built the same way: a tracked-caps eyebrow, a serif H2 with an italic second half, a grid of cream cards with a 2px ink border and an offset shadow, then the same ticket button. I count 17 of those bordered cards and 9 identical buttons. Where an object should carry the point (the example, the recap, the guarantee, the plan), the section is still a list of rows. Sean named three places. The same fault shows in four more (fixes 6 to 9).

**Judged how:** real Chromium (Playwright), full-page renders after a scroll-through at 1440, 1024, 390 and 320 in the build state, plus every state (build, `?offer=ai`, `?offer=full`) measured at all four widths for overflow and tiny text. I cropped at 1:1 with element shots of `.xr-gifts`, `.xr-bon`, `#extras .xr-cta`, `.xr-rc`, `.xr-six` and `.xr-wins`. These are stills only; no motion was watched. The builder was editing the three named areas while I worked, so I judged the latest renders (gift 1 already on real pages, gift 2 on espresso, the cream stub, bonus #3 on `contain`, the recap with thumbnails). The bar: /program/ and /built-for-you/ rendered full at 1440, and the reference shots `inev-0` to `inev-5`.

Checks run: 1 (the real browser), 3 (edges), 6 (template count), 11 (six marks), 14 (numbers traced: 12 subscribers, $1.4M, about 80,000 and HeySevo's 13 tools all appear on Ana's approved pages and in the feedback log), and 15 (one correction, every instance: the receipt rule from Dec 9, the sun-panel tickets in `#extras` and `#ana`).

Mechanical checks that pass: no horizontal overflow in any state at any width (scrollWidth equals the viewport); the `data-only` states switch correctly (`full` shows "The 20 page builds are taken"); no keyframes or loops in lab11.css or lab11.js, so nothing pops, pulses or shimmers; the countdown hides itself at zero.

---

## The Fladlien pass (fladlien-on-pages.md 5.1)

The goal of the page: a cold reader from Ana's list joins the January Lab before Dec 24, and the next 20 see that the page build and the February feature are theirs.

| section | the key line | belief it leaves | how it is shown | rule used | toward the goal |
|---|---|---|---|---|---|
| header + phone bar | "Doors close in 8:18:54:22" | this closes, for real | the /program/ countdown plate, real time | 2.22 | yes |
| hero | "Turn a question you keep answering into a product you can sell." | I already have the raw material | one promise in serif with the sun band, then the button, countdown and price small, then the real kit photo | 2.3, 2.4, 2.18 | yes (the strongest section) |
| one example | "What that looks like for an editor." | someone like me could do this | four numbered text cards with arrow dots, then an HTML tool mock and a "where are you starting from" card | 2.13 (tried) | half: the tool shows it, but the four cards tell it, with four of the six Claude marks (fix 7) |
| six ways | "Six ways we'll get your offer in front of a buyer." | it's a real, worked-out program | six real-looking screens from /program/ (inbox, page, Zoom review, coach, last-call email) | 2.1, 2.20 | yes; the AI tools card is weaker (a third repeat of the Opening Paragraph Check, small and empty) |
| Christmas gifts | "Two Christmas gifts to get your offer seen." | the next 20 get a page and readers | two cards, now on different grounds; then the who-does-it checklist | 2.1, 2.2 | half: gift 2 is still an HTML card floating on the hero's painted sea (fix 1) |
| three bonuses | "Plus three bonuses, yours on day 1." | extra help I'd pay for on its own | product photos in bordered rows, alternating sides | offer.md 10 (visual) | half: bonus #3 swung from too zoomed to too small (fix 2) |
| proof | "What happened when readers put their offer out there." | people like me got results | real screenshots under a named result | 2.2, 2.16, 2.23 | yes in idea; the screenshots are cut off on the right (fix 6) |
| everything you get | "Everything you get when you join in January." | it's a lot, and it's clear | two columns of 11 text rows (now with 72 px thumbnails), then a receipt | 2.18, 2.9 | no: it's a list, the price shows twice, and in the ai state the right column is half empty (fixes 4, 5) |
| four weeks | "Here's how your next four weeks can go." | I can see my January | a zig-zag spine with five pictures, two reused from six ways | 2.8, 2.9, 2.17 | half: the labels don't match six ways or the checklist; 30 tasks and 4 calls are never countable (fix 9) |
| guarantee | "Do the work, and get your first sale or every penny back." | the risk is Ana's | a magenta paint seal, three numbered chips, the terms, a signature | offer.md 24 | half: the seal is off-palette, and the real certificate object sits unused (fix 8) |
| who you'll work with | "Who you'll work with." | a real person and a real team | her studio photo, three stat boxes, a 4-page film strip | 2.23, 2.25 | yes; the film is small (200 px) next to /built-for-you/'s strip |
| FAQ | "Questions people ask me before they join." | my worry is answered | 13 toggles | 2.18 (questions off the close) | yes |
| close | the big countdown | now or never | four cream tiles on espresso; no Ana image yet | 2.18, 2.22 | half: Sean's AI Ana background is not made (only Sean can supply it) |

Checks:

- **The biggest thing is the most important (2.3):** fails in the recap. The column titles "The Exit Lab" and "Gifts and bonuses" are the biggest words, and they are labels. In the receipt, $1,500 shows twice at 40 px serif. Everywhere else it passes.
- **One highlight per section (2.6):** passes. The sun band appears only in the hero H1 and the guarantee H2.
- **The plan's labels in three places (2.9):** fails. Six ways says "Finding your buyer / Your offer and price / ... / Launch and follow-up". The checklist says "My buyer, week 1 / My offer and my price, week 2 / My checkout link, week 3". The timeline says "You know who it's for / You know what you're selling / It's written, and it's out / You learn from the replies". That is three vocabularies for the same four weeks.
- **Every number countable or labelled (2.12):** "30 tasks", "4 live review calls" and "the next 20 people" are words only. /program/ already has the January date strip that would count them.
- **A source line under every real screen (2.2):** proof has the disclaimer. The gift 2 email and the example tool carry "Example". Passes.
- **Nothing moves without pointing (2.7):** passes. There is no motion.
- **One button per section, worded for it (2.19):** all 9 say "Join The Exit Lab". At 320 the hero ticket wraps to two lines ("Join The / Exit Lab").
- **Six Claude marks, counted:** 8 tracked-caps eyebrows plus caps labels inside cards (WHAT PEOPLE ASK HER, YOUR OPENING, WHO DOES IT, YOUR ORDER); numbered labels in three places (example 1 to 4, guarantee chips 1 to 3, timeline 1 to 5); a serif-italic second half on 9 of 11 headings; rounded cards on cream in the example, the recap rows, the guarantee chips and the Ana stats; connectors (the example's arrow dots; the timeline spine is a real sequence, so it stays). The italic half and the eyebrows are on Sean's approved Ana pages, so they stay as a system, but the "One example" section stacks four marks in one place.

---

## Fixes, ranked (Sean's three first)

### 1. The two Christmas gifts look more distinct (Sean: "these 2 should look more distinct")

`#extras .xr-gifts`, `.xr-gift.g1`, `.xr-gift` (second).

Keep what the builder started. The cream ground on gift 1 and the espresso `#2B1F12` ground on gift 2, the yellow ribbon on #1 and the pink ribbon on #2, are right, and they are the biggest lever. What is still the same is the picture: both are landscape boxes with a card in the middle, and gift 2's box is the painted sea, the hero's own background. Give each gift its own silhouette and its own medium:

- **Gift 1, landscape, real:** keep the fan of Ana's real pages (`img/bfy/hero-sales.webp`, `film-reg.webp`, `film-vip.webp`) in browser frames, with the tag "Real pages". This is better than the Edit Desk example: proof beats an illustration. Cut the pink paper scrap behind it. Pink is a small accent, and that scrap is the largest pink area on the page. The picture box stays 16:10, full card width.
- **Gift 2, portrait, the inbox:** replace the email-card-on-sea with a phone (the CSS iPhone from /program/'s six-ways coach card, about 230 px wide on desktop). Its screen shows a mail inbox: the top row is the How We Grow email arriving (avatar = `img/how-we-grow-wordmark.png` in a circle, "Ana Calin", the subject "Made in the Lab: what January built", one preview line), with the launch card "The Opening Paragraph Check · by The Edit Desk · Take a look" open under it. Two or three greyed rows of other mail sit underneath so it reads as an inbox, not a card. Let the phone rise about 40 px above the picture area's top edge: the one frame broken on purpose (graphics.md 3b). On espresso the lit screen is the light in the card. The "Example" tag stays.
- **The result for a cold reader:** a page (landscape, real) and a message that lands in an inbox (portrait, lit, on dark). Two different gifts at a glance, before a word is read.
- **Optional seasonal touch, once in the section:** the real yellow gingham bow `img/real/gift-bow.webp` (420x254), about 110 px wide, tied to the "Christmas gift #1" ribbon's left end. It is Ana's yellow, and it is the "little cute seasonal spice" in graphics.md 7. Never on both cards.
- **Ask Sean:** a real screenshot of a How We Grow email in an inbox would beat the rebuild (sourcing ladder step 1). Swap it in when it arrives.

### 2. Bonus #3 image: the whole book, filling the frame (Sean: "too zoomed")

`.xr-bon:nth-of-type(3) figure` (and the rule for all three).

The builder's `object-fit:contain` (lab11.css:333) fixed the zoom, but now the workbook is about a quarter of the frame and swims in beige. The opposite extreme. The fix:

- Use the cut-out `img/lab/real/obj/06-worksheets.webp` (631x872, alpha). Behind it, offset 18% to the right and 6% down, put the inside page `img/lab/worksheet.webp` (1000x1344, alpha, "Your Exit Number"). The cover plus a real page shows what's inside: "Your whole launch, written down in one place" becomes visible.
- Size by height: the book is 86% of the figure's height (about 280 px in the 330 px row on desktop, about 190 px on phone), centred, on the same warm ground as the Vault and recordings photos (`#F3EADC`), with `filter:drop-shadow(0 14px 18px rgba(43,31,18,.14))`. Never `contain` on a full rectangular photo.
- **One rule for all three bonus images:** each object fills 80 to 90% of its frame's height, and nothing is cropped through a title. Re-check the Vault (04, a photo with its own ground: `cover` is fine) and the recordings (05) against it.

### 3. The ticket stub on the yellow panels (Sean: "button here fades with the bg")

`body[data-page=exit-lab] .xr-panel.sun .btn .sf-b` (lab11.css:330).

**Accept the builder's cream stub `#FFF4D6`.** At 1:1 on `#FFE065` the stub now reads as paper, the dashed perforation and the yellow sunflower show, and the ink body carries the click. It already covers both sun panels (`#extras` and `#ana`), which satisfies check 15. Two finishing touches:

- Give the stub's perforation `border-right:2px dashed rgba(43,31,18,.7)` (up from .55) so the tear line holds on the lighter stub.
- Check the hover: on `.btn:hover` the stub must not go back to `--sun`. Then crop both sun-panel tickets at 2x once more.

Not chosen: a 2px ink ring around the whole ticket. It fights the mask's notch holes, and the cream stub already solves it.

### 4. "Everything you get" as the things themselves (Sean: "not visual enough")

`#everything .xr-rc`, `.xr-rc-c`, `.xr-rc-i`.

The builder's 72 px thumbnails inside 11 identical bordered rows are still a list with stamps on it. Two of the thumbnails mean nothing to a cold reader (a hand mirror for "AI tools", an hourglass for "HeySevo"). Gift 1's thumbnail is the Built For You logo, which tells the reader they get Built For You, a separate $3,000 product. That is a truth problem, so cut it either way. Jason's close is "you see all of what you get" (V01 41:47). On a page without values, the "all at once" has to be a picture.

- **Left, "The Exit Lab":** one big object. Use `img/lab/real/kit.webp` (1600x980, alpha) at the column's full width (about 520 px at 1440), ending on a contact shadow. Under it, the six parts as a plain ticked list: Manrope 17px/1.4, a 1px dashed `rgba(43,31,18,.18)` rule between lines (the receipt's own rule), each line's bold name then its grey detail. No inner cards, no thumbnails.
- **Right, "Gifts and bonuses":** a pile of five separate objects, cut-outs sitting on the panel with no card behind them, in a 2 + 3 grid. Each is about 150 px tall, with its ribbon pill above and the name (17px bold) plus one line under it:
  - gift 1: a mini of the real page fan from fix 1;
  - gift 2: the same phone-with-inbox mini from fix 1 (the same object reappearing, Jason 2.13);
  - bonus 1: `img/lab/real/04-vault.webp`;
  - bonus 2: `img/lab/real/05-recordings.webp`;
  - bonus 3: `img/lab/real/obj/06-worksheets.webp`.
- **Keep the right column's sun tint `#FFF1B8`,** so the extras read as a pile of presents next to the Lab.
- **Bigger words for what matters:** the column titles drop to 26 px (labels). Each object's name is the strong type.
- **`?offer=ai` and `?offer=full`:** only three bonuses remain, and the right column is now half empty (render `ai1440-1-0.png`). In those states, lay the three bonus objects in one row under the kit photo, full width (`.xr-rc` becomes one column).
- **Phone (390, 320):** the kit photo full width, the list, then the five objects in a 2-column grid with gift 2 spanning both.

### 5. The receipt shows the price once (Sean's Dec 9 rule, every instance)

`.xr-rcpt-r b` (the $1,500 top right) and `.xr-rcpt-due b`.

Sean, on Built For You: "messy hierarchy … one thing leads, the price shows once in the card". This receipt shows $1,500 at 40 px twice, 250 px apart. Delete the top-right `<b>$1,500</b>` and let the wordmark row lead. Keep "Due today $1,500" in the dark bar. The receipt then stays the text angle of the close, and fix 4's picture is the visual angle (Jason 2.9: a new angle each time, never the same list twice).

### 6. Proof screenshots are cut off on the right

`.xr-win img` (lab11.css:187: `height:190px;object-fit:cover;object-position:left top`).

On a 900x378 screenshot in a 330 px card, `cover` at 190 px tall scales it to about 452 px wide and cuts the last 120 px of every line. Jenna's "Updated th", Suzanne's "discovered t" and Kwame's "I'm 1" stop mid-word at 1440 and at 390. That breaks the edge rule, and a cut receipt reads as edited. Fix: `width:100%;height:auto;max-height:210px;object-fit:cover;object-position:top` inside a wrapper with `-webkit-mask:linear-gradient(#000 78%,transparent)`, so only the bottom is cropped and it fades. Never the sides. The lightbox keeps the whole image.

### 7. "One example": show it with one object, not four numbered cards

`#example .xr-flow`, `.xr-ex-g`.

This section sits right under the hero, the second thing every reader sees, and it stacks four Claude marks: tracked-caps labels, numbered 1 to 4 circles, rounded cards on cream and arrow-dot connectors. It also tells the story twice (the cards, then the tool). Make it one storyboard (Jason 2.13, "extend one visual"), left to right, a sequence:

- **Step 1, the question:** a reader's message (a Substack comment or reply, the same light UI as the six-ways inbox) saying "Why does my newsletter opening feel slow?".
- **Step 2, the tool:** the existing `.xr-tool` window, the dramatic element, at about 560 px.
- **Step 3, the test:** her reply "Would you try this on your next draft…" as a sent message under the tool, with a small price tag on the tool's corner only if the copy already has a price (it doesn't, so no tag; never invent one).
- **Step 4:** "Anyone can ask AI for ideas. I help you pick one, price it and sell it." becomes the section's closing line in Manrope 19px, not a card.
- **Drop** the circles, the caps labels and the arrow dots. Keep "Where are you starting from?" but as two plain lines under the storyboard, not a yellow card with two nested cards.

The copy stays word for word. Only its carriers change.

### 8. The guarantee: Ana's real certificate, not a magenta seal

`#guarantee .xr-seal`, `.xr-gq-l`.

`img/vip/paint/seal.webp` is a wine-magenta wax seal at 120 px, the most saturated object on the page, right after Sean's "out of brand" note. The Lab has its own made object for this: `img/lab/real/obj/07-guarantee-s.webp` (986x924, alpha), the First Sale Guarantee certificate on its easel with the envelope, whose printed terms match the page word for word.

- Put it at about 300 px wide on the card's left, with the H2, terms and signature on the right. On phone it goes on top at 240 px.
- Turn the three numbered white chips (`.xr-gq-l`, numbered labels plus rounded cards) into three plain lines with the sunflower tick, as the certificate itself prints them.
- If a seal is still wanted for the reference's look, use the Lab's own blue arch `img/lab/brand/seal-arch.svg` at 96 px, never the paint seal.
- Guarantee wording unchanged.

### 9. One set of week labels, and make the month countable

`#inside .xr-six-n`, `.xr-who li b`, `#weeks .xr-tl`.

- **Labels:** pick one name per week and use it in all three places (Jason 2.9). For example, from the timeline's own words: Week 1 "Who it's for", Week 2 "What you're selling", Week 3 "Your page and your email", Week 4 "The replies". The six-ways cards that map to a week show that week's name in the small label above their heading; the checklist's week mentions match it.
- **Countable:** the timeline reuses `wk9-1.webp` and `wk9-4.webp` from six ways, the same picture twice within two sections. Replace the timeline's pictures with one object that changes state: /program/'s January date strip (lab9.css, "January 5 … 1", seen in `prog-h3.png`), repeated beside each week with that week's 7 days lit, the task days ticked and the live review call day marked with a small camera icon. "30 tasks" and "4 calls" become things you can count on a calendar (Jason V01 37:02, Emma's calendar). February gets the How We Grow phone mini from fix 1, the third time it appears, one state further.

### 10. Too many identical cards (template count, check 6)

Count: 17 cream cards with a 2px ink border and an offset shadow (2 gifts, the checklist, 3 bonus rows, 6 proof cards, 2 recap columns, the receipt, the Ana card, the team card). graphics.md 1 lists "generic cards with a thick black border and an offset shadow" as a Claude tell Sean has named. Keep the frame on the money and proof things (gifts, receipt, proof cards). Take it off:

- **`.xr-ana`:** her photo at 460 px tall with no card, a 2px ink edge on the photo only, the text straight on the sun panel. The three stat boxes become three big serif numbers (48 px, `#1B63A9`) with their grey labels, no boxes.
- **`.xr-team`:** the 4-page film as /built-for-you/'s strip, bigger (each page about 260 px wide at 1440, ending on "This page" marked with a sun ring), straight on the panel.
- **The recap rows:** fix 4 already removes these.

### 11. Buttons: one wording per section, and no wrap at 320

`.btn .bt`.

All 9 say "Join The Exit Lab". Ana's pages word each button for what its section just showed (fladlien-on-pages 2.19; /program/ uses "Yes, I want my first sale!"). Propose to Sean, in Ana's voice and with no new claims:

- gifts: "Join and get both gifts";
- proof: "I want my first sale too";
- recap: "Yes, I'm in for January";
- guarantee: "Join, with the guarantee";
- close: "Join before Dec 24".

**Needs Sean's OK** (copy). Independent of wording: at 320 the hero ticket breaks "Join The / Exit Lab". Add `white-space:nowrap` on `.bt` and `font-size:15px` at max-width 340px.

### 12. Break the italic-half reflex on three headings

The serif-italic second half is Sean's own Ana rule, but 9 of 11 H2s use it, which reads as a reflex (slide-method §5). Set "Who you'll work with.", "Questions people ask me before they join." and "Everything you get…" in one roman voice. The italic then still lands in the sections that sell (six ways, gifts, proof, weeks, guarantee).

### 13. Phone header text cut by an ellipsis

`.hx-id small` at 390 shows "The Exit Lab · with Ana Cal…", and at 320 the wordmark is gone entirely. The edge rule says no text is cut. At ≤420 px, drop "with Ana Calin" (keep "Jan 5 to Feb 1") and keep the flask plus wordmark at 96 px.

### 14. The two example businesses

The page follows two invented sellers: the editor ("The Edit Desk", the Opening Paragraph Check) in the example, the AI card and gift 2, and the career-break coach ("Back to Work", "The Return") in six ways and the timeline. A cold reader meets two strangers. Since the six-ways screens come from approved /program/ art, keep them. In the gift 2 inbox, show one row for each ("The Opening Paragraph Check · The Edit Desk" and "The Return · Back to Work") so the February post visibly carries several launches, which is what the copy says ("a page of every Lab launch").

### 15. The AI tools card in six ways

`.xr-six li.new .xr-six-tool` is a tiny third copy of the Opening Paragraph Check, mostly empty cream, next to five rich screens. Show the tool working on a real draft at the six-ways screen's size (the same window chrome as `.xr-tool`, the highlighted line, the rewrite arriving), or reuse the example's window at 0.6 scale so it reads as the same tool, not a smaller mock.

---

## Only Sean (or Ana) can supply

- **The AI Ana background for the close** (Sean's point 6). The prompt is ready (`GEMINI-exit-lab-close.md`). Sean runs it, and Ana says yes to an AI image of herself: she once asked to swap an AI photo for a real one.
- **Real values for Jason's "total value big, price small."** The page has none, and none may be invented. Options to ask about: the Lab's own price line from /program/ ($67, $197, $1,000), or what the page build would cost on its own.
- **A real screenshot of a How We Grow email in an inbox** for gift 2 (fix 1).
- **The button wording** in fix 11.

## Learnings candidates

1. **A fix for "too zoomed" can swing to "too small".** The builder's `contain` on a rectangular product photo left the book at about a quarter of its frame (LEARNINGS §2.4: never the opposite extreme). Size product objects by the share of the frame's height they fill (80 to 90%), not by the fit keyword. Evidence: `ai1440-0-0-h.png` against Sean's screenshot.
2. **A thumbnail can make a claim.** The Built For You logo used as gift 1's recap icon tells a buyer they get a separate $3,000 product. Read every icon on an offer page as a claim, not as decoration. Evidence: `e1440-3-0.png`.
3. **`object-fit:cover` with a fixed height on a wide screenshot crops the sides, so the text lines lose their ends.** On a proof card, fit the width and crop only the bottom. Evidence: `.xr-win img`, Jenna, Suzanne and Kwame cut at 1440 and 390.

Renders: `/tmp/claude-0/s/060562286461/scratchpad/winnow/dec16/` (b1440-00 to 12, b390/b320 strips, e1440-*, n390-sheet.png, ai1440-*, prog-h*, bfy-h*, assets.png).
