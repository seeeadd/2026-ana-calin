# Ana's Built For You video as "a call from Ana": Winnow's plan (2026-12-09)

Winnow (Lumi bench for the edit, CRAFT_METHOD for the page). Round 1 of a new piece: a plan, nothing built, nothing rendered.

Read for this round: Sean's direction (newest last, including his ruling "dont cut those lines"), `video-editing.md` (playbook repo),
`playbook/HANDOFF-video-chat.md`, `tools/film/VIDEO-KIT.md`, `playbook/HANDOFF-pages-chat.md` §4 and §7, `clients/ana-calin.md`
(Built For You terms), the newest `feedback-log.md` lines, `assets/wistia-vsl.js`, the page and `bfy.css`, ledger parts 1 to 3.

Evidence I made (scratchpad, not in git): contact sheet every 2 s `anavid/cs/sheet.jpg`; face strips `anavid/cs/strip-9.jpg`,
`strip-110.jpg`, `faces-26-110.jpg`; a second transcript read (faster-whisper small.en, prompted with "Ana", "kits") `anavid/stt2.txt`;
a pause and loudness scan of `raw.wav`; the live hero rendered locally at 1280 and on iPhone 13 (`anavid/hero-1280.png`, `hero-390.png`)
and the page's group-call figure (`anavid/callfig-1280.png`).

Checks run this round: 8 (cut proxies: a pause scan over 0.3 s from two transcript reads plus a 0.1 s RMS profile across every pause;
the 5 ms edge scan waits for the cleaned audio), 9 (one lighting phase, stills), 14 (every claim on the page traced against her words),
15 (every page instance of each mismatch listed). Stills only: nothing to watch at speed yet.

---

## 1. Page changes to match Ana (Sean, Dec 9: "dont cut those lines")

**Sean's ruling: the video keeps every line where Ana describes the offer. The page changes to match her.** Times are in the raw file
(m:ss). Both transcript reads agree on every line below unless marked "ear".

| # | raw time | Ana says | the page says now | page change (every instance) |
|---|---|---|---|---|
| 1 | 1:35.6 to 1:42.5 | "We are going to work together for **three months**. I cannot commit to more because it will be a lot of done for you done there." | **Six months, February to July**, in 11 places on the page, plus 2 scripts | The biggest one. Sean decides which three months (Jan to Mar, counting the Lab, or Feb to Apr after it). Every instance: meta description (line 8, "six months with me"); hero lead (59, "until July"); receipt row (65, "6 months with me"); side by side (223, "Me until July"); the band (241, "six months, February to July"; 254 to 255, six month dots and the aria label "Six monthly calls"; 259, "Stay till July, Ana"; the call figure's month ticker, `assets/bfy.js` line 80 and the month tiles in `assets/bfy-v2.js`); the $997 anchor (276, "plus six months with me"); order list (286, "With me, February to July"); fit list (313, "from February to July too"; 322, "You won't use the six months"). Outside the page: the Built For You purchase email (`tools/emails/confirm/EMAILS.md` lines 30 and 143, and `headers.html`), which copies the order card. Note: Ana AI Coach is also "3 months" (lines 221, 289); her "three months" may come from there, so ask, don't assume. |
| 2 | 1:05.7 to 1:31.2 | "I am going to have them implemented for you. **I** am going to create your sales page. **I** am going to create your conversion emails ... welcome pages ... I'm going to make everything done for you." | Line 120: "**What I can't do is build it for you.** There's one of me, and I work about two hours a day." Line 121: "So for 10 people, I'm having it done for you, by the people who built every page you just came through." | A direct contradiction: she says "I'll create it", the page has her say "I can't build it". Lines 120 and 121 need Sean's rewrite. The H1 "My team builds your launch" can stay (her team is hers to speak for). |
| 3 | 1:24.7 to 1:28.5 | "I'm going to create also **the setup for your courses** for you." | Not on the page | Add course setup to every "built for you" list: hero lead (59), call sheet done-for-you lane (155 to 158), side by side rows (216 to 223), order list (285), FAQ "What's left for me to do?". Sean confirms what "setup for your courses" covers (the course platform? delivery pages?). |
| 4 | 0:48.6 to 0:50.1 | "**the domain setup**" | Not on the page | Same lists as #3. |
| 5 | 0:54.7 to 0:59.9 | "all **the meetings that you want to schedule** also done properly for you" | Not on the page | Same lists as #3. Sean defines it (a booking page? calendar links in the emails?). |
| 6 | 0:47.2 to 0:48.6, 1:22.8 to 1:24.7 | "**The welcome page** setup", "your **welcome pages**" | "thank-you page" (59, 157, 218, 285; email line 30) | Probably the same page under another name (Ana's own post-purchase page is `/welcome/`). Rename to her word, or "thank-you and welcome pages", once Sean confirms they are one thing. |
| 7 | 0:50.3 to 0:54.1 | "all the sales emails **and messages done properly**" | "your sales emails **drafted**" | "Drafted" undersells her "done properly"; "messages" (DMs? WhatsApp?) are not on the page. Sean says what "messages" are and whether "drafted" becomes "written". |
| 8 | 1:45.1 to 1:49.0 | "you'll have **much more private access** to me during this time" | "Messages between calls, answered when I can"; a private group "if you want it" | Compatible. Optional: the page could borrow "private access" for the messages line. |
| 9 | 0:08.0 to 0:14.6 | "start from zero and get to **your first 10K month**, your first sales in no time" | No income outcome anywhere | No page change recommended. This is about the Lab, not Built For You, and the Dec 9 rule for this upsell is "certainty about the work, never about results" (feedback log). Kept in the video on Sean's word; the page should not echo it. Flag for Sean and Ana: an income line on a paid upsell is a results claim. |
| 10 | 1:49.4 to 1:58.8 | "you are going to walk out with **a full business that is actually already live** and that you can start delivering on right away" | Week 4 "Launch. Read your numbers with me on the last call." | No page change needed for "live" (the pages go live in Week 4). Same flag as #9 for "a full business". |
| 11 | 0:14.8 to 0:18.5 (ear) | "So by February, you will be all up and ... " (both reads: "down deep"; probably "up and running") | Lab ends Feb 1 | Consistent. The caption needs Sean's ear on the last words. |
| 12 | 0:34.1 to 0:36.5 | "all the **kits**, all the prompts, all the tools" ("kids" in the first read; the second hears "kits") | Exit Plan launch kit, Ana AI Coach | Consistent. Caption "kits". |

Consistent and needing nothing: "only for 10 people" (1:33.7, page: 10 places); "meet monthly for checkups" (1:42.6, page: a call
a month; her "checkups" is compatible with the page's group call); "a full done for you service" (1:00.3). The page says nothing about
refunds (Sean's Dec 9 rule: no refunds, say nothing) and neither does the video, so there is nothing to reconcile there. The page's
$3,000, checkout, AI Coach and launch kit are not in the video; that is not a conflict.

---

## 2. The edit plan (light edit, nothing on the video but her and her words)

### What the raw file is

- 576x1024, 31.6 fps, 2:00.08, WhatsApp-compressed. One take, handheld, one lighting phase (warm orange wall, Christmas tree, yellow
  flowers at left). Audio is quiet: **-28.1 LUFS integrated**, noise floor about -60 dB in the head and tail.
- Framing: her face fills the top half (eyes about 29% down), **her hair touches the top edge in every frame**, her black V-neck top
  fills the lower half, and her hands gesture through 50% to 90% almost all the time.

### Cuts: dead air, false starts and repeats only (Sean's ruling)

No offer line is cut. Two transcript reads found **no false starts and no repeated takes**: it is one clean run. The garbled phrases are
her words and stay ("set it all this up", "a lot of done for you done there"). What comes out is air:

| raw gap | now | trim to | note |
|---|---|---|---|
| 0:00.00 to 0:00.76 | 0.76 s silence | start at 0:00.40 | a short breath of room before "All right" |
| 0:22.12 to 0:22.60 | 0.48 | 0.22 | before "but how do I set it all this up?" |
| 0:24.98 to 0:25.38 | 0.40 | 0.25 | before "So this is for you." (keep a beat) |
| 0:33.66 to 0:34.14 | 0.48 | 0.22 | |
| 0:46.34 to 0:47.18 | 0.84 | 0.30 | a thought break before the list |
| 0:48.56 to 0:48.98 | 0.42 | 0.22 | |
| 0:54.12 to 0:54.72 | 0.60 | 0.25 | |
| 0:59.86 to 1:00.34 | 0.48 | 0.25 | |
| 1:09.08 to 1:09.60 | 0.52 | 0.22 | second read only; check by ear |
| 1:19.92 to 1:20.36 | 0.44 | 0.22 | |
| 1:31.22 to 1:32.24 | 1.02 | 0.35 | a thought break before "So get on it." |
| 1:37.86 to 1:38.28 | 0.42 | 0.22 | |
| 1:48.98 to 1:49.38 | 0.40 | 0.25 | |
| 1:58.82 to end | 1.26 | hold 1.0 s, audio out over 0.3 s | let her finish; her last frame holds |

- **Do not trim 0:16.16 to 0:16.62.** The transcripts call it a gap, but the RMS profile shows voice there (-24 to -28 dB): a word
  neither read placed. Sean's ear on 0:14.8 to 0:18.5 (row 11 above).
- Keep natural breaths; cut on the thought, never inside a word. Every edge gets the 5 ms edge scan on the cleaned voice, and every
  in-point that starts on a consonant is heard (ledger 3 §2c.53). These numbers are from transcript timings and RMS, not yet test-heard.
- Result: about 4.3 s of air out, about **1:54 at 1x, about 1:44 at 1.1x**.

### Speed

**1.1x**, voice pitch kept, picture with it. That is Ana's current speed (the confirmation video: 1.2x "was too fast"). Her pace in this
recording is calm (about 2.5 words a second), so 1.1x reads as natural.

### Captions (her rules, `video-editing.md` §4)

- Her words from the first word, verbatim: "Ana" (not "Hannah"), "kits", "10K", "10 people". One short thought at a time, two lines
  at most, each word inking in as she says it.
- Look: Manrope 800, ink with the thick cream sticker outline and soft glow, no paper. Key words a step larger. Soft yellow highlight
  on key phrases. Pink on one word in the whole video: **"10"** in "It's only for 10 people."
- **Emphasis budget** (template count, check 6): one caption template, one highlight template, about one highlight per 12 s, so about
  8 in the video, for example "fully done for you" (first time only), "sales page", "the domain setup", "welcome pages", "the setup for
  your courses", "10 people" (its own caption), "three months", "already live". "Done for you" is said 9 times; highlight it once.
- **Placement: on her, under her chin, on her black top.** Caption block centred, its first line's centre at about 60% of the frame
  height; a second line grows down to no lower than 72%, so it stays clear of Wistia's control bar and the phone's home bar. Never over
  her mouth (her chin sits at about 48 to 52%). Her hands cross that band constantly; the caption sits on top of them, which is fine.
- **Size:** the window shows her at about 330 to 370 css px wide on both phone and desktop (see "shape"), so one size works for both:
  about 52 to 56 px type on a 720-wide render, 16 to 20 characters a line. Measure one line in the export renderer with Manrope loaded
  from the file (check 1).
- Example chunks (verbatim): "All right, / I know what you're thinking." / "Ana, but how do I / set it all this up?" / "So this is for you."
  "set it all this up" stays as she says it unless Sean allows one word dropped in the caption (section 4).

### Sound

- Sean runs Adobe Podcast Enhance twice (V2 base, V1 for swapped words; diff the transcripts of original and V2 against the captions;
  her accent trips speech-to-text, so only words that differ from her original count). Sean's ears decide.
- Level to about **-16 LUFS integrated** (her confirmation video is -16.5), true peak -1 dBTP. The trimmed gaps get 30 ms crossfades
  of her own room tone, never digital silence.
- Start: there is no music to fade, and her first word comes 0.36 s after the new start, so a 2 s fade would swallow "All right".
  Fade the room in over those 0.36 s and level "All right" so it is not a jump (the intent of the 2 s rule). Sean listens to the first
  3 seconds.
- **No music, no effects, no sea.** It is a call. (Her rule puts music at the opening and close of a produced video; a call has none.)

### The opening frame

Her, speaking, with "All right, I know what you're thinking." inking in from the first word. No logo, no title, no "connecting" frame
(the page does the call, not the video).

### The still (what the page shows before Answer)

- Chosen from frames, never the first. **Pick: raw 1:55.0 to 1:55.5** (soft smile, eyes open, mouth nearly closed; about 1:40 in the
  1.1x output). Runner-up: raw 1:29.5 to 1:31.0 (a smile on "everything done for you"). Make a 0.25 s strip around each from the final
  file and look before choosing.
- **Cut it from the edit without captions** (the kit renders her layer apart from captions). A still with a half-inked caption reads as
  a paused video, not a caller.
- Ana cares how she looks in it ("stop the frame on a scene in which I don't look this drunk"): show her the still before it goes live.

### Shape: one 9:16 edit for both screens

- The call is portrait on every screen (section 3), and the window shows her at about the same width on a phone and a laptop, so
  **one 9:16 render serves both**. Upload once; pass the same Wistia id as `desktop` and `phone`. This keeps her rule "match the page
  window": the page window is 9:16 here.
- Render 720x1280 (the phone web size): a 1.25x Lanczos upscale from 576x1024 with a light unsharp mask. No AI upscaling, no skin
  smoothing, no recolour of hair, lips or clothes. H.264, `+faststart`, about 15 to 20 MB.
- **No crop, no zoom.** Her hair already touches the top in every frame; any push-in cuts more of her head (check 3). It cannot be
  fixed without inventing pixels, so the page frames it: the call's name and status sit outside the video, above it, so the crop
  reads as a normal selfie call.
- Grade: one lighting phase. At most one gentle, even correction; compare skin at 0:10, 1:00 and 1:50 (check 9).

### What not to add

No graphics, stickers, section titles, page pieces, the sunflower character, zooms or punch-ins, transitions, end card, progress bar,
logo, dates, music or effects, and **no call interface burned into the video** (Sean: "design on page (not on video)"). No AI frame
fill. The sunflower is a deliberate break from her kit videos' "on screen the whole time" rule: this is a call, not a produced video
(section 4 asks Sean to confirm).

### Local preview (Sean: "use local host for edit preview")

Headless Chromium cannot play Wistia's H.264, and the edit is not on Wistia yet. Build the preview as a page in
`tools/offer-art/bfy/` that loads the local mp4 (in the git-ignored `assets/video/`) into the same call design with a plain `<video>`,
served on localhost. Sean watches the edit and the call together there before anything is uploaded.

---

## 3. "A call from Ana" on the page: concepts, ranked

What the page is now (rendered): a night sea, the moon top right, the H1 "You make the offer. *My team builds your launch.*" and the
lead on the left, the receipt card on the right (desktop). On a phone: the paid bar, the header, the H1, the lead, then the receipt
starting about 570 px down. The page also already has a call object: the monthly group call figure in the "After the Lab" band (a dark
window, "Built For You · group call", Ana's tile, a yellow "you" tile in her handwriting).

Constraints for all of them: generic, in her system (night, cream `#FFF8EE`, sunflower `#FFD400`, Greek blue `#1B63A9`, pink small,
Instrument Serif + Manrope, her sunflower seal); not FaceTime or any real app (no green and red round buttons, no slide-to-answer, no
app names, no system fonts); never a ring sound, never vibration; clearly part of the page; never an empty or letterboxed frame (the
still shows at once); reduced motion holds still.

### 1. PICK: "Ana is calling": her phone, ringing on the night sea

The opt-in page's approved phone frame (Sean: "make it big similar to the opt in page"), on every screen, holding her still, with the
call drawn by the page around it.

- **A skimmer sees first:** Ana's smiling face in a phone, her name in big serif above it, a yellow Answer button under it.
- **Above the phone (page, not video):** her small sunflower seal, "Ana Calin" in Instrument Serif (about 34 px phone, 40 px desktop,
  cream), and one status line in Manrope (copy options for Sean, section 4: "is calling about your launch" / "a call for the 10" /
  "before you go"), then the honest detail: "recorded for you · 1:44" (the real length, read from the file).
- **Under the phone:** two round buttons with labels under them, 64 px on phones, the page's own glyphs:
  - **Answer:** sunflower yellow, an ink handset glyph, label "Answer, with sound". It starts her from the top with sound (the player's
    first press). Tapping her face does the same.
  - **Read it instead:** a cream outline ring with a lines glyph, label "Read it instead". It scrolls to the written offer (below).
  - Not "Decline": next to a $3,000 offer it primes the No, and it reads rude to Ana.
- **It rings, and then rests:** a soft sunflower ring breathes out from Answer three times, then rests 6 s, and repeats while the phone
  is in view; the phone itself never shakes. Reduced motion: no ring, the status reads "is calling" in static type.
- **On the call:** the status line becomes "On the call with Ana · 0:42" (real player time) and the two buttons become "Watch full
  screen" (the player's existing button, phones) and "Read it instead" (which also pauses her). Wistia's own controls from then on.
- **When she finishes:** the phone shows her still again, the status reads "Call ended · 1:44", and the button row becomes the page's
  own Yes button ("Yes, do it all for me ($3,000)") with the hero's no link under it. On phones the page then scrolls to the order card,
  as every Ana video does (`onPhoneEnd`). No new copy.
- **Phone layout (390):** paid bar, header, eyebrow, H1, then the call (name line, the phone as big as the screen allows, the two
  buttons), then the lead, then the receipt. The H1 stays first (Sean's pick, and the opt-in order: headline, then video); her face
  lands in the first screen under it. "Read it instead" scrolls to the lead, which now sits right under the call.
- **Desktop layout (1280):** the left column keeps the eyebrow, H1 and lead; the phone stands in the right column where the receipt is
  now, centred on the moon's light (the moon behind the phone reads as a halo), about 340 px wide, the name line above and the buttons
  under it. The receipt card moves to directly under the hero, centred, as the first thing after the call. The header's Yes stays
  sticky. "Read it instead" scrolls to the side by side table (the written offer line by line, with its own Yes).
- **Watch-first strategy:** the paid bar already says "Before you go, one more thing." and the call is that one thing; Answer is the
  brightest object in the hero; the length is shown so the cost is known; captions carry it for anyone who answers on mute; the face
  is a still, so nobody thinks the page is broken, and tapping her is answering.
- **Why it wins:** it is the most literal reading of both of Sean's lines (big like the opt-in, a call from Ana), it reuses an object
  Sean already approved and the player already builds, and a phone call from one person is the most personal call there is. The
  group-call window stays in the band, so the page tells a story: Ana calls you now, then you meet her monthly.
- **Risks to watch:** a ringing phone inside a phone could be read as a real call by an older visitor, so the "recorded for you" line is
  not optional and nothing ever sounds or vibrates. Two yellows compete on desktop (the header's Yes and Answer): Answer is bigger and
  rings; the header button keeps its size.

### 2. "Ana's on the line": the page's own call window, one to one

The group-call window from the band, at hero size, with only Ana and you: Ana's 9:16 tile big, the yellow "you" tile beside her, the
dark call bar "Built For You · a call from Ana · 1:44", the two buttons in the window's footer.

- **A skimmer sees first:** a call window with Ana in it and a yellow "you" tile.
- **Desktop:** the window takes the receipt's column at its width (about 500 px): her tile 300x533, a 170 px side column with the
  "you" tile, the length and the two buttons stacked. Receipt moves under the hero as in #1.
- **Phone:** the window full width, her tile filling it; the "you" tile shrinks into the call bar (a tile over the video would sit on
  her captions).
- **Watch-first, read-instead, hand-off:** as #1 (the footer flips to Yes when the call ends).
- **Why second:** it is the page's own object and previews the product (calls with Ana), but a meeting window reads as Zoom, work and
  group, not personal; and the same window twice on one page needs the band's to change. Better if Sean wants the call to sell the
  monthly calls.

### 3. "Ana left you a video message"

No ringing. A portrait card with her still, an unread dot, "Ana Calin · video message · 1:44", and "Play her message" / "Read it
instead".

- **A skimmer sees first:** her face and "video message".
- **Layout:** the same slots as #1, without the phone frame (a rounded portrait window with her still).
- **Why third:** the most honest (it is a recording), calm and kind, but it is a message, not a call, so it drifts from Sean's word and
  has less pull to press now.

### 4. "The page goes quiet for her" (a layer, not a concept on its own)

On Answer, the night deepens around the call (the sea and moon dim, the lead and header soften), and it all comes back when she ends or
the visitor scrolls. It can sit on #1 or #2.

- **Why last:** it adds focus, but hiding the Yes and the page while she talks costs the buyers who decide early, and dimming the
  whole page is one more motion on a page that already has the sea. Try it only after #1 is approved.

### What `assets/wistia-vsl.js` needs for #1 (shared by every Ana page: bump to `?v=12`, then retest registration, VIP and both confirmations)

1. **A still on desktop too:** today `poster` is used only on phones. Add `still: true` to hold the poster on every width until the
   press (and skip the silent preview). Without it, desktop loops the first 8 s silently, which here is the "first 10K month" line on
   repeat. If Sean prefers a moving preview on desktop, set `previewSec` to about 12.9 (output time of "your first sales in no time")
   so the loop ends on a full sentence.
2. **The phone frame on desktop:** add `frame: 'always'` (today the phone frame only builds at 640 px and under).
3. **`onEnd` on every width** (today only `onPhoneEnd`), for the "Call ended" state.
4. **`time()` and `stop()`** on the returned object (today only `start`), for the call timer and for "Read it instead" mid-call.
5. Nothing else: the page can leave out the "Tap for sound" pill (Answer replaces it, and the hit layer over her already starts her),
   and can hide the existing "Watch full screen" button until `.wv.playing` with page CSS.
6. Old browsers that get Wistia's plain iframe: Answer focuses the iframe; the call chrome stays as static text.

---

## 4. Only Sean can answer

1. **Three months or six?** Which is true: her "three months" (which three?) or the page's February to July? Then every instance in
   section 1, #1 changes, including the purchase email.
2. **Scope:** do we really set up domains, courses ("the setup for your courses") and meeting scheduling, and what are "messages"?
   Each becomes a page line only once the team can deliver it.
3. **Lines 120 and 121** ("What I can't do is build it for you"): your rewrite, now that she says "I am going to create".
4. **"Welcome page" and "thank-you page":** the same page?
5. **The income lines** (first 10K month, a full business already live) stay in the video on your word. OK that the page does not
   repeat them? Does Ana want them in?
6. **Concept:** #1 (her phone, ringing) or #2 (the call window)? And the status line: "is calling about your launch", "a call for the
   10", or "before you go".
7. **Desktop receipt:** OK to move it from the hero to directly under it (the header's Yes stays)?
8. **Captions:** keep "set it all this up" verbatim, or drop "this" on screen only?
9. **Ear checks:** 0:14.8 to 0:18.5 ("all up and ..."), and the voiced gap at 0:16.2.
10. **No sunflower, no music** in this one: confirm.
11. **Ana sees the still** before it goes live.
12. **Personal touch:** does ThriveCart pass the buyer's first name to the upsell page? "Ana is calling, Maria" is stronger than any
    design, but only with a real name (never a guess).
13. **Wistia:** you upload the web copy; one id for both screens.

## 5. Learnings candidates

1. When the director rules "keep her words, change the page", the mismatch table becomes a change list: every instance of each claim,
   across the page, its scripts and the emails that copy it (check 15). Evidence: the six-month claim sits in 11 page places, two
   scripts and one email.
2. A transcript gap is not a pause: 0:16.2 has voice energy that neither read placed. Profile RMS across every gap before trimming it.
3. A call metaphor carries an honesty duty: a ringing phone on a phone page needs "recorded for you" and no sound or vibration, or it
   imitates a real call.
