# The Exit Plan: email graphics, Gemini prompts, the Exit Lab buyer email

Made Dec 5 for Sean. The graphics come from `tools/emails/graphics.html`. Run `node tools/emails/render.js` from the repo
root to make them again after an edit. Every fact below is from Ana's own pages (`/program`, `/vip`, the replay pages).

---

## 1. The graphics (in `img/email/`)

Use `name.jpg` (1200 × 630) in emails, at 600 px wide, and `name@2x.jpg` (2400 × 1260) on Substack.

| File | For | Alt text |
|---|---|---|
| `replay-day1.jpg` | Day 1 replay email (free and VIP) | Replay of Day 1 of The Exit Plan with Ana Calin: Your people |
| `replay-day2.jpg` | Day 2 replay email | Replay of Day 2 of The Exit Plan with Ana Calin: What to sell |
| `replay-day3.jpg` | Day 3 replay email | Replay of Day 3 of The Exit Plan with Ana Calin: The path |
| `replay-qa.jpg` | VIP Q&A replay email (VIPs only) | Replay of the VIP Q&A and group review with Ana Calin |
| `vip-kit.jpg` | The "your VIP kit is ready" email | Your VIP kit: every Exit Plan replay, yours for life |
| `lab-receipt.jpg` | The Exit Lab buyer email (section 3) | Your seat in The Exit Lab, paid: what is yours |

The replay graphics show the replay page itself in a browser window (the replay link in the address bar, the day tracker, the player with the day's real slide and a real frame of Ana), so the email reads as "a replay I can go back to" at a glance. The Day 1 to 3 graphics show the free link; the Q&A and kit show only the domain, because the VIP links are private. When the real Zoom
recordings exist, a frame from each day can go in instead: send it and the graphic can be made again in a minute.
The receipt graphic shows no price, so the same picture works for both ways to pay.

Where each email links:

- Free replays: `/replay-1-free/`, `/replay-2-free/`, `/replay-3-free/` (free for 48 hours from 2:30 pm New York on each day)
- VIP replays (never expire): `/replay-1-vip-4c7e19a2b5d3/`, `/replay-2-vip-9a2f6d0e8c41/`, `/replay-3-vip-e15b7c3a94f6/`
- VIP Q&A replay: `/replay-4-vip-3d8a0f62c7b9/`
- VIP kit: `/vip-kit-7b30e9d4a1c8/`
- After buying The Exit Lab: `/welcome/`

All on `https://exitplan.howwegrowtoday.com`.

---

## 2. Gemini prompts: Ana teaching, replay look

For email and Substack headers only. The pages keep real frames of Ana (playbook `graphics.md`). Use each picture
only as a stand-in until the real Zoom frame of that day exists.

**References to attach to every prompt** (all in the repo, download from GitHub):

1. `img/real/ana-studio.webp`: her face, hair, red lips and the painting wall. This is the main likeness reference.
2. `img/real/ana-real-a.webp`: the same room from another angle (window, shelves, the canvas).
3. `img/real/ana-rec-sea.webp`: her face up close, in daylight (for skin and features).
4. The day's slide, for her screen share: Day 1 `img/slides/day1a.webp`, Day 2 `img/slides/day2a.webp`, Day 3
   `img/slides/day3a.webp`, Q&A `img/slides/day3b.webp`.

Tell Gemini once at the start: "Images 1 to 3 are the same woman, Ana. Keep her face exactly as in them. Image 4 is
the slide she is sharing."

### Day 1 · Your people (Tue Dec 8)

> A realistic 16:9 screenshot of a live Zoom webinar, recorded. The left two thirds show a shared slide (image 4,
> exactly as it is, sharp and readable). On the right, a speaker video tile of Ana (the woman in images 1 to 3):
> copper-red long hair, red lipstick, a mauve satin wrap top, sitting at her desk in her bright studio with her large
> colourful flower painting on the wall behind her, as in image 1. She is mid-sentence, smiling, one hand raised and
> open as if explaining a point, looking just past the camera. Soft daylight from a window on her left plus a ring
> light; slight webcam softness and compression, natural skin texture, true-to-life colours. A thin Zoom-style bottom
> bar with a red "REC" dot and a small name label "Ana Calin" on her tile. No other text, no logos, no extra people.

### Day 2 · What to sell (Wed Dec 9)

> Same set-up and same woman as images 1 to 3, a different moment: a realistic 16:9 recorded Zoom webinar
> screenshot. Ana's camera tile is large on the left (half the frame), the shared slide (image 4) on the right half,
> sharp and readable. She leans slightly towards the camera, counting on her fingers (two fingers up), eyebrows
> raised, warm and focused, as if listing the questions to ask before building. A notebook and a pen on the desk in
> front of her, a mug beside it. Her studio and flower painting behind her, softly out of focus. Webcam look, natural
> skin, slight compression, true colours. Small name label "Ana Calin". No other text, no logos.

### Day 3 · The path (Thu Dec 10)

> A realistic 16:9 frame from a recorded live Zoom session, gallery-free speaker view: Ana (images 1 to 3) full width,
> framed from the chest up, at her desk in her studio with the flower painting behind her. She is laughing mid-sentence,
> head slightly tilted, both hands together at her chin as in image 2, relaxed and proud. In the bottom-right corner, a
> small picture-in-picture of her shared slide (image 4). Late-afternoon golden window light on her face. Webcam
> softness, natural skin texture, true colours. Small name label "Ana Calin" and a red "REC" dot. No other text, no
> logos, no other people.

### Day 4 · VIP Q&A and group review (Fri Dec 11)

> A realistic 16:9 screenshot of a small live Zoom call, recorded. Ana (images 1 to 3) is the large active-speaker tile,
> at her desk in her studio, holding a red pencil and looking down at a printed page with handwritten marks, as if
> reviewing someone's work live, half-smiling. On the right, a narrow column of four small video tiles of attendees,
> women aged 35 to 55, natural home backgrounds, faces softly blurred so no one is identifiable. A small chat panel
> with blurred lines of text. Webcam look, natural light, slight compression. Name label "Ana Calin". No readable text
> other than her name, no logos.

### Day 5 · Screen-share close-up (any later email: doors closing, the Exit Lab, the kit)

> A realistic 16:9 photo taken from behind Ana's shoulder (images 1 to 3, her copper-red hair visible, face in
> three-quarter profile) at her desk: her laptop shows a Zoom call with a grid of small attendee tiles (faces softly
> blurred) and her own slide (image 4) shared at the top. Her hand points at the screen. Warm lamp light, the flower
> painting on the wall at the edge of the frame, a cup of coffee and a notebook beside the laptop. Phone-camera look,
> shallow depth of field, natural colours. No readable text except on the slide, no logos.

**Check every result before using it:** her face matches the references, hands have five fingers, the slide is the
real one and readable, no invented words or logos on screen. If the face drifts, attach image 1 again and say
"keep her face identical to image 1".

---

## 3. The Exit Lab buyer email

For everyone who buys The Exit Lab, sent by Ana as soon as they pay. Header graphic: `img/email/lab-receipt.jpg`.
Every line is from `/program` and `/welcome`. "How to get in" says only what the site says: the access comes in a
separate email from Ana. So that email must go out to every buyer.

**Ready-made HTML for Kit:** `tools/emails/kit-buyer-email.html` is this email, designed (the receipt header graphic, a
receipt with torn edges, PAID, the bonuses with their pictures, the guarantee certificate, the calendar button, Ana's
sign-off). In Kit, paste everything between `<!-- START -->` and `<!-- END -->` into an HTML block. The first name uses
Kit's `{{ subscriber.first_name }}`. The images load from `exitplan.howwegrowtoday.com/img/email/kit/`, so they show once
the site is published.

**Subject options**
1. You’re in. Here’s everything that’s yours
2. Your seat in The Exit Lab is confirmed
3. Welcome to The Exit Lab (start here)

**Preview text:** Your bonuses are yours today. Day 1 opens Tue Jan 5.

**Body**

> Hi {first name},
>
> You’re in. Welcome to The Exit Lab.
>
> I want you to know exactly what you just got, because it’s a lot, and some of it is yours right now.
>
> **Yours today**
> - **The Bonus Vault:** 15 extra lessons, workshops and prompt packs, including my full workshop Your First $1K After Corporate.
> - **The recordings** of The Exit Plan.
> - **The worksheet pack:** a worksheet for every step, your Exit Number, the offer builder, pricing, 5 launch email templates, objection scripts and trust templates.
>
> **How to get in:** your access comes in a separate email from me (anaxcalin@gmail.com): the Bonus Vault, the recordings and the worksheet pack. Can't see it? Look in Promotions or Spam, or write to anaxcalin@gmail.com.
>
> **From Tue Jan 5**
> - **30 days, one task a day.** Every morning one task unlocks: 30 to 60 minutes, with a worksheet for it. A missed day costs nothing; the next task waits.
> - **Four live review calls with me,** 60 minutes, once a week. I review 3 to 5 people’s work live on each.
> - **Ana AI Coach, every day.** Trained on how I teach, it checks your work as you write it, at 10 pm or before work, between the calls.
>
> **By Mon Feb 1** you’ve launched, and you know what to do next.
>
> And you’re covered by my First Sale Guarantee: complete the 30 daily tasks, join at least 3 of the 4 live calls, and send your sales email to at least 10 real people. If you haven’t made a single sale by Feb 28, 2027, email me your work and get every penny back.
>
> **One thing to do now:** put Tue Jan 5 in your calendar. [Add Day 1 to my calendar](https://exitplan.howwegrowtoday.com/welcome/)
>
> Your receipt comes separately, from the checkout. If you paid in 2 payments, the second $850 goes through on its own in a month.
>
> Questions? Just reply, or write to me at anaxcalin@gmail.com.
>
> See you on Tue Jan 5,
> Ana

Notes for Sean:
- Set the ThriveCart success URL for The Exit Lab to `https://exitplan.howwegrowtoday.com/welcome/` (add `?plan=2`
  on the two-payment option, so that page shows the second-payment line). It is not set yet as far as the repo shows.
- "The recordings" in the bonuses is the wording on `/program`. If Ana means something more specific (all three days
  plus the Q&A?), say so and both the page and this email will name it.
