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
- Each email: one header picture and one button. Email 2 also has a second picture, the itemised receipt, after the opening lines. Upload the PNG in Flodesk's image block at full width (600px),
  with the alt text below, and link the picture to the same place as the button.
- First name: insert Flodesk's First name field where it says `{first name}`, with the fallback **there**.
- Send from Ana, reply-to her inbox, on the authenticated howwegrowtoday.com domain.
- Test each workflow with Sean's own email in the segment first. Never add a lead to test.

Pictures (1200 x 640, shown at 600 wide, about 150KB each):
- Email 1: `tools/emails/confirm/lab-confirm.png`, alt text: "You're in. Day 1 is Tue Jan 5. The Exit Lab, Jan 5 to Feb 1, paid."
- Email 2 header: `tools/emails/confirm/bfy-confirm.png`, alt text: "You're in. My team takes it from here. Your sales page, checkout and sales emails, done for you."
- Email 2 receipt (1200 wide, shown at 600; image block, full width, no link): `tools/emails/confirm/bfy-receipt.png`, alt text:
  "Your receipt for Built For You, $3,000, paid. Done for you: your sales page, checkout and thank-you page, and your sales emails drafted. With Ana, February to July: a small group call every month, messages between calls, a private group with the team. Also yours: Ana AI Coach for 3 months and the Exit Plan launch kit."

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

Done-for-you framing (Sean, Dec 9), matching page v4: they paid once, the building is ours, their job is the offer and a yes.

**Segment:** Built For You buyers

**Subject options**
1. Done. We take it from here
2. Your launch is now done for you
3. You make the offer. We do the rest.

**Preview text:** Your receipt, and the one thing left for you to do.

**Picture 1 (top):** `bfy-confirm.png` (You're in. My team takes it from here.)

**Body**

> Hi {first name},
>
> Done. Your launch is now done for you.
>
> You paid once, and the building is ours. Your sales page, your checkout and thank-you page, your sales emails: my team does them. You spend January on the one thing only you can make, your offer.
>
> Here's everything you just got:
>
> **Picture 2:** `bfy-receipt.png` (the itemised receipt)
>
> **What's left for you**
> Make your offer with me in The Exit Lab, from Tue Jan 5: your reader, your offer, your price. That's the part only you can do, and it's what your pages are built from. Then you read what we send, mark what to change, and say yes.
>
> [SEAN: how and when the team first reaches out, and where the buyer sends what we need (who it's for, what they get, the price, words to keep, photos and colours)]
>
> **After the Lab, I stay**
> The Lab ends Feb 1. I don't. From February to July we have a small group call every month, you can message me between calls, and there's a private group with the team inside if you want it.
>
> [SEAN: how they join the group and get the monthly call links]
>
> Ana AI Coach is yours for 3 months, not 30 days. [SEAN: when and how the Exit Plan launch kit arrives]
>
> **One thing to do now:** put Tue Jan 5 in your calendar. Your offer starts there, and the building starts from your offer.
>
> **Button:** Add Day 1 to my calendar → `https://exitplan.howwegrowtoday.com/welcome/`
>
> Your official receipt for Built For You comes separately, from the checkout.
>
> Questions? Just reply, or write to me at anaxcalin@gmail.com.
>
> See you on Tue Jan 5,
> Ana

**Notes**
- **Where the pictures go:** the header at the very top, as in Email 1. The receipt goes straight after "Here's everything you just got:", before any detail. People skim a confirmation email to check what they paid for, so the itemised list answers that first, and the text after it only says what happens next. Don't link the receipt; the button stays the only click.
- The receipt picture repeats the page's order card word for word, so nothing on it is new. The text no longer lists everything, because the picture does; the alt text carries the full list for anyone with images off.
- "Paid today, one payment" on the receipt: Built For You is one payment of $3,000 on the card from the Lab checkout.
- Nothing about delivery dates, revision rounds, an intake form or refunds, because none of those are set (Sean, Dec 9: no refunds; the page shows no team dates). Add them only once they are real.
- No places count in the email (10 or 11 is still open).
- Same button as Email 1 on purpose: they are both Lab buyers, and Day 1 is where the Built For You work starts. If the team gets a brief form, the button can point there instead and the calendar line becomes plain text.
