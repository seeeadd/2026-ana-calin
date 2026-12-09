# Judge: the two purchase confirmation headers (Dec 9)

Sean, Dec 9: "what should be the confirmation emails could you also make a graphic for it in ana style winnow idea".
Two emails, one picture each (Flodesk rule: one picture, one button). The header is 600px wide in the email,
rendered at 2x (1200 x 640). The words in the picture are also in the email body, because some inboxes hide images.

The job of the picture: in one glance, "this is my receipt, I'm in, here is what happens next".
The buyer saw the night sea and the paper receipt two minutes ago on the upsell page and the order page,
so the email should look like the same place.

## Email 1: Exit Lab buyers

| # | Concept | For | Against |
|---|---|---|---|
| A | **The paid receipt on the night sea.** Navy sky, the yellow sun on the horizon, the same paper receipt as the upsell page, now stamped PAID: "The Exit Lab, Jan 5 to Feb 1". Left: "You're in." / "Day 1 is Tue Jan 5." | Reads as a receipt instantly. Same look as the order page and upsell page they just used. One date to remember. | Close to the Built For You header (on purpose: they are a pair). |
| B | **A boarding pass**, "Jan 5 to Feb 1", gate "Day 1", torn stub with the sunflower. | Fun, and "a journey" fits 30 days. | A ticket metaphor is new to Ana's world (she never used travel), and a boarding pass says "trip", not "course". Needs more words to read. |
| C | **A wall calendar page** torn to Tue Jan 5 with the sunflower pinned on it. | The date is the hero. | Says "reminder", not "you bought something". No sense of being paid and in. Cream page on cream inbox is flat. |

**Pick: A.** It answers the buyer's first question (did it go through?) with the PAID stamp, and the second
(when do I start?) with one big date. It continues the exact visual they paid on, so it feels like the same
company, not a template. B and C each answer only one of the two questions.

## Email 2: Built For You buyers

| # | Concept | For | Against |
|---|---|---|---|
| A | **The receipt, both lines paid**, on the night sea, stamped PAID. Left: "You direct." / "My team builds." | The same receipt as the upsell they just said yes to, now complete. The headline is the director promise from the page, in four words. | Similar to email 1 (a pair is good: Built For You buyers get both). |
| B | **A director's chair** with "you" on the back, the team's pages laid out in front of it. | Says "director" in a picture. | Needs an illustrated chair we don't have; a drawn one would look clip-art next to Ana's paintings. Pages in front would need mockups of pages that don't exist yet. |
| C | **The call sheet**, the four weeks with the "you" lane ticked. | Shows the plan. | Far too much small text for 600px. A schedule in the header promises dates for the team's work, which we don't have. |

**Pick: A.** Same reason: paid plus what happens next, in four words, in the look they just bought from.
The receipt lists only what the page sells (The Exit Lab, Jan 5 to Feb 1; Built For You, 6 months with me,
Feb to Jul). No price on either receipt, so the picture works for both ways to pay and never shows a
number that could change.

## Rules kept
- Real facts only, all from the live pages: Jan 5 to Feb 1, Tue Jan 5, 6 months with Ana, Feb to Jul.
- No price, no places count, no names, no dates for the team's work.
- Sunflower mark from the Built For You page; Instrument Serif heads, Manrope body; sky #061428 to #14335F, sun #FFD400.
- Smallest text in the picture is 14px at 600 wide. PNGs are pngquant palette files, about 150KB each.

Sources: `tools/emails/confirm/headers.html`, rendered by `tools/emails/confirm/render.js`.
