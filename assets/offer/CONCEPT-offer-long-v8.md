# Offer long v8 (`/program/`): the concept, section by section (Dec 2, 2026)

Why v8: Sean rejected v7 the same day: "looks really bad compared to the opt-in, the VIP, the confirmation pages",
"why is it so yellow", "make each section look like its own thing", "don't toggle that, make a roadmap", "this is the
most important page because this is where we will get sales". The bar is the VIP page ("the most perfect VIP page we
have ever built") and the registration page, built from their code (Sean: "go to the code, it's in her own repo ...
make it repeatable").

Sources used: playbook `pages/evolution-ana.md`, `pages/vip-page.md`, `pages/fladlien-on-pages.md` (and Sean's new
rule there: never behind a toggle), the Fladdy repo study (mechanism with progress, the plan three times, the stack
row by row, bonuses each in their own format, the guarantee as an object, objections in pairs, proof as real screens),
`tools/paint/STUDY.md` (Ana's painted world), and the code of `index.html` and `vip/index.html`.

## The one goal

They decide to join The Exit Lab on their own, because they can see it working: who it's for, what they'll do each
day, what they'll have each Sunday, who checks their work, what it costs against what it's worth, and that the risk
is Ana's. No scolding, no fake urgency: the real deadline (Thu Dec 24, 11:59 pm New York) and the real reason
(everyone starts together on Jan 5).

## Rules for the look (from the code of her best pages)

- **Grounds:** her cream `#FFFCF7` base; each section its own subtle ground from her world (stucco, linen, honey,
  gouache sea, a sky), never a yellow wash. Yellow lives on buttons, highlighter bands, small shapes and one sun.
  Pink only for her signature and the "now" state; Greek blue for the live calls.
- **Type:** Instrument Serif headlines with an italic second half, Manrope for reading, every number and price in sans.
  The biggest words carry the belief; the price and labels go small.
- **No repeated section opener.** v7 opened every section with dot label + h2 + lead. v8 varies: centred, left with a
  picture, a title over an object, a title as a question, a title inside the object.
- **Painted in code** with Ana's paint engine (`tools/paint/`), real screens on painted devices where it proves
  something, never AI pictures, never faces we invent.
- **Motion** with GSAP like the VIP page: each picture acts out its line once when seen (1 to 2.5 s), the roadmap
  lines draw with scroll, nothing pops, slides or pulses (one live dot in the header is the exception Sean allowed).
- **One button per section, worded for it**, the sunflower on every button, the price in the button.

## Section by section

| # | Section | Concept (how it's shown) | Fladlien | Ground |
|---|---|---|---|---|
| 0 | **Glass floating header** | The registration header's glass card. Left: Ana's mark + "The Exit Lab" + a "Jan 5 to Feb 1" chip (the Lab logo comes later). Centre: the three steps as one thin track (Your People · What to Sell · Sell It in Writing) that lights up as the page reaches each one. Right: **the time left until doors close**, in the visitor's own time ("Doors close in 21 d 07 h 12 m", a small live dot), and the button "Join, $850 today". Phones: the time and the button only. | mechanism with progress; real scarcity | glass |
| 1 | **Hero** (kept from v6) | Her newsletter post as the hero object ("Your first paying customers, in 30 days."), the 12-subscribers quote, the facts. Restyled to the registration hero: the post on her desk with coffee and the painted kit beside it; proof strip $1.4M · 80,000 readers · 0 sales calls, ever. Under it a **"later on this page" strip**: the roadmap, the January board, the coach, the guarantee card as small blurred tiles. | show the thing; tease | stucco |
| 2 | **"Which one sounds like you?"** | **A message thread.** Six messages they could have sent, as chips: "I don't have time", "Nobody knows who I am", "I don't know what to sell"... Tap one (the first plays on its own): it's sent as their bubble, Ana types, and **her reply** comes back in her voice, naming the week that fixes it and what they'll have by then. A real chat layout (a Substack-style direct message in her colours, her real avatar, read ticks). All six are visible as chips, nothing hidden. | worries and answers in pairs | linen |
| 3 | **The wall of love** | **An animated wall**: two rows that drift slowly in opposite directions (pause on hover or touch), made of three kinds of real proof: the named results (each with **its own painted object**: Jill's mic, Nate's knight, Neera's book, Amaya's mirror, Jessy's hourglass, Marni's two cups, Sharyph's parcel), her readers' real screenshots from `img/wins/`, and readers' notes word for word. Above it, **three results big** (rule of three): $1,500 in a month · $3,500 from one post · an $11k client. Source line: from her Wall of Love and past programs, results vary. | proof is the only noise; three is a pattern | pinboard cream |
| 4 | **The method: three steps, a roadmap** | **A painted road across her island**, from "where you are now" (a laptop on the kitchen table at 10 pm) to "your first sale" (a sold tag on a parcel). Three stops, each a place: **Your People** (the village square, chairs set out), **What to Sell** (a market stall with a price tag), **Sell It in Writing** (the blue mailbox, letters going in). Each stop: the step name big, one line, and a from → to row ("Nobody knows what you're building → 10 real people invited"). Each stop's ring is **half filled: what you did at The Exit Plan**, the rest fills with **what you do in the Lab**. The road draws itself as you scroll. The same three steps become the header track (exposure 2) and the closing recap (exposure 3). | the mechanism, the most designed graphic; the plan three times | a pale sky |
| 5 | **January, on one board** (replaces the toggled weeks) | **All 30 tasks open on one board**, four columns, one per week, in the step colours. On top of each column the same sheet of paper, one state further each week (the VIP storyboard device Sean loved): a list of 10 names → an offer page with a price tag → a sealed sales email → replies coming back and a plan for the next cycle. Under it the day tiles (Day 1 Your Exit Number ... Day 30 Share your result), a Greek-blue **live review call ticket** at the foot of each week, and the week's win stamped across the column ("By January 18, you have something people can buy"). A line runs through the tiles and ticks them as you scroll. No dates on days (Jan 5 to Feb 1 is 28 days for 30 tasks). Phones: one week at a time as a swipe, all four reachable, tasks open. | storyboard; show the plan; countable | honey paper |
| 6 | **Everything you get** (big) | The title huge: **"Everything you get."** Then the whole kit on her table as one still life (laptop with the Lab open, phone with the coach, the call ticket, the bonus box, the guarantee card), each piece labelled by hand. Then one band per part, the VIP item pattern (Nº 01 to 03, alternating sides, index rail): **01 The 30 days** (laptop: "Day 11 · Set your price", the week ticked), **02 Four live review calls** (a Zoom window in Zoom's own blue: Ana's tile and a member's sales email shared and marked by her pen, the Q&A list beside it), **03 Ana AI Coach** (the phone chat checking a sales email, three concrete fixes). Each: what it is, the meta line, what you'll have. | demonstrate every deliverable; one idea per band | white with one shape each |
| 7 | **"I don't have time"** (kept: the hours, three ways to start) | The registration page's "Where are you right now?" pattern: three **painted scenes** (`sit-job`, `sit-self`, `sit-both`) as choice cards; the pick shows her real day (the calendar mock from v6) and changes the button words. | the biggest objection before the price | sand |
| 8 | **Three ways January can go** (kept from v6) | The three lanes, restyled; lane 3 ends "Launched". | his three-options close | cream |
| 9 | **The math** | Her Exit Number calculator, small: income you want ÷ a price = sales a month, shown as **countable sales** (little sold tags) and **$100 notes counted out** like the registration page; "six sales of a $297 offer cover the Lab". | countable numbers | white |
| 10 | **The price, beside her letter** (kept: ruler + receipt) | The VIP pattern: Ana's letter on paper beside the order card. The ruler builds row by row ($67 VIP, $197 Sprint, $1,000 one private session, then $1,500 The Exit Lab), the receipt prints line by line, then the white veil and the price small: $1,500 or 2 × $850. The guarantee seal on the card's corner. | the stack row by row; price small, package big | blush |
| 11 | **Three bonuses, three formats** | **Bonus Vault** as a painted box of labelled folders (Your First $1K After Corporate on top); **The Exit Plan recordings** as the replay player with her real Day 1 to 3 slides as thumbnails; **the worksheet pack** as a printed spiral workbook open on the offer builder. Each: name, what it is, the objection it removes. | each bonus its own format | linen |
| 12 | **First Sale Guarantee** | The signed card as an object (the /join card, painted): the three conditions as a checklist that ticks itself, Feb 28, 2027, "You bring the work. I carry the risk.", her signature writing itself. | risk reversal as an object | stucco |
| 13 | **Doors close Thursday, December 24** (kept from v7) | The December wall calendar with the past days crossed off in New York time, the 24th circled, the reason in one line, and the same live time as the header. | real scarcity | cream |
| 14 | **Is this for you** | One notebook page, ticks on the margin (the registration fit pattern), "Join if" / "Not for you if". | qualify | sand |
| 15 | **Questions** | Her 11 questions as **worry and answer pairs**, all open, two columns, grouped (time, money, "it's too early", "will you see my work", "can I make money"). | objections in pairs | white |
| 16 | **The close** | The recap card: the three steps all ticked (exposure 3), what you get, the total, the price small, one button, her signature; footer with the painted village. Phone buy bar after the hero. | his CTA layout | yellow footer |

## Sean, Dec 2 (later): keep the v6 structure, every section, and fix the design

"Go back to the old offer page ... all of the sections here are really great ideas that I want to keep them all, like
the concept of them, especially the 'everything inside the Exit Lab.' This layout is just chef's kiss, but we just have
to really fix the design." And: "not just the CSS, but the actual look of the page itself: the right amount of visuals,
the right placement of the text, the creativity per section, uniqueness per section."

So v8 follows v6's order and concepts (`/program-v6/`), with Ana's new facts, lifted to the VIP and registration
finish, and Sean's Dec 2 asks placed inside that structure:

| # | v6 section (kept) | v8 |
|---|---|---|
| 0 | sticky bar | the registration glass header: the three steps, the time until doors close, the button |
| 1 | hero: the newsletter post | kept |
| 2 | hook: "My most-liked post made $0." two posts side by side | kept, lifted |
| 3 | (new) | "Which one sounds like you?" as their message and Ana's reply |
| 4 | fit: "Is this for you?" | kept early, Ana's new list, on one notebook page |
| 5 | hinge: "Why listen to me on this." | kept, her real numbers ($1.4M · 80,000 readers · 0 sales calls) |
| 6 | (new) | the wall of love, a painted object per person |
| 7 | inside: "Everything inside The Exit Lab." (chef's kiss) | the same layout, the title bigger, the parts new (30 days, four live review calls, the coach, three bonuses, the guarantee); its method card becomes the three-step roadmap with "the usual way" against the Lab |
| 8 | dec: "Your January", the month moving sideways, a calendar filling | kept as the roadmap for the weeks: one frame per week with all its tasks open, the live call, the win; no toggles |
| 9 | dec-end: "That's the month" | kept, the new outcomes |
| 10 | eve: the hours | kept |
| 11 | ana: "I spent five years not asking." | kept |
| 12 | cross: three ways January can go | kept |
| 13 | (new) | the math, as sales you can count |
| 14 | price: ruler + receipt | kept |
| 15 | (new) | three bonuses, three formats; the First Sale Guarantee, signed |
| 16 | faq: questions beside a reader's quote and the button | kept, answers open |
| 17 | fin: the December calendar, doors close | kept, Thu Dec 24 |

## Needed from Ana or Sean (none block the build)

- The Exit Lab logo (Sean: later). Until then her mark + the name in Instrument Serif.
- Real screenshots for the wall where she has them for the named results (the painted objects stand in).
- Whether the live calls have dates yet (the tickets say "Week 1 · 60 minutes" until they do).
- The open flags from v7: ThriveCart sales don't reach the Sheet or Kit; Day 3 slides still say "All sales are final"
  and close Dec 16; 28 days vs "30 days".

## Order of work

1. Placements (this table) approved by Sean.
2. Build from the VIP and registration code (header, buttons, item bands, order card, letter, fit page, FAQ pairs,
   footer), section by section, sending each as it's done.
3. The paintings (road, stops, board sheet states, kit still life, bonus box, workbook) in `tools/paint/studio-lab.html`.
4. Motion with GSAP, then phones, then Winnow's checklist (J1 to J14) and the Fladlien pass (section table).
