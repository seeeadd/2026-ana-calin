# VIP partner emails: when to send them, and the ChatGPT prompt (Dec 2026)

## When

| Who | Email | When | How in Kit |
|---|---|---|---|
| VIPs who already bought | **Partner invite** | Now: Wed Dec 2, about 9 am New York | One broadcast to the tag `ep_vip`. Post the WhatsApp message in the VIP group the same morning. |
| New VIP buyers from today | **Partner invite** (the “you just joined” version) | 1 day after they buy | Visual automation: trigger *tag added: `ep_vip`* → *wait 1 day* → email. Turn it off on Mon Dec 7 at 9 am New York (later buyers just get the two reminders). |
| Everyone tagged `ep_vip` | **Nudge**: “who are you bringing?” | Fri Dec 4, about 9 am New York | Broadcast |
| Everyone tagged `ep_vip` | **Last call**: “send your link once more, we go live tomorrow” | Mon Dec 7, about 9 am New York | Broadcast |

Why this way:
- **Not on the purchase day.** That day they already get the receipt and the VIP welcome. A second ask the same day gets skimmed. One day later the welcome has landed and they're still excited.
- **Not both 3 days and 2 days before.** VIPs also get the VIP prep emails. At most three partner emails each: invite, nudge, last call.
- **Every email has one link,** `https://exitplan.howwegrowtoday.com/partner/?n={{ subscriber.first_name }}`, which opens the page with their name already filled in. Send yourself a test first to check the name comes through.
- Partner sign-ups go to the Sheet, not Kit, so Kit can't tell who has already shared. That's why the nudge and last call are short and friendly, not "you haven't shared yet".

Before the first send:
1. Ana's Kit account is paid and active. It was unpaid on Nov 17; if sign-ups show "error 401" in the Sheet, check billing first.
2. Decide the thank-you (the commission) or delete that line.
3. Optional: paste the new `tools/survey-sheet.gs` into the Sheet's Apps Script (Deploy > Manage deployments > edit > New version) for the Partners tab. Until then, sign-ups land in the VIP review tab.

## The four emails, ready for Kit

The link in every email (paste it as the button's URL, it fills in their name on the page):
`https://exitplan.howwegrowtoday.com/partner/?n={{ subscriber.first_name }}`

Fill in or delete **[THANK-YOU]** before sending (the commission is still Ana's call).

### 1. Partner invite · Wed Dec 2 · 9 am New York · broadcast to `ep_vip`

Picture: `share-kit/images/vip-going.png` after the first paragraph, linked like the button.

**Subject:** Who would you bring?

**Preview:** Your own link, ready in a minute.

> You're coming to The Exit Plan as a VIP. Thank you.
>
> I have one small ask before Tuesday. Is there someone you'd like to bring?
>
> I made you a page with your own link, pictures with your name on them, and messages you can send as they are.
>
> [Make my link!]
>
> It takes a minute. Anyone who saves a free seat through your link is counted as yours. [THANK-YOU]
>
> What works best is the simplest thing: send your link to one friend who keeps saying they want something of their own. A real message, not a post.
>
> For them it's free: three live sessions on Zoom, Dec 8, 9 and 10 at noon New York time.
>
> Ana

### 2. Partner invite for new VIPs · automation: tag added `ep_vip` → wait 1 day · turn off Mon Dec 7, 9 am New York

Picture: `share-kit/images/vip-going.png` after the first paragraph.

**Subject:** Bring someone with you

**Preview:** Your link for a friend, ready in a minute.

> You joined The Exit Plan as a VIP yesterday. I'm so glad you're coming.
>
> If there's someone you'd like next to you on Tuesday, I made you a page for that: your own link, a picture with your name on it, and messages ready to send.
>
> [Make my link!]
>
> It takes a minute. Anyone who saves a free seat through your link is counted as yours. [THANK-YOU]
>
> Their seat is free: three live sessions on Zoom, Dec 8 to 10 at noon New York time.
>
> Ana

### 3. Nudge · Fri Dec 4 · 9 am New York · broadcast to `ep_vip` · plain

**Subject:** Who are you bringing on Tuesday?

**Preview:** One message to one friend.

> Who are you bringing on Tuesday?
>
> One message to one friend is enough. Your link and the words are ready for you here.
>
> [Get my link!]
>
> If you've already sent it, thank you.
>
> Ana

### 4. Last call · Mon Dec 7 · 9 am New York · broadcast to `ep_vip` · plain

**Subject:** Tomorrow at noon

**Preview:** One more message, if you have a minute today.

> We go live tomorrow at noon New York time.
>
> If you sent your link to someone, send them a quick "see you tomorrow" today. A message from a friend is often the reminder that gets people there.
>
> Haven't sent it yet? There's still time.
>
> [Get my link!]
>
> See you tomorrow,
>
> Ana

## The prompt for ChatGPT

Copy everything in the box.

```text
You are writing emails for Ana Calin, a newsletter coach, to send from Kit to her VIP buyers. Write in Ana's voice: warm, plain, short sentences, first person, like a note to a friend. No hype, no em dashes, no exclamation marks in subject lines, no emojis in subject lines.

FACTS (use only these, do not invent any numbers, names, results or testimonials):
- The event: The Exit Plan, a free 3-day live workshop on Zoom with Ana Calin. Tue Dec 8, Wed Dec 9, Thu Dec 10, 2026, each day at 12 pm New York.
- Day 1: Find your first readers and give them a reason to choose you.
- Day 2: Choose a product worth building a business around.
- Day 3: From your first sale to steady income.
- Ana's newsletter business went from 12 subscribers to $1.4M.
- The readers of these emails already bought VIP. They are coming for sure.
- The ask: bring one friend. Each VIP has a partner page at https://exitplan.howwegrowtoday.com/partner/?n={{ subscriber.first_name }}
  On it, in a minute, they get their own link, pictures with their name and photo on them (a story, an "I'm going" post, an "I saved you a seat" card for one friend, an email signature) and messages ready to send on WhatsApp, email and Substack.
- Anyone who saves a free seat through their link is counted as theirs.
- [THANK-YOU: leave this exact placeholder in square brackets where the reward would go. Ana will fill it in or delete it.]
- Use {{ subscriber.first_name }} for their first name.

WRITE 4 EMAILS. For each: a subject line (under 45 characters, lowercase is fine), preview text (under 90 characters), and the body (under 120 words). One link per email, the partner page link above, written as a short plain sentence link such as "make your link here". End each with "Ana". Add a P.S. only if it earns its place.

1. PARTNER INVITE, for VIPs who already bought (sent Dec 2). Thank them for being VIP, then ask: is there one person you'd like to bring? Say what the page gives them, and that it takes a minute. The tip that works best: send your link to one friend who keeps saying they want something of their own. A real message, not a post.
2. PARTNER INVITE, for new VIP buyers, sent 1 day after they buy. Same ask, but open with "you just joined" energy. Do not repeat the receipt or the VIP welcome.
3. NUDGE (sent Fri Dec 4): "who are you bringing on Tuesday?" Light and short, under 70 words. Make it feel easy: one message to one friend.
4. LAST CALL (sent Mon Dec 7): we go live tomorrow at 12 pm New York. If they already sent their link, suggest they send a "see you tomorrow" to that friend too, because it helps them actually show up. If not, there's still time today. Under 80 words.

After the 4 emails, give me 2 alternative subject lines for each, and tell me which one you'd pick and why in one line.
```
