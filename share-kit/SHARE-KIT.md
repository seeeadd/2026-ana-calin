# The Exit Plan share kit (Dec 1 to 8, 2026)

Everything Ana and her VIPs can send to remind people about The Exit Plan. Made for email and Substack first,
with a few extras for Instagram and WhatsApp. No new video: the GIFs are painted, and one loop is cut from her
existing phone video.

- **Link:** `https://exitplan.howwegrowtoday.com`
- **VIP links:** `https://exitplan.howwegrowtoday.com/?ref=CODE`. The code is saved with every registration and every
  VIP sale (Sheet and Stripe), so each VIP's link counts their sign-ups and sales.
- **Facts only:** every number here is Ana's real one. Past-challenge results always say "results vary".
- **Fill in before sending:** anything in `[brackets]`.

---

**Live, everywhere (Dec 1):** every GIF ends in the same live strip (red LIVE pill with a pulsing dot, "on Zoom · Dec 8
to 10 · free", yellow "Save your free seat"); the Dec 8 one says LIVE NOW and "Join us live". The email header
(`images/header-email.gif`) and sponsor card (`cards/sponsor-card.gif`) show Ana teaching on a Zoom call with LIVE and
reactions rising; PNG versions sit next to them. Substack: `images/substack-cover.png` (1456×1048, everything inside the
centre band so wide previews keep it) and `images/substack-social.png` (1200×630, for the social preview).

## 1. The GIFs (in `share-kit/gifs/`)

Every GIF is 600 px wide (email width) and under 1 MB. Each has a `-still.png` for anywhere GIFs don't play.
Outlook shows only the first frame, so the key words are on frame 1 of every GIF.

| GIF | What happens | Use it in |
|---|---|---|
| `countdown-7-days` … `countdown-1-day`, `countdown-today` | Her sunflower grows a little more each day and blooms on Dec 8 | The top of each countdown email, one a day; the daily Note |
| `countdown-today` (Dec 4 redo) | Ana live on a call, sharing the sunflower "Today." slide: LIVE and REC, her camera with the speaking border, reactions rising, the sunflower dropping petals. Then she flips to a Day 1 slide: "Find your first readers and give them a reason to choose you.", "My newsletter started with 12 subscribers." and her real Substack, her pointer clicking Subscribe. Built from `tools/day-promo/today.html` (build: `today-render.js all <frames>`, then `mkgif.py <frames> out.gif still.png 24 35`) | The Dec 8 email |
| `save-the-date` | A red pencil circles Dec 8, 9 and 10 on her painted calendar | The first email; "save the date" Notes |
| `newsletter-math` | "$3,000 a month ÷ $500 workshop" is typed, "= 6 sales", then six sunflowers sit at one table | The newsletter-math email; VIP blurbs |
| `one-workshop-every-month` | Notes float out of a live call and land on a pile: 1 sale, 2 sales … 6 sales. "Example, not a promise" | The day-2 "what we'll do" email; anything about selling a workshop |
| `small-lists-real-results` | Three result cards slide in and count up: $3K, $3,200, $2,400 | The proof email (results vary) |
| `seat-saved` | A pink "SEAT SAVED" stamp lands on her ticket | Confirmation and reminder emails; for VIPs to send a friend |
| `ana-see-you-live` | 2.5 s of Ana from her own video: "LIVE on Zoom · and I will see you live" | The Dec 7 and Dec 8 emails |

**Stills for Substack Notes** (1200 px, `share-kit/cards/`): `note-countdown`, `note-save-the-date`,
`note-newsletter-math`, `note-one-workshop`, `note-small-lists`, `note-seat-saved`.
**Sponsor card** for other newsletters: `sponsor-card@2x.png` (shown at 600 × 300).

---

**Zoom button (Dec 4):** `buttons/btn-zoom.gif` (1x, transparent, 72 KB; a red camera badge pulses, the arrow nudges) and
`buttons/btn-zoom.png` (2x) say "Join the live workshop on Zoom". For the confirmation email and page, in place of the
plain yellow button, linked to the same live link, with "Same link for all three days." under it. Built from
`tools/day-promo/btn-zoom.html` (`btn-render.js <frames>`, then `btn-render.py <frames> <out>`).

## 2. Ana's 7-day email countdown (Kit or Substack)

Send to her readers who haven't registered yet (exclude the "registered" tag). The same frame every day: the
countdown GIF on top, one idea, one fact, one button. Like a story series, people learn the format and open it.

**Dec 1 · 7 days · Save the date**
- **Subject:** Dec 8, 9 and 10. Three days, free, live.
- **Preview:** I’ll show you the business behind my newsletter.
- **Body:**
  > I’m running a free 3-day live workshop on Zoom: The Exit Plan. Dec 8 to 10, 12 pm New York. About 90 minutes a day.
  >
  > My newsletter started with 12 subscribers. It has since made $1.4M, with no sales calls. For three days I’ll walk you through how I’d build it again, and the step I’d move earlier now that AI has changed the work.
  >
  > [Save my free seat]
- **GIF:** `save-the-date`

**Dec 2 · 6 days · The 11pm sum**
- **Subject:** the sum I used to do at 11pm
- **Preview:** how many people would have to pay me?
- **Body:**
  > You’ve probably done this sum too. How many people would have to pay me before my own work could cover a real bill?
  >
  > In newsletter money it looks like this. Say you want $3,000 a month. That’s 60 sales of a $50 workshop. Or 20 of a $150 one. Or 6 of a $500 one.
  >
  > Six people. That’s one dinner table, not a stadium.
  >
  > The hard part isn’t the maths. It’s knowing what to sell first. That’s Day 2.
  >
  > [Save my free seat]
- **GIF:** `newsletter-math`
- **Note:** these are example prices, the same ones the calculator uses.

**Dec 3 · 5 days · One-click poll**
- **Subject:** quick one: what should I spend the most time on?
- **Preview:** one click, I’ll read every answer
- **Body:**
  > I’m finishing the sessions this week. Which of these do you most want me to slow down on?
  >
  > [Finding my first readers] [Choosing what to sell] [Getting from the first sale to steady income]
  >
  > One click is enough. (Each one also saves your free seat.)
- **GIF:** `countdown-5-days`
- **How it works:** in Kit, each button is a link trigger. It tags the reader with their choice and opens the
  registration page. On Dec 4 or 5, mention the winner in one line: "Most of you picked X, so Day N gets extra time."

**Dec 4 · 4 days · Proof**
- **Subject:** none of them had a big list
- **Preview:** $3K from about 300 readers
- **Body:**
  > Jill had about 300 readers when she made $3K in a month. Another student made $3,200 from 547 subscribers. Another made $2,400 from 198.
  >
  > None of them had a big list. They had a few hundred people who already opened their emails, and something to sell them.
  >
  > They all started in my challenge. The next one is free.
  >
  > [Save my free seat]
  >
  > *From my past challenge. Results vary.*
- **GIF:** `small-lists-real-results`
- **Before sending:** ask the three students first.

**Dec 5 · 3 days · Your Exit Number**
- **Subject:** your Exit Number
- **Preview:** a calculator, free with your seat
- **Body:**
  > When you save your seat and answer seven quick questions, you get your Exit Number calculator. Try different prices and see how many sales your monthly goal would take.
  >
  > [Get my calculator]
- **GIF:** `countdown-3-days`
- **How it works:** the button is a Kit link trigger (tag: "wants calculator") that opens registration.

**Dec 6 · 2 days · What we’ll do each day**
- **Subject:** what happens on Dec 8, 9 and 10
- **Body:**
  > **Day 1 · Dec 8:** find your first readers and give them a reason to choose you.
  > **Day 2 · Dec 9:** choose a product worth building a business around.
  > **Day 3 · Dec 10:** from your first sale to steady income.
  >
  > Each day is about 90 minutes, live on Zoom, 12 pm New York.
  >
  > [Save my free seat]
- **GIF:** `one-workshop-every-month`

**Dec 7 · 1 day · Tomorrow**
- **Subject:** tomorrow, 12 pm New York
- **Body:**
  > We start tomorrow. If you’re there live at the end of Day 3, you’re in the draw for one of five 1:1 sessions with me.
  >
  > [Save my free seat]
  >
  > See you there.
- **GIF:** `countdown-1-day` + `ana-see-you-live`

**Dec 8 · Today**
- **Subject:** today. we’re live at 12 pm New York
- **Body:**
  > Today’s the day. 12 pm New York, on Zoom. The link is in your confirmation email. If you haven’t saved a seat yet, there’s still time:
  >
  > [Save my free seat]
- **GIF:** `countdown-today` + `ana-see-you-live`

**After each send** (the "after posting" routine, email version):
- Ana answers every reply in the first hour.
- The best replies (with permission) go into the next day's email or a Note.

---

## 3. A free Substack post that teaches (and sells)

**Title:** The business behind $1.4M: what I’d do first if I started again
**Subtitle:** From 12 subscribers to a newsletter business, and the step I’d move earlier now

The post's job: be useful enough to forward. People share a post that teaches, not an announcement.

**Draft:**
> My newsletter started with 12 subscribers. My first workshop sold two copies. The business has since made $1.4M, with no sales calls, and I run it on about two hours a day from a village in Greece.
>
> If I started again today, I’d do three things differently.
>
> **1. I’d be very particular about the next 12 readers.** [Ana: who you’d want them to be, and where you’d find them.]
>
> **2. I’d choose what to sell before I felt ready.** [Ana: the first offer you’d make now, and the check before you trust “people seem interested”.]
>
> **3. I’d move one step earlier, now that AI has changed the work.** [Ana: which step, and why.]
>
> I’m teaching all of this live, for free, on Dec 8 to 10. Three sessions, about 90 minutes each, 12 pm New York.
>
> [Save my free seat]

- **Images:** `note-newsletter-math` in the middle, `note-save-the-date` before the button.
- **When:** Dec 2 or 3, so it has time to be restacked.
- **The ask:** invite 3 newsletter friends to restack it with one line of their own.

---

## 4. Seven Substack Notes (one a day, with an image)

On Notes, short lines with one real number get restacked. Each Note has one line, one image (1200 × 800, the live strip and “Save your free seat” on it) and the link.

1. **Dec 1:** My first workshop sold two copies. For three days next week, I’ll show you what I changed. Free, live, Dec 8 to 10. *(cards/note-dec1-two-copies.png)*
2. **Dec 2:** $3,000 a month is 6 sales of a $500 workshop. *(cards/note-dec2-newsletter-math.png)*
3. **Dec 3:** If you could only fix one thing in your newsletter business this month, what would it be? I’ll answer the most common one live next week. *(no image: it's a question, so replies are the point)*
4. **Dec 4:** $3K from about 300 readers. $3,200 from 547. $2,400 from 198. None of them had a big list. (From my past challenge. Results vary.) *(cards/note-dec4-small-lists.png, only once Jill and the two others say yes)*
5. **Dec 5:** 12 subscribers to $1.4M, and 0 sales calls. I’ll show you where the selling actually happens. *(cards/note-dec5-12-subscribers.png)*
6. **Dec 6:** Two days. If you’ve been good at your job for years, that experience is the start of a product. *(cards/note-dec6-two-days.png)*
7. **Dec 7:** Tomorrow, 12 pm New York. Your seat is saved if you want it. *(cards/note-dec7-seat-saved.png)*

**Every day:**
- Ana restacks one reader's Note with a line of her own.
- She replies to every comment on her Notes in the first hour. That's what Notes rewards.

---

## 5. The VIP affiliate kit

**Self-serve page:** `/partner/` gives each VIP their link, pictures with their name and photo, and these messages
with their link inside. The email and WhatsApp messages that send VIPs there are in `VIP-PARTNERS.md`.

### 5a. Ana's invite email to her VIPs

- **Subject:** you can bring people (and earn from it)
- **Body:**
  > Hi [first name],
  >
  > You’re in as VIP, so you already know what The Exit Plan is about. If there’s someone you’d like to bring, here’s your own link:
  > **https://exitplan.howwegrowtoday.com/?ref=[CODE]**
  >
  > Anyone who saves a seat through it counts as yours. If they upgrade, you get **[Ana: amount or % per sale]**, paid **[Ana: when and how]**.
  >
  > I’ve made it easy. Everything is here, ready to copy: **[share kit link]**
  >
  > The two things that work best:
  > 1. Send your link to one friend who keeps saying she wants something of her own. A real message, not a post.
  > 2. If you have a newsletter, add the 2-line P.S. below to your next issue.
  >
  > Thank you for being part of this.
  > Ana

### 5b. In their own voice: 3 prompts (raw beats designed)

Answer these, then post or send your answers:
1. What have you been good at for years?
2. Why did you say yes to The Exit Plan?
3. What do you want to have by Dec 10?

They become their own story, Note or message, followed by their link. It sounds like them, which is why it works.

### 5c. For newsletter writers: blurbs in 3 lengths

**P.S. (2 lines):**
> P.S. I’m doing Ana Calin’s free 3-day workshop, Dec 8 to 10. Her newsletter went from 12 subscribers to $1.4M with no sales calls. Come with me: [your link]

**Section (about 80 words):**
> **Something I’m doing next week.** Ana Calin is running a free 3-day live workshop, Dec 8 to 10 at 12 pm New York. She’s showing how she’d build a newsletter business again: finding the first readers, choosing what to sell, and getting from the first sale to steady income. Her own started with 12 subscribers and has since made $1.4M, with no sales calls. I’m going. [one line in your words on why] Save your seat: [your link]

**Dedicated email (about 200 words):** Use the section above, add your 3 answers from 5b in the middle, then use
the `sponsor-card` image or the `newsletter-math` GIF, and finish with your link twice (in the text and on a
button).

**Image:** `sponsor-card@2x.png`, the standard size other newsletters drop into an issue.

### 5d. One friend at a time (the highest-converting share)

- **WhatsApp or text:**
  > You keep saying you want something of your own. This is free and it’s exactly that, 3 live sessions next week. Come with me? [your link]
- **To a friend with a skill:**
  > You’re so good at [thing]. Ana Calin is showing how she turned what she knew into a newsletter business. Free, Dec 8 to 10. I saved you the link: [your link]
- **The "forward this" email** (a short email to forward as it is):
  > Subject: thought of you
  >
  > I’m doing this next week and thought of you straight away. Free, live, 3 days, Dec 8 to 10. Ana went from 12 subscribers to a business that’s made $1.4M. [your link]
- **GIF to attach:** `seat-saved`.

### 5e. Optional, for VIPs on Instagram

- **A story poll:** "I’m doing a 3-day workshop with @anacalin next week. Should I bring someone?" → everyone who
  votes yes gets their link by DM.
- **Repost frames:** the `newsletter-math` GIF, or the `small-lists-real-results` still, with their link sticker.

---

## 6. Still to confirm before anything goes out

1. **The commission:** how much per sale, which sales count, and how and when VIPs are paid.
2. **Ref codes:** one per VIP, from the VIP sales in the Sheet and Stripe.
3. **Proof:** permission from Jill and the other two students.
4. **Hosting:** the GIFs are on the work branch. Once Sean says "publish", they're also served at
   `exitplan.howwegrowtoday.com/share-kit/`, and Kit or Substack can use them directly.
