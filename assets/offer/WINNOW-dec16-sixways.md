# Winnow, Dec 16, round 3: /exit-lab/ #inside, the six-ways cards

Sean, verbatim: "make each visual better here through winnow. also add distinction per card".

**Verdict:** not yet. PASS after fixes 1 to 7. Of the six pictures, five are the same kind: a macOS app window with three traffic-light dots. Two of those are the browser-plus-phone combo Sean called "generic as fuck". Two are the exact files the timeline uses two sections lower. One is an empty mock. Ana's face, the reason anyone buys four weeks "with me", is a 60 px tile. The cards are told apart only by their headings. The fix is one different kind of picture per card, plus one small marker system that keeps the six cards a set.

**Judged how:** real Chromium (Playwright) on the live local page at 1440x900 (DPR 1), 1024 and 390x844 (DPR 2). I took element shots of `#inside`, each `li`, `#weeks`, `#everything` and the hero, and cropped at 1:1. Then I injected a working mock of all six proposals plus the marker system into the live page (no file edited) and rendered it at the same three widths. The mock code is in `scratchpad/w6/mock/inject.js` and `inject.css`; the builder can lift it. No horizontal overflow at any width. These are stills only, except card 3's recording, whose frames I pulled at 2, 8, 14, 20 and 28 s. Sean's newest rules were applied: espresso panel, sun as the accent, no blue ground, Manrope 800, real over painted, no desk props, no browser+phone combos, no sunburst or glow, no invented numbers, names or testimonials, and no em dashes in new copy.

Checks run: 1 (real browser), 3 (edges), 6 (template count: the window-with-dots carrier counted 5 of 6 here and 4 of 5 in the timeline), 11 (six marks), 12 (no third-party identity), 14 (numbers traced), 15 (every reuse listed).

Renders: `/tmp/claude-0/s/060562286461/scratchpad/w6/`
- now: `inside-1440.png`, `inside-390.png`, `cards-sheet-1440.png`, `cards-sheet-390.png`, `weeks-1440.png`
- proposal: `mock/m-inside-1440.png`, `m-inside-1024.png`, `m-inside-390.png`, `mock/m-cards-sheet-1440.png`, `m-cards-sheet-390.png`, `m-card1..6-{1440,390}.png`
- candidates: `card4-alts-2x.png` (four Ana photos at 2x figure size), `of-frames.png` (the Offer Flow recording)

---

## 0. The whole, before the cards

| card | picture now | kind | also used on the page | read at 1:1 |
|---|---|---|---|---|
| 1 Finding Your Buyer | `wk9-1.webp`, "Inbox · Back to Work" | app window with dots | **timeline week 2** (same file) | text about 6 px at 1440 (760 px art shown at 326) |
| 2 Your Offer and Price | `wk9-3.webp`, the Back to Work sales page top | browser window with dots | the timeline's other wk9 screens are the same family | headline readable; no price, no decision visible |
| 3 AI Tools | `.xr-six-tool` mini mock | window with dots, inside a cream tile | the `#example` tool shows the same Opening Paragraph Check, big | half the box is empty cream; the 1:1 tool card on cream reads as a placeholder |
| 4 Four Live Reviews | `band-02.webp`, Zoom with a shared page | window with dots | hero: Ana in a call window | Ana's face is about 60x50 px; pen notes about 6 px |
| 5 Coach and 30 Tasks | `band-03.webp`, browser + phone | **browser+phone combo** | timeline week 1 `band-01` is the same combo | chat about 5 px at 1440, about 4 css px at 390 |
| 6 Launch and Follow-Up | `wk9-4.webp`, email + phone lock screen | **browser+phone combo** | **timeline week 4** (same file) | "Sent" tile and notification cut by the frame |

Every reuse on the page (Sean asked to check all of them):
- `wk9-1.webp`: card 1 and timeline week 2.
- `wk9-4.webp`: card 6 and timeline week 4.
- The **inbox** idea appears twice: card 1 and timeline week 2.
- The **phone lock screen** appears three times: card 6, timeline week 1 (`band-01`, 7:42) and timeline week 4 (8:14).
- The **browser+phone** pairing appears three times: cards 5 and 6, and timeline week 1.
- **Ana on a call** appears twice: the hero's call window (ana-studio) and card 4.
- The **Opening Paragraph Check** appears three times: card 3, `#example`, and the gift 2 launch card idea.

Six marks, counted on the current section:
1. a tracked-caps label: the "NEW" pill, `letter-spacing:.12em; uppercase`;
2. numbered labels: none in the cards (the timeline has 1 to 5, which is a real sequence and stays);
3. no serif italic anywhere (the H3s are Manrope since today);
4. bars: none;
5. rounded light cards on the dark panel: six, which is the section's shell and is accepted as the set;
6. connectors: none.

Also: the AI card has a static yellow glow (`.xr-six li.new` box-shadow 50px sun). That is on the CRAFT list ("gradient glows laid over things; static glows").

**The rule for this round:** the timeline (`#weeks`) owns "the example seller's screens in a window": Back to Work's inbox, checkout and launch email, one per week. Six ways must not use a single one of those files or carriers again. Each card gets a different kind of picture, and each picture is chosen for what its heading promises a cold reader.

---

## 1. The six proposals (one kind each)

All sizes are for the current figure box: 326x210 at 1440 (`.xr-six figure`, radius 16), 296x200 at 390. Every one is built in HTML/CSS or from an existing file. Nothing needs Gemini.

### Card 1, Finding Your Buyer: **a comment thread, cropped from the post (product UI with no window chrome)**

- **What it shows:** the bottom of a Substack post's comments. The header row reads "Comments" (Manrope 800, 15px) with the publication name "Back to Work" right-aligned (12px grey). Under it, three comments from three readers (the names already used in the example world: Sam, Lena, Priya). Each asks the same question:
  - "How do I explain the gap on my CV?"
  - "What do I write for the gap on my CV?"
  - "Any tips for the gap on my CV?"
- The repeated phrase in each gets the page's sun highlighter: full letter height, flat ends.
- **Why this picture:** the heading and body say "a reader who keeps asking you for help counts… we use their real questions." The picture makes "keeps asking" literal and countable: three people, one question. That is the section H2's "Answering Questions for Free" in one look. It also replaces the inbox (week 2 owns it).
- **Build:** `figure.xr-six-fig--sub`
  - `background:#fff; padding:11px 16px 0; text-align:left`
  - each comment: `grid-template-columns:24px 1fr; gap:9px; padding:7px 0; border-bottom:1px solid #f0f0f0`
  - avatar: a 24 px circle with an initial, muted fills `#7A8F6A`, `#B9785A`, `#6C7FA8`
  - name: 13px 800, then the age "2d / 4d / 1w" in 600 grey
  - text: Manrope 500, 13px/1.35
  - mark: `background:linear-gradient(transparent 8%,#FFE065 8%,#FFE065 92%,transparent 92%)`
  - No window bar, no dots.
- **390:** at a figure height of 200, the third comment's text is cut by the bottom edge (`m-card1-390.png`), which breaks the edge rule. Set the figure to `height:216px` at ≤640 for this card, or drop the "Back to Work" header row there.
- **Truth:** illustrative. Every name and line belongs to the page's own example business, and none is a testimonial. The caption below says "Example".
- **Better, if Sean can supply it:** a real screenshot of Ana's own Substack comments or DMs, with readers asking her the same thing (sourcing ladder step 1). Mosaic the names, and swap it in.

### Card 2, Your Offer and Price: **the offer on one printed sheet, edited in Ana's pink pen (a made paper object)**

- **What it shows:**
  - a cream sheet, 300x212, rotated -2deg (the only tilted thing in the section; tilt only physical things), sitting straight on the dark card with a real drop shadow and no frame or mat;
  - on it, "The Return" in Instrument Serif 23px, and "Your first paid role after a career break." (12px);
  - four ticked lines: "Your CV rewritten for the role you want", "Ten applications, sent with feedback", "~~Weekly group call~~", "~~Private community~~";
  - a price row, "$149" in Manrope 800 20px with the sun highlighter, then "six weeks, one payment";
  - in pink pen (the page's `--hand`, Nothing You Could Do, #D6336C, 17px), "leave out" beside the two struck lines and "keep" beside the price.
- **Why this picture:** the body names three decisions: "what they get, what it costs and what you leave out." This is the only picture that shows all three, and the cut is the part a cold reader remembers. It moves the pen-notes idea out of band-02, where it sat 6 px tall, to a size you can read.
- **Build:** `figure.xr-six-fig--paper{background:none;box-shadow:none;overflow:visible}`
  - `.sh{position:absolute;left:50%;top:0;width:300px;height:212px;transform:translateX(-50%) rotate(-2deg);background:#FFFCF4;border-radius:3px;padding:13px 16px;box-shadow:0 1px 0 rgba(0,0,0,.08),0 22px 34px -14px rgba(0,0,0,.7);text-align:left;color:#2B1F12}`
  - strike: `span:after{content:"";position:absolute;left:-2px;right:-3px;top:52%;height:2px;background:#D6336C;transform:rotate(-1.5deg)}`
  - The list items need a full reset of the `.xr-six li` card styles (`display:flex; flex-direction:row; padding:2px 0; background:none; border:0; text-align:left`). My first mock forgot this and every line became a centred card.
- **390:** a 250 px sheet. Every line stays on one line at 12.5px (`m-card2-390.png`).
- **Truth:** every word except the two struck lines comes from approved art (band-02 and band-03, wk9-2). The two struck lines are illustrative cuts for the example offer. "$149" is the example's own price, already on the page in the timeline's checkout.
- **Risk to name:** the pen font is a handwriting font (ledger §2.3). It stays because these are Ana's edits, doing a job, the same pen Sean approved in band-02. Never add a pen mark that doesn't edit something.

### Card 3, AI Tools: **Ana's own AI tool, playing (a real screen recording)**

- **What it shows:** `img/offerflow/of-demo.mp4`, Ana's real Offer Flow screen recording (Sean, Nov 14: "use the gif from Ana's Offer Flow page"). It plays inside the approved "Ana's Offer Flow" window bar from /confirmed/: three dots, the title, and the black "✦ AI" pill.
  - The video is enlarged and cropped to the centre, so the first 25 s read at card size: "Turn your Expertise into a high-value Product That SELLZ." (about 15 px on screen) and a sentence typed into the box, then "Generate".
  - Then the result arrives: the core product card with its price.
  - The recording's own Loom face bubble and controls fall outside the crop.
- **Why this picture:** the card promises "turn the advice you keep giving into a tool." The strongest proof is a tool Ana made from her own advice, doing its job on screen. It is real (sourcing ladder step 1), it moves, and it ends the third copy of the Opening Paragraph Check, which stays the `#example` section's job. This is the one window left in the section, and it earns it: the window is the real app.
- **Build:**
  - `figure.xr-six-fig--of{background:#FFFDF9}`
  - the bar: 30 px tall, copy `.ofa2-bar`, `.ofa2-ai` from `assets/conf-reg.css` lines 648 to 651, minus the `body.regc` prefix
  - `.v{position:absolute;top:30px;left:0;right:0;bottom:0;overflow:hidden}`
  - `video.ofv{position:absolute;width:540px;max-width:none;left:50%;top:-6px;transform:translateX(-50%)}`; at ≤640, `width:500px`
  - Markup: `<video class="ofv" muted loop playsinline preload="none" width="800" height="388" poster="../img/offerflow/of-demo.jpg" data-src="../img/offerflow/of-demo.mp4">`
  - Add `<script src="../assets/ofv.js" defer></script>` to /exit-lab/. It is not loaded there now. It loads the 0.9 MB file only when near, pauses off screen, and keeps the still under reduced motion.
- **Source pixels:** 800 px source shown at 540: fine at DPR 1 and 2.
- **Truth:**
  - The recording's on-screen text and numbers are the tool's own output ($297, "70K+ creators" on its button), shown as recorded. Nothing is added.
  - Don't claim the face in the recording's Loom bubble is Ana's (`unknown`). The crop removes it anyway.
  - The caption says whose tool it is, so the card doesn't read as "you get Offer Flow".
- Kill the static glow and the yellow border on `li.new` (see §2).

### Card 4, Four Live Reviews With Me: **Ana, live on Zoom (a real photo)**

- **What it shows:** `img/real/ana-zoom-live.webp`, a real frame of Ana on a live Zoom call (Thea, Dec 10). The frame fills the figure: `object-fit:cover; object-position:50% 30%`. She is smiling straight at the lens, with copper hair and her room behind her. The only addition is Zoom's own name label, bottom-left: "Ana Calin", Roboto 500 13px, white on `rgba(0,0,0,.55)`, padding `4px 8px 5px`. That is the label Zoom draws, and it is visible in the sibling frames `ana-zoom-day2` and `day3`.
- **Why this picture:** a cold reader buys the calls for her. The current picture makes her a 60 px tile beside a page. Here her face is the whole picture, at the size of the hero's portrait but in a real call frame, not the hero's built window. It is the only photo in the six, and the only face.
- **Pick of four** (`card4-alts-2x.png`):
  - `zoom-live`: smiling, eyes to the lens. **The pick.**
  - `zoom-day2`: mid-word with a mic at her chin, the least flattering.
  - `zoom-day3`: thumbs up, with Zoom's label. **The alternative.**
  - `ana-live-call-edit`: a Gemini edit, and a different look (hair up). Not for a "real call" claim.
  - Crop at 2x checked: no edge touches her head or face.
- **Source pixels:** 640 px for 326 px at DPR 1 and 592 device px at 390: just enough. It is a soft webcam frame, which is honest for a call.
- **Countable four:** the heading already says "Four". Don't add 1-2-3-4 markers (a numbered-label mark, and it rhymes with the timeline spine). If Sean wants it counted, the earlier round's "Live review call 2 of 4" bar copy is still waiting for his OK.

### Card 5, Ana AI Coach and 30 Daily Tasks: **one phone, alone, the screen as the light (a device cut-out)**

- **What it shows:**
  - one iPhone, 226x380, rising from the bottom of the figure with no frame or ground behind it, so the lit screen is the brightest thing on the dark card;
  - its bottom fades into the card through `mask:linear-gradient(#000 82%,transparent)`, a crop, not a glow;
  - on screen: the status bar (10:02), the Dynamic Island, the coach header (the sunflower avatar from 03-coach and "Ana AI Coach ›"), one grey system line "Day 18 of 30 · Launch emails", then the approved chat from 03-coach/band-03 at 12.5px: the yellow "Is this clear? 'I help mothers back from a career break get hired again.'" and the grey "Nearly. Say what they get." The fade starts on the second reply.
- **Why this picture:**
  - It is one device, never the combo Sean called generic.
  - "Day 18 of 30" makes the 30 tasks countable in the place they're used, and "what to work on tomorrow" is answered by a coach reply at 10 pm.
  - At 390 the chat is readable for the first time (about 12 css px against about 4 today).
- **Build:** `figure.xr-six-fig--ph{background:none;box-shadow:none;mask:linear-gradient(#000 82%,transparent)}`
  - `.ph{position:absolute;left:50%;top:-2px;width:226px;height:380px;transform:translateX(-50%);border-radius:34px;background:#1b1b1d;padding:7px;box-shadow:inset 0 0 0 1.5px #5a5a5e,0 0 0 1px rgba(255,255,255,.18)}`
  - screen `border-radius:28px;background:#fff`
  - bubbles: `max-width:78%; border-radius:14px; padding:5px 9px`; mine `#FFD400`, theirs `#E9E9EB`
  - Use the real coach avatar (the sunflower `#sf` symbol on sun), not the flask: my mock used the favicon by mistake.
  - The status-bar glyphs in my mock are dots. Use real SF-style signal, wifi and battery SVGs (the ones in band-03's phone).
- **Truth:** "Day 18 · Launch emails" is already in approved band-03; "of 30" is the page's own 30 tasks.
- **Not chosen:** `03-coach-s.webp` (the phone beside the blue box). In the hero that box is labelled "Bonus Vault", so in this card it would say "the tasks are in the Vault".

### Card 6, Launch and Follow-Up: **the follow-up list in Google Sheets (a spreadsheet, real product UI)**

- **What it shows:** a crop of a Google Sheet. The title bar holds the green Sheets icon and the doc name "The Return · launch follow-up (example)". The label lives in the product's own title, so there is no extra tag. Under it:
  - the column letters A to D and row numbers 1 to 6 in Sheets grey (#F8F9FA, #5f6368, 1px #e1e1e1 grid);
  - header row: Who / Sent / Replied / What they asked;
  - five rows (Sam, Lena, Priya, Dana, Jo), with real Sheets checkboxes: blue #1A73E8 ticked, grey outline when not;
  - in column D, the questions people sent back: "Is it live or recorded?", "Can I start in March?", "Live, or videos?", (Dana: blank), "Yes. Where do I pay?";
  - the two rows asking the same thing get Sheets' own pale-yellow cell fill (#FFF2B3).
- **Why this picture:**
  - The body says "send it to real people and read what comes back, so you know what to explain better." The sheet shows the send (ticks), the replies, and the pattern to explain better (two yellow rows asking "live?"). One reply says yes.
  - It is the only grid of data in the section, nothing like the timeline's week-4 email.
  - The list rhymes with the guarantee's "send your sales email to at least 10 real people".
- **Build:** `figure.xr-six-fig--gs{background:#fff;text-align:left;font-family:'Roboto'}`. Roboto is already in `assets/fonts/g/roboto-normal-b7627e.woff2`: add an `@font-face` (the medium's own font inside a real product rebuild).
  - Title bar `height:34px;background:#F9FBFD`, the icon as inline SVG (in the mock), name 13px.
  - `table{table-layout:fixed;font:400 12px/1 Roboto}`, cols `22 / 58 / 40 / 56 / auto`, rows 24px.
  - Checkbox: a 12 px square with an `:after` tick.
- **390:** column D clips "Is it live or recorded?" at the right edge (`m-card6-390.png`). At ≤640 set the table to 11.5px and column A to 50px.
- **Truth:** names and replies are the example world's (wk9-1, wk9-4). No counts, totals or money appear.
- **Caption fix:** my mock caption says "ten real people" but shows five rows. Use "Example: who you sent it to, and what they asked".

---

## 2. Distinction per card, without breaking the set

What stays shared (the unity):
- the card shell;
- the figure box size;
- the label row on top;
- the sun H3;
- the 16px body;
- one caption line style.

What differs (the distinction):

1. **The kind of picture and its silhouette** (the big one). Two full-bleed rectangles (the comments, the sheet); one real window (Offer Flow); one full-bleed photo (Ana); two cut-outs straight on the dark card, with no white box behind them (the tilted paper, the phone). A cold reader tells the six apart before reading a word.
2. **An icon chip per card, in the page's own chip.** The `.ki` chip already used in every eyebrow and badge (sun circle, 1.5px espresso ring, espresso stroke icon), 28 px with a 15 px icon, before the label text in `.xr-six-n` (`display:flex; align-items:center; justify-content:center; gap:9px`). One icon per card:
   - Finding Your Buyer: a speech bubble with a question mark (lucide `message-circle-question`);
   - Your Offer and Price: a price tag (`tag`);
   - AI Tools: the sparkle already in the `.ofa2-ai` pill;
   - Four Live Reviews: a video camera (`video`);
   - Ana AI Coach and 30 Daily Tasks: a ticked list (`list-checks`);
   - Launch and Follow-Up: a paper plane (`send`).
   SVG paths are in `mock/inject.js`, `ic`.
3. **One caption line under each picture that says what kind of picture it is.** Manrope 600, 13px, `rgba(255,255,255,.58)`, sentence case, `margin:-12px 0 16px`. Proposed text, **new copy, so it needs Sean's OK**:
   - "Example: the same question, three times";
   - "Example: one offer, one price, two things cut";
   - "Ana's own AI tool, a real screen recording";
   - "Ana, live on Zoom";
   - "Example: day 18 of your 30 tasks";
   - "Example: who you sent it to, and what they asked".

   This also settles the truth line for illustrations (Fladlien 2.2). The fallback if he wants less copy: the single word "Example" or "Real".
4. **The AI card's own signal:** keep the pink "New" pill, but in sentence case without tracking (`letter-spacing:0; text-transform:none; font:800 12px/1`). Remove the static glow and the yellow border: `.xr-six li.new{border-color:rgba(255,255,255,.12); box-shadow:none}`. The live recording is now what makes it stand out.

**Not proposed, and why:**
- Index numbers 1 to 6: a numbered-label mark, they collide with the timeline's 1 to 5 spine right below, and the six ways are not steps in order.
- A different accent colour per card: sun, blue, pink, kraft and cream across six cards reads as random, and blue grounds are rejected.
- Different card grounds: kraft and yellow fields were rejected today.

---

## 3. Fixes, ranked by impact

1. **Card 3 → Ana's Offer Flow recording.** The weakest picture becomes the only moving, real one. Remove the glow (§2.4). Load `ofv.js`.
2. **Card 6 → the Google Sheet.** Ends the duplicate of timeline week 4 and one browser+phone combo.
3. **Card 1 → the comment thread.** Ends the duplicate of timeline week 2, and makes "keeps asking" visible.
4. **Card 4 → Ana's real Zoom frame, full bleed.** Her face goes from 60 px to the whole picture.
5. **Card 5 → one phone, Coach chat, "Day 18 of 30".** Ends the last browser+phone combo; the chat becomes readable on phones.
6. **Card 2 → the edited offer sheet.** Shows the price and the cut, not a page header.
7. **The marker system (§2):** icon chips, caption lines (after Sean OKs the copy), the "New" pill in sentence case.

Consequences to handle with them:
- Retire `wk9-3.webp`, `band-02.webp` and `band-03.webp` from this section; check whether anything else still loads them.
- `wk9-1` and `wk9-4` stay in the timeline only.
- Equal figure heights keep the H3s aligned across each row. Card 1 is the only one that needs 216 px at ≤640. If you raise it, raise all six there.

## 4. Found while judging (outside the six pictures)

- **The timeline has two phone lock screens** (week 1 `band-01` at 7:42, week 4 `wk9-4` at 8:14) and three windows with dots. The same sameness fault one section down. Not in Sean's ask; flag only.
- **Everything recap, "New: AI Tools":** its thumbnail `shot-aitools.webp` is HeySevo's "The AI Coach (Pro)" tile. A reader can take it as "the AI tools are HeySevo's Pro coach". After fix 1, a crop of the Offer Flow still (`of-demo.jpg`) is the honest thumbnail there.
- The sticky header bar covers part of any element screenshot. Hide `.hx` and `.pbar` when rendering for review (the mock does).

## 5. Only Sean (or Ana) can supply

- OK on the six caption lines (§2.3), or the one-word fallback.
- A real screenshot of Ana's own Substack comments or DMs where readers ask her the same thing. It would replace card 1's rebuild.
- Confirmation that Ana's Offer Flow may be shown on the Lab page as "Ana's own AI tool" (it is on the registration and confirmation pages already).
- Whether the person in the Offer Flow recording's Loom bubble is Ana (`unknown`; the crop removes it either way).

## Learnings candidates

1. **"Add distinction" is a silhouette problem before it is a colour problem.** Five of six pictures were the same carrier (a window with dots). Changing the kind of picture (photo, cut-out object, real recording, spreadsheet, comment crop, device) separated the cards with no accent colours, numbers or new grounds. Evidence: `cards-sheet-1440.png` against `mock/m-cards-sheet-1440.png`.
2. **Check reuse by idea, not only by file.** File reuse found two duplicates (wk9-1, wk9-4). Idea reuse found more: three lock screens, three browser+phone pairs, three copies of the Opening Paragraph Check, two calls. Run both greps (the `src` list and a carrier count) on every section asked about and the next two.
3. **An image of a UI scaled into a card loses its text. Re-lay it in HTML at card size.** wk9 and band art drawn at 760 to 1600 px and shown at 326 put the words at 4 to 6 px. At card size, rebuilt live text holds 12 to 13 px at 1440 and 390. Size floors apply inside pictures too.
