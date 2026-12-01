# Offer long (/program/), design cycle 4: Sean's brief (Dec 2, 2026)

Sean also asked that Winnow (the judge) not only fix but think of design improvement ideas for each cycle. His notes,
close to his words:

1. **Sticky header is broken before you scroll**, probably because the timer is too long. Fix it.
2. **The timer should look scary-ish.** Right now it looks too chill.
3. **"Before you decide"**: the choices should read as "real messages that you would send", like **keyboard
   suggestions**. They don't look like that now.
4. **The phone**: he doesn't like the current device. Reference he sent: a real, current Apple device (thin even
   bezel, rounded corners, natural proportions, held in a hand, lock screen 9:41). Make the messaging app **realistic
   AF**: Apple Messages, a little different, a bit branded to Ana.
5. **"Why listen to me on this?"** needs a lot of work and Fladlien visualisation: "make sure to have me give a fuck
   about this section". Add some texture to the background. No postcard/photo card frame for Ana and **no masking
   tape**; use a different photo of her. More design, like the wall of love. Fix the big gap. Better look, better
   animation. It's easy to skip because it's generic. Idea: a graphic per column (Gemini, in a consistent avatar look),
   or a different concept: a notebook, **index cards**.
6. **Everything inside The Exit Lab** is the most important section. Mockups still come later, but fix the design
   and the layout now, and the method's design. "You keep reusing the same old stuff": a **new landscape of Greece**,
   a different part, maybe the **POV from an Airbnb in Greece**. Your People and the other stops need better, more
   specific graphics.
7. **"Step 3, in practice"** looks random, same size as everything: give it its own thing.
8. **The usual way vs The Exit Lab** is too small; he didn't even see it.
9. **The practical details** must be less ignorable.
10. **The horizontal scroll (January)**: a much better design and layout.
11. **"That's the month. It starts Tuesday, January 5."** is anticlimactic: give it the energy of the top.
12. **"It fits in the hours you already have"** is one of his favourites: more action in the calendar, a subtle
    graphic beside Dinner, beside The Exit Lab, on every task; fix the design overall.
13. **"Three ways January can go"** could have more visual potential.

Standards that still hold: the VIP page is the bar; each section its own idea; Ana's painted world (paint engine,
no AI pictures by Claude, Gemini only through Sean); her facts only; no em dashes; sans for numbers; no pops, pulses
or slides beyond the header's live dot.

## Progress (branch claude/quirky-franklin-etidvi; not live until Sean says push)

- Done 1, 2: the header's own countdown (`.lcd`): black split-flap tiles, red seconds, pulsing red dot, red plate on the
  last day; fits at every width; the step track shows numbers, the current step named.
- Done 3, 4: "Before you decide" is an iPhone (`.ip`) with Messages, branded to Ana (avatar ringed in sunflower, sent
  bubbles in her Greek blue, replies on cream with the first line in serif) and an iOS keyboard whose suggestion chips
  (`.im-sg[data-q]`) are the six messages; tap → typed into the field → sent → Ana types → answers; thread scrolls.
- Done 5: "Why listen to me" (`parts/why8.html`, `.x-why`): Ana's real First Class photo, "Everything I'll show you,
  I sold in writing.", four index cards pinned to a dark textured board with painted objects, count-up.
- Next 6: the method as an **island-hopping ferry route seen from an Airbnb terrace** (Ana's Greece, a different
  part): the terrace parapet and bougainvillea in the foreground (start: "You, now"), the sea, three islands as the
  three stops, each with its own specific painted object (Your People: ten invitation letters tied with string; What
  to Sell: one wrapped product with its price tag; Sell It in Writing: a sealed letter going into the blue mailbox), a
  harbour flag "First sale" at the end; the dotted route draws itself.
- Done 6: the method is the view from an Airbnb window (`img/lab/lab-view.webp`, painted; her blue shutters and a
  bougainvillea vine over it), the route hopping three islands with new objects (`lab-invites`, `lab-offer`, `wk5`).
- Done 7: Step 3 in practice is its own folder with a tab (`.rd-ex`), smaller type.
- Done 8, 9: the usual way vs The Exit Lab as two big cards; the practical details as a dark boarding pass.
- Next: 10 January (the horizontal scroll), 11 That's the month, 12 the hours calendar (an icon on every event),
  13 Three ways January can go. Winnow's ideas (a background agent) feed these.
