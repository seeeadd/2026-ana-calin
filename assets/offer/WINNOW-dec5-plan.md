# Winnow, Dec 5: the plan for /program (simpler), /join (more colour) and the physical mockups

Round 1 of the Dec 5 brief: a plan, before anything is built. Judge: Winnow, Keeper of the Bar. Claude builds and decides; Sean's words win.

**What I read, in order:** `winnow.md`; ledger parts 1 to 3, `BAR.md`, `CRAFT_METHOD.md`, `SEAN_STANDARDS.md`; Sean's 74 messages in `SEAN-WORDS-offer-pages.md` to the end (73 and 74 are today's brief); `playbook/feedback-log.md` from Dec 1 on; `clients/ana-calin.md`; `pages/fladlien-on-pages.md`; `page-sop.md` (headings); `JEREMY-HAYNES-teardown.md`; `playbook/brand-ana.md`; `GEMINI-ALL-PROMPTS.md`.

**What I looked at, and how:** the 1440 slices you sent; my own full-page renders at 390 (iPhone 13) of both pages; real-scroll viewport shots of the hero, the receipt, January and the /join weeks (pieces that a full-page still hides); overview renders of the approved `/` and `/vip/` as the bar. Measured in Chromium: section heights and grounds, caps labels, italic headings, card classes, font and size pairs, loaded fonts. Not watched at speed: the motion is judged as stills and single scroll stops only.

**Checks run (winnow.md list):** 1 (real browser, stills and scroll stops), 3 (edges), 6 (template count), 11 (six Claude marks, counted by script), 14 (numbers traced), 15 (one correction, every instance). Not run: 2, 4, 5, 8 to 10 (no motion or video build yet).

**Verdict on the current pages:** /program is not yet at its bar: every praised piece is good, but the page says most things three times and is 2.4x the length of the VIP page. /join is at its bar for layout; it needs colour with a job and the physical photos.

---

## 0. The measured problem (why "too creative")

| measure | /program today | the bar (approved siblings) | target |
|---|---|---|---|
| height at 1440 | **34,787 px**, 24 blocks | VIP 14,735 · registration 22,352 | **about 19,500 px**, 15 sections |
| height at 390 | **45,161 px** | | **30,000 px or less** |
| section grounds | 10 different creams, linens and tints, plus espresso and blue | 2 to 3 | **2 grounds + 1 blue moment** (espresso only on timer, ticker, buttons) |
| font and size pairs | **92** (Manrope alone at 12, 12.5, 13, 13.5, 14, 14.5, 15, 15.5 ...) | | **7 sizes** (section 3) |
| caps labels (tracked) | **67** visible | a few on VIP | functional UI only (about 10) |
| headings with a serif-italic second half | **18** | most VIP headings, but a far shorter page | **3** |
| card instances | **65**, in 23 different card classes | one finish | **one finish**, about 30 instances |
| the same facts shown | practical details 3 times (hero facts, 8 tickets, receipt); 2 receipts in 2 designs; price in 3 sections; fit in 3 places (fit card, right/wrong person, "tap the ones true for you") | | **once each** |

The page isn't over-designed in any one place. It feels unconventional because it repeats itself in a new costume every few screens. **Taming means merging, not stripping:** keep every piece Sean praised, keep the approved order, and give each fact one home.

Defects found on the way (fix in the same pass):
- **Newsreader is not loaded** (`document.fonts` shows only Instrument Serif, Manrope, Nothing You Could Do). The letter's P.S. and two dates fall back to Times. Set the P.S. in Manrope 16 regular (the letter is already sans).
- **Arial** sets the 11 names under the "unedited" screenshots. Use Manrope 600, 13 px.
- **Edges:** on /join, the coach phone in "Your coach, and my promises" ends exactly on the card's bottom edge at 1440 (y 514). Either sit it 32 px inside or let it bleed at least 80 px. The coach thread also stops after "Nearly. Say what they get.", leaving a white phone: finish it with the band-03 lines ("Try: ..." / "Sending it now."). On /program, the still life cuts the laptop window at its left edge and the phone keyboard at the bottom: show whole devices, or crop hard on one detail.
- **Numbers to trace before any reprint (check 14):**
  1. **"30 days" against the dates:** Tue Jan 5 to Mon Feb 1 is **28 days**, and the weeks are 4 x 7 tasks (Week 1 shows "7 tasks", Day 1 to 7). "30 days", "30 daily tasks" (receipt) and "$50 a day" ($1,500 / 30) all depend on it. Ask Ana which is right before printing "Day 1 of 30" on any Gemini object. Don't change it ourselves.
  2. **Jill Hart has two numbers on the site:** registration has $3K in a month from about 300 readers (Ana's facts file); the offer pages have $1,500 in a month from under 400 subscribers (her own testimonial quote). Both may be true at different times; Sean or Ana confirms which goes where.

---

## A. /program, simplified

### A1. The new section list (order kept; merges only)

The order is the one Sean approved ("Yes, reorder it", Jeremy's sequence). Nothing moves except merges into a neighbour. "Cold reader" means a busy 30 to 50 year old who just watched the three days.

| # | section | verdict | the one thing it makes obvious | objection it answers | height 1440 / 390 (now) |
|---|---|---|---|---|---|
| 1 | **Hero**: event strip, pill, headline, animated sunflower, Zoom window, button, then the card foot: 4 facts and the promise | **keep + merge** (promise note and practical details in; Ana quote out) | "This is 30 days with Ana, starting Jan 5, and the doors are open now." | what is it, when, how much time, can she promise income | 1,350 / 1,900 (2,114 / 2,500) |
| - | Ticker | keep | live, real dates | | 38 |
| 2 | **Join in two minutes**: Sean's receipt on the left (prints in .6 s, Due today + button pinned) + What happens when you join and the guarantee's two steps on the right | **merge**: the later "What it costs" receipt and timeline move up here; the separate early order card design goes | "Here is exactly what I'm buying and what happens after I pay." | what happens after I pay, payment plan, what's included, refund | 950 / 1,700 (750 + 1,400 later) |
| - | "On this page" chips | **cut** | | | 0 (56) |
| 3 | **Everything inside The Exit Lab**: bundle photo left, list 01 to 07 right (chef's kiss layout) | **keep** | "Seven things, one price; here they all are at once." | is it worth it | 800 / 1,300 |
| 4 | **Each part, shown**: bands 01 to 03 (one each), bonuses 04 to 06 as one row of three, 07 as a one-line pointer to the certificate | **merge** (bonus bands become one row) | "Each part is real and I can picture using it." | what exactly do I get, is it just videos | 2,450 / 4,200 (3,094 + 2,275) |
| 5 | **The method**: the window painting + Sean's three coloured step cards + the usual way against The Exit Lab | **keep, cut two inserts**: the "Step 3 in practice" $0-post folder and the 8 practical-detail tickets go | "Three steps, one live day each, and it's the opposite of building a course first." | courses never worked for me, I hate selling | 1,500 / 2,600 (3,107) |
| 6 | **Your January**: four week cards in a row + the blue finish line ("That's the month. It starts Tue Jan 5.") | **merge, unpin**: the 4,950 px pinned scroller and the day ribbon go | "Four weeks, a win each week, and on Feb 1 I have these five things." | what will I have at the end, is this a roadmap or a pile of content | 1,500 / 2,300 (5,997) |
| 7 | **Which one sounds like you?** (your message, Ana's reply) | **keep** | "My exact worry has an answer from her." | no audience, no time, writing earns nothing, not a salesperson, courses before | 1,000 / 1,600 |
| 8 | **It fits in the hours you already have** (Sean's favourite) | **keep** | "After dinner, 30 to 60 minutes. That's it." | time, a job, a toddler | 1,000 / 1,700 |
| 9 | **What it costs**: the price ruler, then "How to think about $1,500" (3 numbers + the Exit Number calculator), then Three ways January can go (3 compact rows) | **merge** (three price sections become one); brass scale, right/wrong person cards and the "tap the ones true for you" checklist go | "$1,500 is about six sales of one small offer, and I can split it." | price, is it worth it, what if I do nothing | 1,500 / 2,600 (4,696) |
| 10 | **Who The Exit Lab is for** | **keep** | "This is me / this isn't me." | will it work for me, is it a done-for-you | 700 / 1,300 |
| 11 | **Why listen to me + the letter**: her real photo, the four numbers, then the letter | **merge** (the letter joins Why; its floating video still goes) | "She did this herself, in writing, with no sales calls." | can I trust her, does it work in writing | 1,200 / 2,200 (2,167) |
| 12 | **People like you, getting paid**: 3 lead result cards + the drifting wall + 6 unedited screenshots, "see all" opens them big | **merge** (one proof home) | "People with small lists, in odd niches, got paid." | my topic, my list is too small | 1,700 / 3,000 (3,020) |
| 13 | **The guarantee certificate** | **keep** | "If I do the three things and don't sell, I get every penny back." | refund, risk | 950 / 1,500 |
| 14 | **What's stopping you, answered** (all 15 answers open) | **keep**, rows tighter | "Every other question, answered." | everything left | 1,700 / 3,600 (2,106) |
| 15 | **Doors close Thursday, December 24** + footer | **keep** | "The deadline is real and it's why everyone starts together." | why now | 1,250 / 1,900 |

**Target: about 19,500 px at 1440 (down 44%), 30,000 px or less at 390.** That lands between the VIP page and the registration page, which is right for a $1,500 offer.

**Kept, as Sean praised:** Everything inside (#3), the receipt (#2), the certificate (#13), the animated sunflower (#1), the wall of love (#12), the three coloured step cards (#5). Also kept, because Sean asked for them: the message thread (#7), the hours calendar (#8), the numbered three ways (#9), the window view (#5), the live layer (header, strip, ticker).

**Cut, and why (Sean's call where he asked for the piece):**
- **"Step 3 in practice" ($0 post):** a lesson inside a sales page. Sean already asked "why is this here?" (msg 38). It was Claude's suggestion, which he accepted, so **ask once**; my vote is to cut.
- **The 8 practical-detail tickets:** the same facts are in the hero foot (#1) and the receipt (#2). Sean's ask was "less ignorable, skimmable"; the hero foot is the most skimmable place on the page.
- **The pinned January scroller:** 4,950 px of scroll for four weeks. The weeks stay open and visual (his "never toggle" rule holds), as four cards.
- **Brass scale, right/wrong person cards, the true-for-you checklist:** each repeats Who it's for or the three numbers.
- **"On this page" chips, the second receipt design, the letter's floating video still, the hero's "How We Grow" brand row** (the header carries the mark).

### A1 detail: what each merged section looks like (buildable)

**1. Hero (1440 card 1,200 wide; 390 full width, 20 px sides).**
- **Remove the painted sky band** above the card: it was a judge idea, not Sean's. The card sits on cream with the linen grain at 4% opacity.
- **Event strip:** keep the five stops, but drop the dashed connectors. Done stops at 13 px struck through; the current stop in pink `#F72585` with a dot; next stops at .45 opacity (Fladlien 2.8). Replace the caps "YOU ARE HERE" pill with the pink dot.
- **Headline:** H1 76 px / 44 px with the sunflower band on "in 30 days" (keep). Sunflower animation: right of the headline, 96 px at 1440; at 390, 56 px after the last word.
- **Card foot**, one row of 4 facts at 1440 (2 x 2 at 390), Manrope 15/700 title and 14 body:
  - When: Tue Jan 5 to Mon Feb 1;
  - Each day: one task, 30 to 60 min;
  - With me: 4 live review calls, 60 min;
  - Doors close: Thu Dec 24, 11:59 pm New York (+ the visitor's own time).
- **Under the facts,** the promise as two 15 px columns starting with bold words, not caps eyebrows: "**What I promise:** ..." / "**What I can't promise:** ..." (same words), with her pink signature at the end. Hairline above, no card.
- **The Ana quote** ("I started with 12 subscribers ...") moves to #11 as its pull line.

**2. Join in two minutes (1440: receipt 470 wide left, text 560 right; 390: text, then receipt).**
- The receipt is Sean's praised one (flask lockup, Qty / What you get / Price, 7 rows, Due today + ticket button pinned).
- Add the early card's two pay tiles (2 payments $850 / Pay in full $1,500, save $200) above Due today; tapping a tile updates Due today and every button line (already built).
- Right column:
  - H2 "Join in two minutes." (roman), the three ticks;
  - What happens when you join as five rows: date in a 96 px bold column (Now, Day 1, Tue Jan 5, Every week, Mon Feb 1), text 17 px, **no vertical rail**;
  - "My First Sale Guarantee" in two rows the same way;
  - Ana's face 56 px + signature + "See you on Tue Jan 5."

**3. Everything inside (layout unchanged).**
- **Left:** the bundle photo (C, P0) at 600 x 480 (5:4). The interim still life shows whole devices until it arrives.
- **Right:** the list rows 01 to 07, 76 px tall. The thumbnails become each item's physical photo crop, 96 x 72, radius 6, hairline; painted flats stay until the photos arrive.
- "Not another course to watch alone" stops being a pink caps eyebrow. It opens the lede as a Manrope 600 ink sentence (same words).
- Under the photo, one 13 px caption (NEW COPY for Ana, see C).

**4. Each part, shown.**
- **Bands 01 to 03:** alternating sides. Picture 640 x 420 (the physical photo with the real screen on it, C) and text 440 wide. Serif H3 40 px, two lines of 18 px body, max 3 fact chips. Each band about 500 tall with 96 px between them.
- **Bonuses:** one row of three on the linen ground. Each has its photo at 4:3 (376 x 282), a pink "Bonus" chip (not "04 · Bonus"), a serif title 30 px and 2 lines.
- **At 390:** bands stack picture then text; the bonus row becomes a scroll-snap rail, cards 300 wide with the next one peeking 40 px.
- **07:** a one-line row with the envelope thumbnail: "And my First Sale Guarantee: your first sale, or every penny back." It links to #13.

**5. The method.**
- Painting 1,040 x 400 at 1440 (390: 350 x 220 crop centred on the middle island), repainted per A4.
- The three step cards stay exactly as built (yellow / blue / pink), minus the "STEP 1" caps label: the day pill "Live on Day 1 · Dec 8" is the number.
- Then the usual way against The Exit Lab: two big columns at the same width as the cards, 26 px serif titles, three lines each. It is one card (the Lab side) beside plain text (the usual way, struck through). Not two cards.
- Under it, the one line "Their replies tell you who it's for ..." and the button.

**6. Your January.**
- Four cards in a row at 1440, each 276 wide, gap 20.
- **Each card:**
  - an 8 px top band in its step colour (week 1 `#FFD400`, week 2 `#1B63A9`, week 3 `#F72585`, week 4 ink);
  - the dates in Manrope 700 15, the win in serif 26 ("Real people know what you're building." etc., existing lines);
  - the week's screen at 276 x 207 (the J1 to J4 photos when they arrive; until then /join's real week screens, so both pages share one system);
  - "You keep: ..." in bold, and one blue line "Live review call 1: I review your invitations".
- **At 390:** a scroll-snap rail, card 300 wide, with "Swipe for more →" (the /join pattern).
- **Then the blue finish line:** full-bleed `#1B63A9` with her painted sea texture at the bottom, 340 tall. "That's the month. It starts Tue Jan 5." in cream serif 56, the five outcomes in two columns, the button. Gustavo's quote leaves (it lives in #12).

**9. What it costs.**
- H2 "What it costs" + the lede; the price ruler as built, with its three painted objects.
- **Then a 2-column row:**
  - left: the three numbers ($50 a day / 6 sales / 1 sale or every penny back), Manrope 800 44 px, hairlines between, **pending the 28-day check**;
  - right: the Exit Number calculator card (interactive, keep).
- **Then Three ways January can go** as three rows, 96 px each: keep the 1 2 3 circles (Sean asked for them), drop the dashed lanes, keep the painted outcome per lane, and put the "Send it with me" row on white with the sunflower 3.
- One button.

**11. Why listen + letter.**
- **Left:** her real photo, 360 x 450, no frame, no tape.
- **Right:**
  - the H2;
  - the pull line from the hero;
  - the four numbers in one row (Manrope 800 40 px: $1.4M · About 80,000 · 0 · Forbes), 14 px captions, hairlines, no pins, sticky notes or painted props;
  - then the letter at 620 measure with her signature and the P.S. in Manrope.

**12. Proof.**
- The three lead cards and the drifting wall as built: three columns at 1440, one at 390, pause on touch.
- Then six of the unedited screenshots in a 3 x 2 grid, each card 240 tall (crop at the top of the post, never mid-word). "See all 18" opens them big in a lightbox: proof, not the plan, so it's not a toggle of the plan.

**14. FAQ.** Keep all 15 open. Row padding goes from 24 to 16 px; questions in bold Manrope 18, answers 16.

### A2. The objection map (only facts already on the page or in Ana's drafts)

| the hesitation | where it's answered | the fact used |
|---|---|---|
| **$1,500 is a lot** | #9 ruler, three numbers, calculator; #2 receipt | $67 VIP, $197 Sprint, $1,000 private session; six sales of a $297 offer cover the Lab; "$50 a day" (**pending the 28 vs 30 day check**) |
| **Can I pay in parts?** | #2 pay tiles; header button; #15; FAQ | 2 payments of $850, or $1,500 in full (save $200), chosen at checkout |
| **I don't have time / I have a job** | #1 facts; #8 hours; #7 message; FAQ | one task, 30 to 60 min; the coach answers at 10 pm; a missed day costs nothing, the next task waits |
| **I have no audience** | #1 subhead; #7 message; FAQ | "even if you're starting with zero readers"; Day 1 Exit Number, by day 7 you invite 10 real people |
| **Tech / I've never set up a checkout** | #6 week 2; #4 coach band; FAQ | Week 2: your offer page, your terms and your checkout; the coach checks your work as you write it. A dedicated "is it technical?" answer **needs Ana** (don't invent) |
| **Will it work for my topic?** | #12 niches; FAQ "My topic isn't business" | health, education, books, coaching, parenting, creative work; the podcast host, chess writer, coach cards |
| **Do I have to use Substack?** | FAQ | "I use Substack ... works on other platforms"; Substack is free to start |
| **Courses never worked for me** | #5 usual way vs Lab; #7; FAQ | a start date, a task every day, four live reviews, daily feedback, a guarantee that pays only if you did the work |
| **I hate selling / not a salesperson** | #5 step 3; #11; #7 | sell in writing without sales calls; her 0 sales calls |
| **Will Ana see MY work?** | #4 band 02; FAQ | 3 to 5 people on every call, 12 to 20 across the Lab; daily coach feedback; a private 1:1 can be added at checkout |
| **Refund?** | #13 certificate; #2 guarantee rows; FAQ | 30 daily tasks, 3 of the 4 calls, sales email to 10 real people; no sale by Feb 28, 2027 → every penny back, either payment option |
| **What happens after I pay?** | #2 | Now / Day 1 bonuses / Tue Jan 5 / every week / Mon Feb 1. ThriveCart's receipt email and customer area exist (THRIVECART doc). **Where the Lab lives and how you log in: needs Ana** |
| **Live call times and recordings** | not answerable today | the calls are weekly and 60 minutes. **Day, time and whether replays exist: needs Ana.** When known, show them in New York + the visitor's city like every other time on the page |
| **How long do I keep access?** | not answerable today | **needs Ana** |
| **Why the deadline? / Can I join later?** | #15; #1 facts | everyone starts together Jan 5, so reviews happen at the same moments; doors close Thu Dec 24, 11:59 pm New York |
| **What's new vs the free event?** | FAQ (first question); #3 | at The Exit Plan you saw the first part of each step; in the Lab you do all of it with me |
| **Will I make money?** | #1 promise; FAQ | "What I can't promise: an income number"; the guarantee shares the risk |
| **Can I trust her?** | #11; #12 | $1.4M, about 80,000 readers, 0 sales calls, Forbes "must-subscribe" (the Forbes and 12-subscriber lines were flagged Dec 2 for Ana to confirm) |
| **Is checkout safe?** | #2 "Secure checkout"; /join "Private and secure" | secure, encrypted checkout; card details never touch our servers |
| **Hidden costs?** | FAQ | no; Substack is free to start; everything in the Lab is included |
| **From anywhere?** | FAQ; visitor-time lines | online; tasks fit your schedule |

**For Ana (one message, short):** 28 or 30 days? Live call days and times, and are they recorded? How long is access? Where do buyers log in? Can the worksheets be printed, and does she send the guarantee as a document? The 12 missing Vault titles. Which Jill number goes where.

### A3. The taming: a design system for this page

**Grounds: 2, plus 1 moment**
- Base: cream `#FFFCF7`. Quiet: linen `#F6EFE3` with the existing grain.
- They alternate per the A1 table: linen on 4 (the bonus row), 7, 9, 11, 13, 15.
- **One blue moment:** the January finish line `#1B63A9`.
- Espresso `#2B1F12` only on the timer, the ticker, the button body and Due today.
- Yellow `#FFD400` only on the button stub, highlights, sunflower and footer.
- Pink `#F72585` only for the "now" dot, her signature and the bonus chip (`#DF098A` for small pink text).
- Tints `#BFD7EC` `#FFC6DE` `#FFE27A` only inside the step cards and the week bands. The step colours mean the same thing on both pages: Your People yellow, What to Sell blue, Sell It in Writing pink.

**One card finish**
- `#FFFEFA`, radius 10, 1 px `rgba(26,20,18,.10)` border.
- Shadow `0 1px 2px rgba(26,20,18,.06), 0 14px 32px -14px rgba(26,20,18,.18)`.
- Real software windows keep their own chrome. The certificate and receipt are real objects with their own finish. No other card styles.
- At most one card type per section.

**Type scale (1440 / 390), 7 sizes**

| role | font | size 1440 / 390 |
|---|---|---|
| H1 | Instrument Serif | 76 / 44 |
| H2 | Instrument Serif | 56 / 36 |
| H3 | Instrument Serif | 32 / 26 |
| lede | Manrope 400 | 20 / 18 |
| body | Manrope 400 | 17 / 16 |
| small (labels, captions, legal) | Manrope 500 | 14 / 13 (legal 12) |
| numbers | Manrope 800 | 44 / 36 (receipt total as built) |

- Mockups keep their own UI fonts at 12 px and up (11 on phones, as already ruled).
- **Serif italic second half: 3 headings only.** Hero (as the highlight), "Your January, *30 to 60 minutes at a time.*" and "Doors close Thursday, *December 24.*". The other 15 go roman.
- **No eyebrows** above any heading: the heading is the marker.

**Decorative moves:** one per section (a painting, a made object or one motion moment), never two. Count in the hero today: sky painting, sunflower, painted attendees, strip, pill, highlight, quote card. After: sunflower + the Zoom window; the strip and pill are information.

**Painted art allowed only in these places:**
- the sunflower (hero);
- the attendees inside the Zoom window (Sean's "people in different colors");
- the method window;
- the painted objects on the price ruler, in the Who-it's-for rows and on the 3 lead proof cards;
- the January finish-line sea;
- the door sticker on the closing calendar;
- the footer village.

Nowhere else. Physical photos (C) replace the painted flats in lists when they arrive.

**Buttons:** one ticket button, one label ("Yes, I want my first sale") with the price line under it, 8 on the page: after #1, #2, #4, #5, #6, #9, #13 and #15.

**Motion:** one moment per section, keyed to scroll. The receipt prints, the sunflower blooms, the wall drifts, the calculator counts. No drifting grounds.

#### Six Claude marks: measured instances, and which go

1. **Tracked caps labels (67 measured).**
   - **Go:**
     - "What I promise", "What I can't promise", "Already decided?", "On this page";
     - "Not another course to watch alone", "Included", "04/05/06 · Bonus", "The method · my 3 steps", "Step 1/2/3", "Step 3, in practice", "The method";
     - "The practical details" and its 8 ticket labels, "By Mon Feb 1 you have:", "Before you decide", "Your Exit Number";
     - "For the right/wrong person", "Is this for you?", "Join if you" and "Don't join if you" (become bold sentence case 17), "Why listen to me on this", "Real people, real numbers", "Word for word";
     - "Live review call 1 · 60 minutes" (becomes sentence case), "You are here" (becomes the pink dot).
   - **Stay** (they are the real object's own type): the flip timer's DAYS HRS MIN SEC, the ticker (a live-TV chyron), the Zoom lower third "Coming up", the receipt's "Due today", and "My First Sale Guarantee" on the certificate.
2. **Numbered step labels.**
   - **Go:** "Step 1/2/3" on the cards (the day pill numbers them), the "04/05/06 ·" prefixes, and the 1 2 3 circles on the method painting.
   - **Stay:** the 01 to 07 index in Everything inside (a real inventory, Jeremy's numbered parts, approved), and the three ways' 1 2 3 (Sean asked).
3. **Serif-italic second half (18 measured).** 15 go roman; 3 stay (A3 type).
4. **Bars and sliders.**
   - **Go:** the January day ribbon (1 to 31) with the pin; the dashed connectors in the hero strip; on /join, the 28-segment week progress bars.
   - **Stays:** the price ruler (a v6 piece Sean kept, then asked "more visual").
5. **Rounded card on cream (65 instances, 23 classes).**
   - **Go:** the promise card, the 8 tickets, the right/wrong cards, the 4 pinned "why" cards, the true-for-you checklist card, the early order card.
   - **The rest** take the one finish.
6. **Connector lines.**
   - **Go:** the hero strip dashes; the vertical rails in What happens when you join and the guarantee timeline (a date column instead); the three-ways dashed lanes.
   - **Stays:** the route on the method painting (a line whose shape says "route").

### A4. Repaint in Ana's style, and the mockups that need a better look

**Repaint (paint engine, `tools/paint/`):**
- **R1 · Method window** (`lab-view-v3`): recolour the three island objects to the step-card colours. The envelope bundle gets a `#FFD400` ribbon and seal; the gift box stays `#1B63A9` with a yellow ribbon; the mailbox goes from grey to `#F72585` with a cream flag. Remove the painted 1 2 3 circles. Then the painting and the cards read as one thing without connectors.
- **R2 · January finish line:** keep her painted sea, but only along the bottom 120 px of the blue band. Text sits on flat `#1B63A9`, never on the waves (readability first).
- **R3 · Week icons for "You keep":** reuse the four painted objects from the step cards (envelope, gift, mailbox, plus a planner for week 4) at 40 px, so the weeks rhyme with the steps.
- **Not repainted, cut instead:** the brass scale, the ticket icons, the pins and sticky notes on the Why cards, the painted sky band above the hero.

**Digital mockups, exact changes:**
- **D1 · Band 01 phone:** remove the painted vine that crosses the lock screen. Nothing sits over the product.
- **D2 · Still life (interim):** show both devices whole (laptop window not cut at the left; phone keyboard not cut at the bottom), or crop hard to the phone thread. Replaced by P0 when Gemini delivers.
- **D3 · January week screens:** use /join's real week screens (inbox filling with replies, test-mode checkout, offer page on the phone, send dialog + lock screen). Today /program's Day 1 card shows a coach phone with one bubble and an empty white thread: no empty templates.
- **D4 · /join coach phone:** finish the thread and fix the edge (section 0).
- **D5 · Unedited screenshot cards:** names in Manrope 600 13; crop each post to its top 240 px.
- **D6:** every device frame in the bands becomes the Gemini photo with the screen composited (the green-plate method in `GEMINI-ALL-PROMPTS.md`), so the same mockup appears physical on both pages.

---

## B. /join: colour with a job, inside Sean's locked layout

**Locked, untouched:** section order, the grid, the header, the brand line, the ticker, the order card and Ana's note (their structure and words).

**Colour code (the same meaning on both pages):**
- **core parts 01 to 03:** Greek blue (`#1B63A9` solid, `#EAF2FA` / `#BFD7EC` tint);
- **bonuses 04 to 06:** pink (`#F72585` solid, `#FFC6DE` tint, `#DF098A` small text);
- **the guarantee:** sunflower (`#FFD400`, `#FFE27A`);
- **the weeks:** follow the steps (yellow, blue, pink, then ink for week 4).

| # | block | the move | 1440 / 390 |
|---|---|---|---|
| B1 | **Physical photos** (Sean: "the same mockups we used for the main page") | (a) The **bundle shot P0** inside Ana's note, directly under the "Here's what you get" bar, full column width, 16:9, with the 13 px caption under it. (b) Rows 01 to 06: the painted 48 px icon becomes the item's physical photo crop, 4:3, radius 6, hairline; text starts at 144 px (390: 108 px). (c) Guarantee section: the **envelope photo P7** where the arch badge sits now, with the arch seal visible as the wax seal | (a) 600 x 338 / 342 x 192 · (b) 120 x 90 / 88 x 66 · (c) 260 x 325 / 200 x 250 |
| B2 | Bars inside Ana's note | "The Exit Lab. Here's what you get" bar: espresso → `#1B63A9`, cream Manrope 700 15. "Three bonuses, yours on day 1" bar: espresso → `#F72585`, white text. "Bonus" chips: yellow → `#FFC6DE` with `#B0125F` text | bars 44 px tall |
| B3 | "Your January, four pages of it" (4 mini cards) | Week 1 `#FFE27A`, week 2 `#BFD7EC`, week 3 `#FFC6DE`, week 4 white with the 2 px ink border and a sunflower `#FFD400` top band (today only week 4 is coloured). Same heavy ink offset shadow (Sean's v6 look) | as built |
| B4 | "Four weeks. A win every week." (4 split blocks) | Left panel ground in the week's pale tint: `#FFF6CC`, `#EAF2FA`, `#FFEAF3`, `#FFFCF7`. The week chip in the solid tint with ink text. **Cut** the 28-segment progress bar and the dashed rule (mark 4). The right panel stays neutral `#EFE7DA` so the screens read | as built |
| B5 | "Your coach, and my promises" | Section ground `#FFF0F6` (the restrained blush Ana's brand allows); cards white. The four phase tiles: "Now" tile white with an ink border (as is); the other three on `#FFF0F6` | as built |
| B6 | "January, start to finish." calendar | Week rows tinted in the week tints (cells at 50%), launch day 25 stays solid `#FFD400`. The side list's three "All month" boxes: coach blue tint, calls blue tint, bonuses pink tint (the code) | as built |
| B7 | Results | Keep Jill's yellow card. The three lead cards' painted objects stay. No more colour here: proof stays calm | |
| B8 | The closing dark section | **Option for Sean** (pending since Dec 2: "whether /join loses some espresso"): espresso → `#1B63A9` with the painted sea along the bottom 100 px, which rhymes with /program's finish line. The button stays sunflower. If he says no, leave it | |

**What is NOT added to /join:** no new sections, no painted scenes, no eyebrows, no second hero image. Colour appears only where it labels a kind of thing. The page stays a checkout with information underneath.

---

## C. Physical mockups for Gemini

**The aim** (Sean, msg 73): "they would see more of its worth if it's a physical thing." The existing pack (`GEMINI-ALL-PROMPTS.md`) photographs devices on tables. This round adds **objects you could hold**, used where the deliverable truly is a document or a set, and keeps real devices where the deliverable is software.

**Method, unchanged:**
- Claude designs every printed face and screen as an exact flat (`tools/offer-art/mock/`).
- Gemini makes only the room, the light and the material.
- Screens use the green plate; Claude composites the real screen back.
- Ana's face is never generated.

**Honesty:**
- No photo claims they receive goods. One caption under the bundle on both pages (NEW COPY, for Ana): **"Shown as objects so you can see it all at once. Everything in The Exit Lab is online."**
- Alt text for each object photo starts "Pictured as ...". Footer disclaimer addition (NEW COPY): "Product photos show the Lab's parts as objects; the Lab itself is online."
- If Ana confirms printable worksheets or a sent guarantee document, P6 and P7 lose their caption and gain "print it if you like paper".

| id | deliverable | the physical object and scene | Claude exports (flat) | stays digital? |
|---|---|---|---|---|
| **P0 · HERO BUNDLE** | Everything inside | **Overhead three-quarter flat lay on her pale olive-wood table, morning light from a blue-shuttered window.** Laptop open on Day 1 (green plate), phone face up with the coach thread (green plate), the tear-off day pad, the spiral workbook open, the kraft Vault box with folders, the guarantee envelope with a pink wax arch seal, a cup of Greek coffee, one sunflower in a terracotta pot. Seven objects for seven parts, none overlapping another's face | the 6 faces below at print size + 2 screens | the bundle is the hero for #3 (/program) and B1a (/join). Crops: 16:9 2400 x 1350 master, 5:4 for /program, 16:9 for /join, 4:5 for phones |
| **P1** | 01 · 30 days, one task a day | **A linen-bound tear-off day pad on a small oak stand**, the top sheet mid-tear (the made object acts): "Tue Jan 5 · Day 1 · Your Exit Number · 30 to 60 minutes", the edge of "Day 2 · What people already ask you for" below. The laptop with the task page soft behind | top sheet + second sheet, 1200 x 1500. **Hold printing until Ana answers 28 vs 30** | the pad is physical; the screen behind is the real UI |
| **P2** | 02 · Four live review calls | **Laptop on the Zoom call** (green plate → band-02: Ana's real frame, the shared offer marked in her pink pen) and beside it **a printed copy of the same sales email with her pink-pen marks** ("Lead with this", the circled line), a pink pen across it | the printed email page, A4 2480 x 3508; the call screen | mixed: the call is real software, the printout makes "reviewed" touchable |
| **P3** | 03 · Ana AI Coach | **Phone in a hand at 10 pm in a kitchen, thumb on the frame**, the real coach thread (existing prompt 3) | the thread screen 1170 x 2532 | **stays digital:** it is software; any physical stand-in (a card, a robot) would be false |
| **P4** | 04 · The Bonus Vault | **A kraft archive box, lid off, the flask wordmark blind-stamped inside the lid**, 15 hanging folders with blue, pink and yellow tabs. The front folder "Your First $1K After Corporate" lifted 4 cm; two readable tabs, "Pricing" and "Workshops that convert"; **the other tabs face away** (12 titles need Ana) | 3 tab labels, the folder front, the lid stamp | physical |
| **P5** | 05 · The Exit Plan recordings | **Laptop on the terrace at dusk playing Day 1** with the three real-slide thumbnails (existing prompt 5) | the player screen | **stays digital:** a disc or tape box set would claim a physical product and look dated; her real slides carry it |
| **P6** | 06 · The worksheet pack | **The printed spiral workbook** open at "Your Exit Number", filled in pencil ($3,000 / $297 circled / 11), a second copy closed underneath showing the cover (existing prompt 6) | cover + spread (exist) | physical: the strongest believable object |
| **P7** | 07 · First Sale Guarantee | **The certificate on deckled cotton paper, half out of an opened cream envelope**, a broken pink wax seal with the arch mark, her signature in ink, morning light on the table (the object acts: it has been opened) | the certificate face A4 (exists as mock-07), the seal | physical. Pick the envelope over a frame: you don't frame a refund promise, you keep it |
| J1 to J4, H | the weeks, the hours | as in the existing pack (devices with real screens) | exist | stay digital: they show work being done |
| - | hero Zoom window, the message thread, the calculator, the hours calendar | | | **stay live HTML:** interactive, and the hero holds Ana's real frame |

**Run order:** P0 first (it sets the house, light and table for the set). Then P6, P7, P4, P1, P2. Then the screen ones only if the existing pack's runs aren't done yet. One Gemini chat per prompt, the closing block from `GEMINI-ALL-PROMPTS.md`, plus: *"Same house, same light, same table as the attached P0 photo."*

**Claude checks every return at 1:1 before placing it:**
- every printed word against the flat;
- no generated logos;
- hands with five fingers and no thumb on a screen;
- the contact shadows real;
- the light direction matching P0.

---

## Ranked build order (impact first)

1. **Merge the duplicates on /program** (A1 #2, #6, #9, #11, #12): one receipt, unpinned January, one price section, Why + letter, one proof home. This alone removes about 12,000 px.
2. **Cut the inserts** (tickets, $0 folder, brass scale, right/wrong cards, checklist, on-this-page chips, sky band). Ask Sean once about the $0 folder.
3. **The system pass** (A3): 2 grounds + blue, one card finish, 7 type sizes, eyebrows gone, 3 italic headings. Then run the marks script again and post the counts.
4. **Font and edge defects** (Newsreader, Arial, the /join coach phone, the still-life crops, the band-01 vine).
5. **/join colour code** B2 to B6 (an hour, no layout change).
6. **Gemini flats** for P0, P1, P4, P6, P7, P2, sent to Sean as one pack. Then B1 and the #3 / #4 photos as they arrive.
7. **R1 to R3 repaints.**
8. **Ana's answers** (28 or 30 days, calls, access, login, printable, Vault titles, Jill) → update copy only where she answers.
9. **B8** if Sean says yes.

Then a full round on both pages at 1440, 1024, 820 and 390, in a real slow scroll, before Sean sees anything.

## Only Sean or Ana can supply

- **Sean:**
  - cutting the $0-post folder (he accepted it on Dec 2);
  - B8 (the /join closing colour);
  - approving the NEW COPY captions;
  - running Gemini.
- **Ana:** the questions in A2's box.

## Learnings candidates

1. **Measure a page's length against its approved sibling before judging sections.** /program was 2.4x the VIP page and 1.6x registration when Sean said "make it simpler". Its sections were each fine; the length and the repeats were the fault. Evidence: section probe, Dec 5. Check: scroll height ÷ the bar page's, and a list of every fact shown more than once.
2. **"Too creative" is countable.** The page that drew it had 92 font-size pairs, 10 grounds, 67 caps labels, 18 italic second halves and 23 card classes. A one-script count of distinct sizes, grounds and card classes is the taming check, run before and after. Evidence: `wn/marks.js` output in this round.
3. **When the director asks for simpler after praising pieces, merge before you cut.** Keep every praised piece and its order, and give each repeated fact one home. The hidden source of "unconventional" here was the same facts in three costumes (practical details 3 times, 2 receipts, 3 price sections, fit 3 times). Pending Sean's reaction to the build.
