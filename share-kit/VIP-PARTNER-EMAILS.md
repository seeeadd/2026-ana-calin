# VIP partner emails and send plan | December 2026

Updated December 2. These are revised drafts and an implementation plan. This file does not mean the emails or automation have been created, tested or scheduled in Kit.

## Send plan

All send times below are New York time (EST). 9 am New York is 10 pm Manila on the same date.

| Email | Target time | Audience |
|---|---|---|
| 1. Current VIP invitation | Wed Dec 2, 9 am | Active subscribers tagged `ep_vip` who have not received a partner invitation. Keep purchases from the previous 24 hours in the new-buyer flow. |
| 2. New VIP invitation | 24 hours after purchase | New `ep_vip` buyers who have not received email 1 or 2. Check eligibility and the cutoff immediately before sending. |
| 3. Reminder | Fri Dec 4, 9 am | VIPs who received an invitation at least 24 hours earlier. |
| 4. Final invitation | Mon Dec 7, 9 am | VIPs who received an invitation at least 24 hours earlier. |

If the first target has passed, use the next suitable slot after the live page, tracking and email preview have been tested. Do not describe a past time as scheduled. Check the existing VIP prep schedule before choosing that slot.

Stop partner invitations at **Dec 7, 9 am New York**, including queued emails. After that, prioritise workshop and VIP attendance messages. Later buyers do not receive reminders that have already been sent.

### Keep the automation small

- New VIP purchase adds `ep_vip`, then waits 24 hours.
- Immediately before the invitation: confirm they still qualify, are subscribed, have not received either invitation, and it is before the cutoff.
- After an invitation is sent, record `ep_partner_invited`. Both invitation versions share this record.
- Make them eligible for partner reminders only after another 24 hours. A temporary `ep_partner_reminder_ready` tag is one implementation option.
- Apply the same sent/eligibility records to recipients of the first broadcast. Do not backfill them into the new-buyer invitation.
- Reminder broadcasts go only to eligible VIPs. Do not infer they shared, joined the partner page or recruited someone from an email click.
- Maximum: one invitation and two reminders per person. Never two partner emails within 24 hours.
- Implement the cutoff in Kit and test a queued subscriber. Stopping new automation entries alone is insufficient if a queued sequence can still send.

## Commission: decision still needed

Ana requested affiliate earnings in Slack, but no amount was found in the recent channel messages. The partner page currently has an empty `COMMISSION` setting.

**Proposal for Ana, not approved terms:** $20 for each referred $67 VIP upgrade. No payment for a free registration. Keep the Lab outside this first offer unless separately agreed and tested.

Before offering that commission, confirm which purchases qualify, how refunds affect it and when partners are paid. Test that the partner code reaches the sale record. Match the approved terms on the partner page and in the emails.

The four bodies below are complete **share-a-free-invitation versions** with no reward placeholder. They must not be presented as the finished paid-affiliate invitation until the reward is agreed.

If Ana approves $20, add this sentence after the CTA in emails 1 and 2, with the full agreed terms available on the partner page:

> If someone joins through your link and buys the $67 VIP upgrade, you earn $20.

If earnings are the reason for the invitation, revise the subject and preview to make that clear after approval. Never send `[THANK-YOU]` to subscribers.

## Link, image and preview setup

- Sender: Ana Calin, `anacalin@howwegrowtoday.com`, using the established sending setup.
- Use one primary CTA: **https://exitplan.howwegrowtoday.com/partner/**. The page asks for their first name, VIP purchase email and chosen code, then generates their sharing link.
- The plain link works without a merge field. Name prefill can be restored after testing names with spaces, accents and ampersands. Do not claim the shared invitation link already exists before they create it.
- Emails 1 and 2 may use `share-kit/images/vip-going.png` after the opening, linked to the same partner page. Maximum one graphic. Emails 3 and 4 stay plain.
- Alt text: “Create your own invitation to The Exit Plan.” The copy must work with images hidden.
- The Notion share kit is Ana's reference. Send VIPs to the partner page, which contains their tools and assets; they do not need the full Notion kit.
- Use the established VIP subject markers, 🥂👑. No em dashes, invented results, guilt, false scarcity or assumptions that every VIP will attend.
- Do not promise that plain text avoids Spam or Promotions. Keep the message useful and easy to act on.

## Revised emails

### 1. Invite for current VIPs | December 2

**Subject:** 🥂👑 Your friend can come for free

**Preview:** Your invitation link, pictures and messages are ready.

Thanks for joining The Exit Plan as a VIP.

Know someone who keeps saying, “I should do something with what I know”?

Bring them. We’ll work on finding readers, choosing what to sell and building income of their own.

[Make my sharing link](https://exitplan.howwegrowtoday.com/partner/)

You’ll get your own link, pictures you can personalise and messages ready to send. Start with one person who came to mind.

Their workshop seat is free. VIP is a separate upgrade.

Dec 8 to 10, at noon New York time. Their local date and time may differ.

Ana

### 2. Invite for new VIPs | 24 hours after purchase

**Subject:** 🥂👑 Who would you do this with?

**Preview:** You’ve joined VIP. Here’s an easy way to invite a friend.

Thanks for joining as a VIP.

If someone came to mind when you signed up for The Exit Plan, invite them along.

Perhaps they’re good at what they do, but still wonder who would pay them for it. That’s a useful place to start.

[Make my sharing link](https://exitplan.howwegrowtoday.com/partner/)

Your page gives you a sharing link, pictures you can personalise and messages you can use. Pick one and send it to them.

The workshop is free. VIP is a separate upgrade.

We meet Dec 8 to 10, at noon New York time. Local dates and times may differ.

Ana

### 3. Reminder | December 4

**Subject:** 🥂👑 Did someone come to mind?

**Preview:** One person who’d find this useful. Their workshop seat is free.

Did someone come to mind when I asked who you’d bring to The Exit Plan?

You can send them something as simple as: “I signed up for this and thought you might like it too.”

[Get my sharing link](https://exitplan.howwegrowtoday.com/partner/)

Your page has pictures and messages if you’d like them.

Already shared it? Thank you.

Ana

### 4. Final invitation | December 7

**Subject:** 🥂👑 Before we start on Dec 8

**Preview:** Still time to invite a friend. Noon New York time.

We start The Exit Plan on Dec 8 at noon New York time. Your local date and time may differ.

There’s still time to bring someone.

[Get my sharing link](https://exitplan.howwegrowtoday.com/partner/)

Already sent it? A simple “Still interested in joining me?” gives them a chance to register before we start.

Their workshop seat is free. Your page has a message ready to send.

Ana


## Before scheduling

1. Check the live partner page loads and can generate a link and the personalised assets.
2. Test the referral path with a clearly labelled test entry: partner code, free registration and qualifying purchase attribution. Confirm where the partner record lands in the Sheet. The current script documentation says it may fall back to VIP review until the Partners tab script is deployed.
3. Confirm the commission decision, then make the page and emails agree.
4. Send previews to the team's test address. Check the destination, mobile layout, image and visible copy.
5. Verify audience exclusions and invitation deduplication. Review the existing VIP prep emails for clashes.
6. Only call the emails “scheduled” once Kit shows the actual schedule. Report the broadcast and sequence links.

## Reference links

- [Partner page](https://exitplan.howwegrowtoday.com/partner/)
- [Ana's share kit](https://theseancanela.notion.site/share-kit-The-Exit-Plan-429c25c1ec5981fea65ee3df24b86882)
- [Ana's affiliate request, November 28](https://afterharvest.slack.com/archives/C0C8D20EQSY/p1795865781799249)
- [Ana's request to send it soon, December 1](https://afterharvest.slack.com/archives/C0C8D20EQSY/p1796129632825689)

## Brief for future revisions

Write as Ana: warm, plain, short, specific, lightly conversational. VIP buyers are the audience. Ask them to invite someone who wants to use their experience to build a newsletter business. Make the friend's free registration distinct from the paid VIP upgrade. Explain the benefit before listing sharing assets.

Keep invitation bodies around 120 words or less, reminders under 80, subjects under 45 characters and previews under 90. Use one primary partner-page link. Preserve New York time and note that local dates may differ. Avoid “you joined yesterday,” unqualified “Tuesday/tomorrow/noon,” guaranteed attendance, and unapproved commissions. Offer one clear action per email.
