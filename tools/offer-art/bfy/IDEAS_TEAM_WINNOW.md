# Winnow ideation, team block

/built-for-you/, the "crew" block (`built-for-you/index.html` lines 91 to 100, `assets/bfy.css` lines 491 to 499). Ideation round, not a bug round.

Sean, verbatim (Dec 9): "looks underhwelming 3rd priority section. ask winnow and quill for ideas." What the block has to do, also his words: "say something about us being experts and already doing this for a lot of creators, and that we work backend for the biggest creators in the space ... just for them to think, 'Oh, okay, experts are going to be handling this stuff, and they know what they're doing. They know their shit.'" The frame stays: done for you, an investment, told by Ana; the team's craft is the proof, not the headline.

**How I judged:** the local page (this checkout, same block as live) in headless Chromium at 1280, 390 and 320, deviceScaleFactor 1, after a full scroll so lazy images loaded. I cropped the block with the filmstrip above and Ana's quote below, took the viewport a skimmer sees when the block arrives, and read the computed styles. Stills only: I didn't watch the night sea or any motion. Sean's screenshot (`team-block-sean.webp`) matches the render.

Hard limits held in every concept below: no client names, no counts of creators or launches, no revenue, nothing invented, no After Harvest branding (it is "my team" in Ana's voice), no em dashes, 320 to 1440 wide. Words are Quill's job. Any line I quote below is a placeholder to show the idea and needs Quill and Sean (J11).

---

## 1. Why it is underwhelming

**What a skimmer sees in 2 seconds (1280 viewport, block centred):** the bottom of the bright filmstrip, then a faint grey box with a yellow italic phrase ("do this for a living") and a row of outlined chips, then Ana's big serif quote and her face. The eye goes strip, then Ana. The box is what you scroll past to get from one to the other. It reads as "services we offer", the footer of an agency site.

Evidence, measured:

1. **It's the smallest voice in a three-part sandwich.** The H2 above is 58.9 px, Ana's quote below is 39.7 px, and the crew head is 38 px. On a phone: 37.4, 27 and 28. The block is set as the quietest statement between two louder ones, so it reads as third priority. That's exactly how Sean described it.
2. **It says the same thing as its neighbours, only weaker.** The strip proves it ("Every page that got you here was built for me"), and the quote right after says it again ("by the people who built every page you just came through"). The block is the middle of three, and the only one with no proof in it. Its claims are all abstract: "many creators", "some of the biggest", "many times". A reader has nothing to check.
3. **Tell, not show.** The proof Sean wants ("they know their shit") is carried by eight service names in pills. Pills are a menu, not proof. Five of the eight (VSLs, webinar slides, 3-day events, funnels, the live operation) aren't what this buyer is paying for, so the list reads like the agency's own catalogue on Ana's page. That's an After Harvest feel without the name.
4. **The container says "footnote".** The fill is `rgba(255,248,238,.04)` on navy, roughly a 1.1:1 lift, with a 15% wash border. It sits at 900 px wide under a 1180 px strip, so it reads as a caption to the strip, not a beat of its own. The body copy is 17 px at 82% wash.
5. **Claude marks, counted:** a tracked caps label ("WHAT THEY BUILD FOR CREATORS", mark 1), a serif-italic second half (mark 3; page-wide and approved on the H1, so not this block's fault alone), and a rounded card (mark 5, the dark variant). The pills are on the ✗ list too. That's three marks plus pills in one small block.
6. **On phones it turns into chip soup.** The card is 584 px tall at 390 and 705 px at 320. The eight pills wrap into 7 rows and take more height than the paragraph. On a phone, most of the "expert" beat is outlined lozenges.
7. **Placement and order.** It answers "who are these people?" before Ana has said she's having it done for you (her quote comes next). The credential arrives before the reason it matters.

Bottom line: no restyle of this card fixes it. The idea is a list. It needs a proof the reader can see and recognise in under a second.

---

## 2. Concepts, ranked

### #1 (my pick): "You were inside one of their launches." The whole roll

- **The one-line idea:** the six-page filmstrip is only one row of what the team made for Ana this week. Pull back and show the whole roll, every real piece the buyer met during the Exit Plan: pages, slides, emails, the live room, the replays, the calculator. Then one plain line: this is what they do, full time, behind the scenes for some of the biggest creators in the space.
- **What the skimmer sees first:** the strip they just scrolled past shrinks into one row of a much bigger sheet. Around it are dozens of things they recognise from their own week: the Day 1 title slide, the "we're live" email, the Zoom room, the replay page, the Exit Number calculator. The reaction we want is "wait, that was all them?" That's the stop, and it's true only for this reader, one minute after buying (the Dec 9 rule for upsell lines).
- **Layout, desktop (1024 to 1440):**
  - The strip and its H2 stay exactly as they are; the sheet extends them, so it isn't a new section.
  - As the strip scrolls to centre, a short sticky stretch (about 0.8 of a viewport) scales the strip down to about 60%. It becomes the top row of a contact sheet, and the other rows fill in under it one at a time. This is the "zoom out to the context" move (ledger §2d.5).
  - Rows by kind, so the pills become row labels on real instances:
    - **Pages:** the existing six.
    - **Slides:** Day 1, 2 and 3 title slides plus three story slides.
    - **Emails:** the live and replay headers.
    - **The live room:** the /zoom page, a replay page, the calculator, the VSL still.
  - Each row label is plain Manrope, 15 to 16 px, sentence case, set left of its row. No caps and no pills.
  - Frames are square pastes at real ratios (about 170 to 190 px wide at 1280, six per row), one gutter, no tilts.
  - "This page" stays the only lit frame (yellow ring, "you are here").
  - Under the sheet comes one sans line at 20 to 22 px with one yellow phrase. Placeholder: "That was one launch. My team does this full time, behind the scenes for some of the biggest creators in the space."
  - Then Ana's quote as it is. Its last clause ("by the people who built every page you just came through") now lands on proof the reader has just seen.
  - Delete the card, the caps label and the pills, and close the gap: the quote's top margin goes from 80 to about 64.
- **Layout, phone (320 to 640):**
  - No sticky scaling. The strip stays the swipe row it is now.
  - Under it, the other three rows become a 3-column grid with its label above: frames about 108 px wide at 390 and 90 px at 320, two lines of three per kind, so 18 frames.
  - These frames are for recognition, not reading, so small is fine. The test is "I've seen that".
  - Then the line and the quote. The height is about 640 px at 390, roughly the card's 584 px, with real proof in it instead of chips.
  - Reduced motion and no-JS get the full sheet, already drawn.
- **What feeds it (all real, all Ana's own launch, so no client names and no counts):**
  - Pages: `img/bfy/film-reg/vip/conf/sales/checkout/this.webp`.
  - Slides: `img/slides/title-day1.webp`, `title-day2.webp`, `title-day3.webp`, `day1a.webp`, `s1` to `s6`.
  - Emails: `img/email/live-day1..3.jpg`, `replay-day1..3.jpg`, `replay-qa.jpg`, `lab-receipt.jpg`.
  - The live room: new 640 px captures of `/zoom/` (toasts off, no attendee names), `/replay-1-free/` and `/exit-number/` (or `img/conf/calc-ipad.webp`), plus a VSL still from `img/vsl/`.
  - Skip `vip-kit.jpg` and VIP pages, since only VIP buyers saw them, and anything after this page (/welcome).
  - Facts for the line come from Sean's Dec 9 words and the team's public vocabulary ("plans, builds and runs the whole event"), with no numbers.
- **Effort:** medium, about half a day to a day.
  - About 12 new 640 px webp captures with the existing Playwright render.
  - A CSS grid and the row labels.
  - About 60 lines of scroll-linked scale in `bfy-v2.js`, IntersectionObserver plus transform only, with a reduced-motion fallback.
  - Thumbnails at 480 w, lazy-loaded, about 25 KB each.
- **Risks:**
  - **(a) Montage read** ("random piles", V4-270). Avoided only by strict order: rows by kind, frames in week order inside each row, square pastes, one gutter. Never scattered or overlapped.
  - **(b) Team weight.** Sean said v3 was "too much about the team building". This merges two beats into one; it doesn't add one. Desktop grows by about 300 px over the card; phone is about the same.
  - **(c) Truth, [SEAN] needed:**
    - confirm every piece on the sheet was made by the team. Slides, email headers, pages, the calculator and the video edits are in this repo, but who wrote the email copy is `unknown`;
    - confirm Ana is happy to say "my team" ran the live room.
  - **(d) Not every buyer came live.** Lead each row with the pieces every buyer touched (registration page, emails, sales page, order page).
  - **(e) Privacy.** The /zoom toasts and any slide or replay with attendee names stay out.
- **Side note:** the existing strip tilts each frame ±1.2° ("fake-hand micro tilts", ledger §3). Square them when the sheet is built.

### #2: "Ana's note, their page." One line in, a finished page out

- **The one-line idea:** expertise as judgment. Show two or three real moments where Ana gave her team one rough line and got back a finished, better thing.
- **What the skimmer sees first:** a short line in Ana's words, then the real page it became, big. The first pair is her real note, "If I Wanted to 5x My Salary in 2027, Here's what I'd build first. This makes people curious". It became the registration headline, which is visible in `film-reg.webp`.
- **Layout:**
  - Desktop: two or three pairs in one row, each a real page crop (about 360 px) with Ana's line set above it in plain Manrope, credited "Ana, to my team". No bubbles, no app chrome.
  - Phone: the pairs stacked, the crop full width.
  - It sits between the strip and her quote.
- **What feeds it:**
  - real Ana notes in `playbook/feedback-log.md` (line 310, the registration headline; line 155, "too crowded and girly", which became the quieter page);
  - the before pages in `v1/` and `v2/` if Sean wants a before and after.
- **Effort:** low to medium. The crops exist; the words need Ana's OK.
- **Risks:**
  - Ana's private messages go on a sales page, so it needs Ana's and Sean's OK.
  - It previews the call sheet's "you direct" idea right before the call sheet.
  - It proves taste and listening more than "they do this for the biggest creators", so the credential line still has to ride under it.

### #3: The end credits

- **The one-line idea:** the filmstrip is a film, so roll its credits. Each job is matched to where the buyer met it.
- **What the skimmer sees first:** centred serif credits on the night sea, the grammar of a production crew. Pros made this.
- **Layout:**
  - Desktop: two columns of credits, about 640 px, centred. The job is on the left in sans ("Offer strategy", "Pages", "Slides", "Emails", "Video", "The live room"). Where you met it is on the right in serif ("the page you signed up on", "Days 1 to 3", "the one that said we're live").
  - It ends on one line in place of names. Placeholder: "Made for Ana by my team. Next, for you."
  - Static, or one slow fill per line as it enters. No auto-scrolling text.
  - Phone: one column of stacked pairs.
- **What feeds it:** the same inventory as #1, in words.
- **Effort:** low.
- **Risks:**
  - Credits without names feel thin, and it's text only (tell, not show). It's the words-only version of #1.
  - "My team" can't repeat per line.
  - Copy-heavy, so it's Quill's call more than mine.

### #4: One big sentence, no container (the cheap fix)

- **The one-line idea:** if nothing visual is built, at least stop it reading as a footnote. Kill the card, the caps label and the pills, and give the credential one sentence at real scale.
- **What the skimmer sees first:** one large serif statement on open night sky, nothing else.
- **Layout:**
  - Move it **after** Ana's quote, so it answers "who are they?".
  - Set the head at h2 scale (about 56 px at 1280, 36 px at 390).
  - Fold the deliverables into one plain sans sentence under it (no pills).
  - Full wrap width, no box.
- **What feeds it:** Sean's words, Quill's line.
- **Effort:** very low, CSS and a reorder.
- **Risks:** it's still a claim with no proof, and two big serif statements back to back break "one dramatic element per view" (ledger §2.8). It's better than now, but it won't make anyone stop.

### #5: The craft at 1:1

- **The one-line idea:** one real piece of their work, cropped hard and blown up past the wrap to full bleed, so the detail and care are visible. For example, the Day 1 title slide's note pile, or the registration page's shutters and headline.
- **What the skimmer sees first:** one huge, beautiful crop. It's a different texture from everything around it.
- **Layout:** full-bleed band about 420 px tall on desktop and 280 px on a phone, `object-position` set on the detail, with the one credential line laid on its darkest area.
- **What feeds it:** `img/slides/title-day1.webp` or `img/bfy/film-reg.webp` at full resolution. Check the source pixels are at least the display width ÷ 2, or it goes soft (V4-98).
- **Effort:** low.
- **Risks:**
  - It proves taste, not experience, and Sean's ask is experience.
  - Never caption the paintings "by hand": they come from the paint engine.
  - A full-bleed image band adds a fifth visual language to a page capped at four.

### #6 (needs Sean's OK, not a default): "Other rooms"

- **The one-line idea:** after the whole roll from #1, a faint second sheet behind it of other creators' real pages, mosaicked to unreadable, so Ana's launch reads as one of many.
- **Why it's flagged:**
  - Sean: "no dont name". A page's design, face or colours identify its client even under a mosaic (V4-263).
  - The number of frames implies a count.
  - It edges toward the agency's portfolio on Ana's page.
- **Only if Sean says so, and with which clients.**

---

## 3. Why #1 beats the others

- It's the only concept that is **proof the reader lived through**. It shows real artefacts at a volume they recognise, so nobody has to take "many creators" on trust. The claim gets credible because the reader just spent three days inside the work.
- It **fixes the redundancy instead of adding to it.** The strip, the block and the quote collapse into one beat: show, then say once, then Ana's reason.
- It turns the pills (service names) into **real instances with plain labels**. That removes four Claude marks at once (the card, the caps label, the pills and the box).
- It needs **no name, no count, no number and no new claim** beyond Sean's own sentence, and it's in Ana's voice.
- It **keeps the team as proof, not headline.** It sits inside the existing section, and Ana's quote still closes it.
- The move itself, a zoom-out from six frames to the whole roll, is the "hmm, why the fuck not?" moment: the reader finds out what they just saw was a small part of it.

#2 is the best second idea and pairs well with #1 (one pair could sit under the sheet), but it waits on Ana. #4 is the fallback if Sean wants something live today.

## 4. Only Sean can supply

1. Confirm every piece on the #1 sheet was made by the team, and who wrote the launch email copy (`unknown`).
2. May Ana say "my team" ran the live room (the Zoom page, the replays)?
3. For #2: may Ana's notes appear on the page, word for word?
4. For #6: yes or no, and which clients, if any.

## 5. Learnings candidates

1. **A proof beat's rank is its type size against its neighbours.** If a credential is set smaller than both the beat above and the beat below, it reads as third priority whatever its styling. Evidence: crew head 38 px between an H2 at 58.9 px and a quote at 39.7 px. Sean: "3rd priority section."
2. **Service names in pills are a menu, not proof.** On a client's page, each deliverable name has to be attached to a real instance the reader has seen. This extends Round 5's candidate 1 (the funnel is the proof) from the pages to the whole launch.
3. **On phones, chips outgrow their copy.** Count the wrapped rows at 320: 8 pills made 7 rows and a 705 px card. Any tag list that wraps to more rows than its paragraph has lines is a must-fix.
