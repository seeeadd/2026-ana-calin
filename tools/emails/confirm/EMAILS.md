# Purchase confirmation emails (drafts, Dec 9)

Two emails, sent by Flodesk the moment someone buys. Drafts only: nothing here is set up or sent.
Sean sets them up in Flodesk himself (Dec 9: "ill do flowdesk in another chat").

Every fact here is from the live pages (`/join`, `/welcome/`, `/built-for-you/`) or the Dec 5 Exit Lab buyer email
in `tools/emails/EMAILS-AND-GEMINI.md`. Anything we don't know yet is marked **[SEAN: ...]**: fill it in or delete the line
before the email goes live. No em dashes, no emojis in subjects (Flodesk rules in `tools/flodesk/ANA-FLODESK-AND-SUBSTACK.md`).

## How they connect (Flodesk notes)

| Who bought | ThriveCart rule (Automation) | Flodesk segment | Flodesk workflow sends |
|---|---|---|---|
| The Exit Lab (pay in full or 2 payments) | The Exit Lab: "when customer purchases" → add to Flodesk segment | **Exit Lab buyers** | Email 1 |
| Built For You (the upsell) | Built For You upsell: "when upsell purchased" → add to Flodesk segment | **Built For You buyers** | Email 2 |

- Make one Flodesk workflow per segment, trigger "subscriber added to segment", one email, no wait step.
- Someone who buys both gets both: Email 1 when the Lab goes through, Email 2 right after, when they take the upsell.
  Email 2 is written to make sense after Email 1, and does not repeat the Lab's contents.
- Each email: one picture (the header), one button. Upload the PNG in Flodesk's image block at full width (600px),
  with the alt text below, and link the picture to the same place as the button.
- First name: insert Flodesk's First name field where it says `{first name}`, with the fallback **there**.
- Send from Ana, reply-to her inbox, on the authenticated howwegrowtoday.com domain.
- Test each workflow with Sean's own email in the segment first. Never add a lead to test.

Pictures (1200 x 640, shown at 600 wide, about 150KB each):
- Email 1: `tools/emails/confirm/lab-confirm.png`, alt text: "You're in. Day 1 is Tue Jan 5. The Exit Lab, Jan 5 to Feb 1, paid."
- Email 2: `tools/emails/confirm/bfy-confirm.png`, alt text: "You direct. My team builds. The Exit Lab and Built For You, paid."

Sources: `tools/emails/confirm/headers.html`, render with `node tools/emails/confirm/render.js`, then
`python3 tools/emails/confirm/shrink.py`. Why this picture: `tools/offer-art/bfy/JUDGE_EMAILS.md`.

---

## Email 1: Exit Lab buyers

**Segment:** Exit Lab buyers

**Subject options**
1. You're in. Here's everything that's yours
2. Your seat in The Exit Lab is confirmed
3. Welcome to The Exit Lab (start here)

**Preview text:** Your bonuses are yours today. Day 1 is Tue Jan 5.

**Picture:** `lab-confirm.png` (You're in. Day 1 is Tue Jan 5.)

**Body**

> Hi {first name},
>
> You're in. Welcome to The Exit Lab.
>
> I want you to know exactly what you just got, because it's a lot, and some of it is yours right now.
>
> **Yours today**
> - **The Bonus Vault:** 15 extra lessons, workshops and prompt packs, including my full workshop Your First $1K After Corporate.
> - **The recordings** of The Exit Plan.
> - **The worksheet pack:** a worksheet for every step, your Exit Number, the offer builder, pricing, 5 launch email templates, objection scripts and trust templates.
>
> [SEAN: how they open these today, e.g. "Your login comes in a separate email from ..." or a link]
>
> **From Tue Jan 5 to Mon Feb 1**
> - **30 daily lessons, one task a day.** Every morning one task unlocks: 30 to 60 minutes, with a worksheet for it. A missed day costs nothing; the next task waits.
> - **Four live review calls with me,** 60 minutes, once a week. I review 3 to 5 people's work live on each.
> - **Ana AI Coach, every day.** Trained on how I teach, it checks your work as you write it, between the calls.
>
> **By Mon Feb 1** you've launched, and you know what to do next.
>
> And you're covered by my First Sale Guarantee: complete the 30 daily tasks, join at least 3 of the 4 live calls, and send your sales email to at least 10 real people. If you haven't made a single sale by Feb 28, 2027, email me your work and get every penny back.
>
> ---
> **[HEAD START BLOCK: keep until Fri Dec 11, 11:59pm New York, then delete. See note below.]**
>
> **Your Head Start**
> Because you joined before Friday's deadline, you also get a private 60-minute Head Start call with me from Monday, January 4. Plus a bonus selection from my archive: my interviews with Substack co-founder Hamish McKenzie and several Substack bestsellers who sat down with me.
>
> [SEAN: how they book the Head Start call and where they get the interviews]
>
> **[END HEAD START BLOCK]**
> ---
>
> **One thing to do now:** put Tue Jan 5 in your calendar.
>
> **Button:** Add Day 1 to my calendar → `https://exitplan.howwegrowtoday.com/welcome/`
>
> Your receipt comes separately, from the checkout. If you chose 2 payments, the second $850 goes through on its own in a month.
>
> Questions? Just reply, or write to me at anaxcalin@gmail.com.
>
> See you on Tue Jan 5,
> Ana

**Notes**
- **The Head Start block.** The checkout promises it to everyone who joins by Fri Dec 11 at 11:59pm New York. Flodesk
  can't show a block to some subscribers and not others, so the simple way: keep the block in the workflow email
  until the deadline, then open the workflow email and delete the block (from the first `---` to the second). Anyone
  who bought before then already has it in their inbox. If you'd rather not edit live, delete the block now and send
  the Head Start details to the buyers from before the deadline as their own one-off email.
- The checkout wrote "Hamish Mckenzie"; his name is spelled McKenzie. Worth fixing on the checkout too.
- "The recordings" is the wording on `/program` (same as the Dec 5 email).
- The $850 line is for the 2-payment option only. If Flodesk can't tell the two apart, it reads fine for both as written ("If you chose 2 payments").
- The button goes to `/welcome/`, which has the calendar file, the dates and the first steps. If ThriveCart's success URL
  already sends them there, the email still helps: it's the page they'll look for again in January.

---

## Email 2: Built For You buyers

**Segment:** Built For You buyers

**Subject options**
1. You direct. My team builds.
2. Your launch is in good hands
3. Built For You: here's what happens next

**Preview text:** In January you make your offer with me. My team builds the rest.

**Picture:** `bfy-confirm.png` (You direct. My team builds.)

**Body**

> Hi {first name},
>
> It's done. My team is building your launch.
>
> You don't have to work out how any of it gets built. Your job is to direct: tell us what you want, read what we send, and say yes. Here's exactly what happens, so nothing is a surprise.
>
> **In January: you direct, they build**
> In The Exit Lab, from Tue Jan 5, you make your offer with me: you choose your reader, make your offer and set your price. Then you tell my team what you want your pages to say. From your offer, they:
> - read your brief
> - build your sales page
> - build your checkout and thank-you page
> - draft your sales emails
>
> Everything arrives ready for your notes. You mark what to change and say yes. Then you launch, and we read your numbers together on the last call.
>
> [SEAN: how and when the team first reaches out, and where the buyer sends their brief (who it's for, what they get, the price, words to keep, photos and colours)]
>
> **February to July: you keep me**
> The Lab ends Feb 1. I don't. For six months:
> - a small group call with me once a month
> - messages between calls, and I answer when I can
> - a private group with my team inside, if you want it
>
> [SEAN: how they join the group and get the monthly call links]
>
> **Also yours**
> - **Ana AI Coach for 3 months,** instead of the Lab's 30 days.
> - **My Exit Plan launch kit.** [SEAN: when and how it arrives]
>
> **One thing to do now:** put Tue Jan 5 in your calendar. That's where your offer, and your launch, start.
>
> **Button:** Add Day 1 to my calendar → `https://exitplan.howwegrowtoday.com/welcome/`
>
> Your receipt for Built For You comes separately, from the checkout.
>
> Questions? Just reply, or write to me at anaxcalin@gmail.com.
>
> See you on Tue Jan 5,
> Ana

**Notes**
- Nothing about delivery dates, revision rounds, an intake form or refunds, because none of those are set (Sean, Dec 9: no refunds; the page shows no team dates). Add them only once they are real.
- No places count in the email (10 or 11 is still open).
- Same button as Email 1 on purpose: they are both Lab buyers, and Day 1 is where the Built For You work starts. If the team gets a brief form, the button can point there instead and the calendar line becomes plain text.
