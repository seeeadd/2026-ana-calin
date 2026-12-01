# Offer long (/program/), design cycle 5: Sean's notes (Dec 2, 2026)

1. **Before you decide**: keep the suggestions on the phone's keyboard, but ALSO put the messages on the left side
   so people can tap one there ("no one's going to navigate that" on the phone alone). Ana's reply text bigger.
2. **Wall of Love**: fix it (he expected a redesign this cycle).
3. **Is this for you**: fix it, with a picture for each one.
4. **The method graphic**: better landscape and animation.
5. **The practical details**: still easy to ignore. Keep the ticket idea, but easier to digest, fun to look at,
   really skimmable.
6. **That's the month (it starts Tue Jan 5)**: more in the background; it's a bit overwhelming.
7. **It fits in the hours you already have**: the graphic not as an icon but as the background of each time block
   (the grey event box); the note can be better too.
8. **Three ways January can go**: make the one, two, three ways better visually.
9. **The SOLD graphic** is depressing: change it.
10. **What it costs**: more visual.
11. **Combine with Jeremy Haynes' sales page** (https://www.jeremyhaynesai.com/): study its structure section by
    section (why each comes first, design, messaging, purpose) and combine what fits into Ana's page, in her own way.

12. **Then Winnow judges everything** against the standard of Ana's landing pages and After Harvest's in general.

## Progress (branch; not live until Sean says push)
- Done 1: the six messages also on the left (`.dm-left button[data-q]`), in sync with the keyboard chips; replies bigger.
- Done 9: no SOLD tag: the first sale is her sunflower (`dk-sunflower`), counted sales are coins (`dk-coin`).
- Done 2: the wall of love is three columns drifting up and down (`.wl-cols`, built in build.py from the same cards),
  stars on every card, pause on hover or tap.
- Done 3: Is this for you: a painted picture beside every line, a blue tick or a grey cross on its corner.
- Next: 4 method landscape + motion, 5 practical details, 6 That's the month background, 7 hours blocks with painted
  backgrounds + the note, 8 three ways, 10 the price more visual, 11 Jeremy's structure (helper teardown), 12 Winnow.
- Done 4: the method's caique sails the route with the scroll; glints; ends inside the shutters.
- Done 5: practical details as eight tickets. Done 6: That's the month calmer, her view faint behind.
- Done 7: calendar blocks with painted backgrounds; the note pinned. Done 8: three ways numbered, own grounds.
- Done 10: price ruler with painted objects. Done 11: Jeremy's pieces (promise note, numbered parts + kicker, week
  chips, price objection headline, two FAQ answers, word-for-word proof wall). Gemini prompts for the fit images:
  assets/offer/GEMINI-fit-prompts.md (img/lab/fit-yes|fit-no slot in when they exist).
- Running 12: Winnow judges the whole page (winnow3/).
