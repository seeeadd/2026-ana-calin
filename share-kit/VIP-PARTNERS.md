# VIP partners: the email and the WhatsApp messages (Dec 2026)

The page: **https://exitplan.howwegrowtoday.com/partner/** (live once Sean says "publish").
A VIP types their first name and the email they bought with, picks a code, and gets at once:
their own link (`?ref=CODE`), three pictures with their name (and photo, if they add one), the email buttons, and
six messages with their link already inside. Each sign-up lands in the Sheet's **Partners** tab; every registration
and VIP sale through their link already has the code in "Ref (partner)".

Add `?n=FirstName` to the page link to fill in their name for them, e.g. `.../partner/?n=Jill`.

Before sending: fill in or delete the **[thank-you]** line (the commission is still Ana's call). If Ana decides one,
it also goes in `COMMISSION` at the top of the script in `partner/index.html`, so the page shows it.

The Sheet: paste the new `tools/survey-sheet.gs` into the Apps Script and deploy a new version (Deploy > Manage
deployments > edit > Version: New version) to get the Partners tab. Until then, sign-ups still arrive, in the
VIP review tab, starting "PARTNER SIGN-UP".

---

## 1. The email (from Ana, to the VIPs only)

**Subject:** bring a friend to The Exit Plan

> Hi [first name],
>
> You’re coming to The Exit Plan as a VIP. Thank you.
>
> One small ask before next Tuesday: is there someone you’d like to bring?
>
> I made you a page with your own link, a picture with your name on it to post, and messages you can send as they are:
> **exitplan.howwegrowtoday.com/partner/**
>
> It takes a minute. Anyone who saves a free seat through your link is counted as yours. [thank-you]
>
> What works best is the simplest: send your link to one friend who keeps saying they want something of their own.
> A real message, not a post.
>
> See you on Dec 8,
> Ana

Add the `btn-vip` button under the link (the image linked to the page), or the `seat-saved` GIF.

---

## 2. WhatsApp, the VIP group (send Dec 2)

> Hi everyone 🌻 quick one before next week.
>
> If there’s someone you’d love to bring to The Exit Plan, I made you a page: your own link, a picture with your name on it, and messages ready to send.
>
> 👉 exitplan.howwegrowtoday.com/partner/
>
> Takes a minute. Everyone who signs up through your link is counted as yours. [thank-you]

Attach `share-kit/images/vip-going.png` so the message shows what they get.

## 3. WhatsApp, a nudge (send Dec 5)

> Who are you bringing on Tuesday? 😊 If you haven’t made your link yet, it’s here: exitplan.howwegrowtoday.com/partner/
> One message to one friend is all it takes.

## 4. WhatsApp, the day before (send Dec 7)

> Tomorrow, 12 pm New York! If you sent your link to someone, send them a little “see you tomorrow” too. It makes a big difference to who actually shows up.
