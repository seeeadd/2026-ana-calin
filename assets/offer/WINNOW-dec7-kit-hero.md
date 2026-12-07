# Winnow, Dec 7: the kit photo as the lead visual on /join (round 1, a plan)

Judge: Winnow. Claude builds and decides; Sean's words win. Sean's decision is made: "go with winnow on the kit mockup".

**Read:** winnow.md, ledger parts 1 to 3, BAR.md, CRAFT_METHOD.md, feedback-log (newest 40), clients/ana-calin.md, my Dec 5 plan.
**Judged how:** real Chromium on file:///join/index.html at 1440x900, 1280x800, 1024, 820x1180 (2x) and 390x844 (2x). Measured boxes by script, then built the pick live in the DOM (no file edits) and screenshotted it: `scratchpad/winnow-kit/planB-1440.png`, `-1280`, `-820`, `-390`. kit.webp cropped at 1:1 on the card's own colour (#FFFCF7). Stills only; no motion involved.
**Checks run:** 1 (real browser), 3 (edges, alpha margins measured: 16 px clear on all four sides), 6 (template count), 11 (six marks), 14 (copy traced: caption and thread lines already on the page), 15 (every instance: /program uses the same kit.webp).

**Verdict:** not yet. PASS after fixes 1 to 6. The decision is right: the bundle tells a cold buyer "this is a lot of real stuff" in one look; the collage told them "a to-do list and a chat".

## Measured today

| viewport | layout | right card | text column | h1 bottom | collage | lower kit |
|---|---|---|---|---|---|---|
| 1440x900 | two columns | x 671, 641 wide | 577 | 462 | 625 to 1155 (fold cuts it at 900) | y 1421, 577x370 |
| 1280x800 | two columns | x 591, 641 | 577 | 441 | 604 to 1134 (196 px seen) | y 1400 |
| 1024 | two columns (from about 980) | 520 | about 460 | 418 | | |
| 820x1180 | one column, order first | starts y 1376 | 700 | | | |
| 390x844 | one column, order first | starts y 1610 | 318 | | 318x199 | y 2553 |

On phone and iPad the value card is never in the first screen: the first thing seen is the order card.

## Candidates

- **A. Swap in place** (h1, sub, kit, host). At 1440 the fold cuts the bottom 92 px of the photo; at 1280 only half shows. The sub (122 px) sits between promise and proof. Rejected.
- **B. Kit right under the h1, sub moves below it** (h1, kit, caption, sub, host). At 1440: kit 482 to 852, caption 858 to 877, all above the fold beside the order card. At 1280: kit 460 to 830 (fold on the stand bases, fixed below). The h1 makes the promise, the picture proves it at once, the sub then reads as the picture's key. **Pick.**
- **C. Kit as a stage at the card top, above the kicker.** Pushes the h1 to about 720 at 1280x800, half under the fold; a checkout's right column must still say what this is in words. Rejected.

**Phones and iPads (one column):** the value card starts at 1376 (iPad) and 1610 (phone), so B alone changes nothing there. Pick: the kit sits **in the order card**, after `.co-sub` and before the `.rl` product row, like a product photo on a real checkout's order summary (the sourcing ladder: real checkouts). Built live: phone kit 423 to 671 with the caption at 634, iPad 368 to 727. Cost: the pay toggle moves down 264 px on phone (861 to 1125; it was already below the fold) and 375 px on iPad (still above the 1180 fold). If Sean says the order card stays untouched, fallback: B's order inside the value card on phones too.

**One appearance per viewport:** two figures with the same src (one download): `.v-kit` in the value card (shown from the split breakpoint up, about 980) and `.co-kit` in the order card (shown below it). Never both on one screen.

## The build (CSS-level)

1. **Delete the collage** (`.value-shot` and `.jsl` markup, join/index.html lines 80 to 91) **and its CSS** (join-lab.css 332 to 364, 495 to 496). Nothing from it survives: the kit's phone is the coach, item 03 is the coach card with the AI stars. One coach picture per screen.
2. **Desktop figure `.v-kit`**, placed right after `.value-h1`: `margin:20px 0 22px; width:100%` (577 at 1440 and 1280, about 460 at 1024). Left edge on the h1's left edge (703 at 1440); no bleed into the card's 30 px padding (nothing touches the border). Under `@media (min-width:<split bp>) and (max-height:820px)`: `max-width:530px` (337 tall, ends about 797 at 1280x800, so the fold falls on the caption, not on the objects).
3. **Ground:** none. The card's own #FFFCF7 is the ground. No panel, no rounded cream card, no tint, no sea, no glow box (Sean: a glow follows the shape, never a box). **Shadow:** only after fix 5, `filter:drop-shadow(0 14px 18px rgba(43,31,18,.14))` on the img, so it follows the alpha.
4. **Caption, kept word for word** (it is the truth line: nothing ships in a box): "Shown as objects so you can see it all at once. Everything in The Exit Lab is online." 13px, line-height 1.45, `--ink2`, centred, `margin-top:6px`. One line at 577; two lines on phone.
5. **Img attributes:** `width="1600" height="1028"` (the file is 1028 tall, not 1046), drop `loading="lazy"` on both, `fetchpriority="high"` on the desktop one, `decoding="async"`. Keep the alt.
6. **Order card figure `.co-kit`** (below the split bp): `margin:14px auto 18px; max-width:520px` (318 on phone, 520 centred on iPad), same caption at 13px, then the existing `.rl` rule line follows.
7. **Lower duplicate:** delete `figure.get-kit` and its CSS (join9.css 155 to 157). The band "The Exit Lab. Here's what you get" then sits on item 01 at 22 px, the same gap as the bonus band to item 04 (measured: both 22). Nothing else moves.
8. **Card length:** the value card gets about 570 px shorter at 1440 (530 collage + 38 margins + the 439 lower kit out, 437 in). Re-check that the order column's bottom note still ends above the host card's band, no sticky overlap.

## Fixes to the photo itself (it now leads, so it is judged at 1:1; same file on /program, fix once)

1. **Invented copy on the blue Vault box:** "SALES, SYSTEMS & EXIT STRATEGIES FOR THE MODERN ENTREPRENEUR" on the striped band, plus garbled vertical text on the box's right side and a fragment under the label. This is the line the Dec 7 log names as Gemini's invention. Wipe to plain stripe and paper (boxpatch.py); do not reprint new words.
2. **Ghost floor patches** (the Dec 7 "white floor patches" fault again): a beige see-through copy of the certificate stand under it, a white slab under the day pad, a grey smear under the phone. On cream they read as dirt. Trim to each object's measured edge (cut.py), then add the shadow in build step 3.
3. **The coach phone's empty top:** header, then about 45% blank white, then three bubbles at the bottom. Same fault as the collage phone Sean asked about, so this is the fix he asked for. Re-warp the screen (warp.py, four corners measured on the original at 3x) with the thread starting under the header: the Day 3 thread ("Is my reader too broad?..." / "Narrow it..." / "That's her. Writing it down.") then the invitation thread already on /join ("Is this clear?..." / "Nearly. Say what they get." / "Try: ..." / "Sending it now."). Only lines already on the page; trim from the end if they don't fit at a size that reads as bubbles.
4. **Garbled title on the workbook:** "The worksh" then broken glyphs where the day pad cuts it. Redraw the real "eet" from the design (fixtext.py) so the pad cleanly covers a real word.
5. Re-check every cut-out edge at 2x on #FFFCF7 after 1 to 4, edge by edge (the Dec 7 rule).
6. Then re-export one 1600w file; /program's `kit9` figure picks it up. Judge both pages.

## AI-look and checks on the pick

- Six marks: none added. The kicker pill, byline and h1 are approved and unchanged. No card, eyebrow, bar or connector around the photo. The collage's caps "DAY 3 · MY READER" leaves with it.
- One dramatic element: the kit; the h1 is the heading above it, the host card stays dark and smaller. Not two competing.
- Template count: the kit appears once per viewport (was twice per page).
- Truth: no new words. The caption and every thread line exist on the page today.

## Cold buyer test (first screen)

They must get: what this is (a January programme with Ana), what's inside, what it costs, how to pay. Today at 1440 the left says it in a list and the right shows a to-do card. With B: left = the order and price, right = "Build one offer you own. With me, in January." plus the whole bundle, at 1440 complete, at 1280 with the caption just below the fold. Phone: headline, then the bundle, then the product row starts at the fold. Achieved on all four, once the photo fixes land.

## Only Sean decides

- The kit inside the order card on phones and iPads (moves the pay toggle down 264 px on phone). Default: yes. Fallback: kit tops the value card there too.

## Learnings candidates

1. When a picture is promoted to lead, re-judge the asset at 1:1 as the hero: kit.webp passed as a lower, smaller figure with invented box copy and floor ghosts still in it (this round).
2. On single-column checkouts the right column is never the first screen: plan the lead visual per breakpoint, not per column (measured: value card at y 1610 on iPhone).
3. A "fix the cutout" note applies to every picture of the same object: the collage phone and the kit phone had the same empty top.
