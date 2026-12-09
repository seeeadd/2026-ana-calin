# Winnow, Dec 7, round 2: the kit as the lead visual on /join, as built

**Verdict:** not yet. PASS after fixes 1 to 3 (about 15 minutes, all CSS or a small patch). The build follows the plan, and the photo is now honest and clean at 1:1.

**Judged how:** real Chromium. Your r2 renders, plus my own measurements at 1440x900, 1280x800, 1024x768, 981, 980, 900, 820x1180, 768, 390x844 and 360x740. I swept widths 900 to 985 one pixel at a time to find the column switch. kit.webp (1600x980) cropped at 1:1 on #FFFCF7. Stills only. Checks run: 1, 3, 6, 11, 14 and 15 (/program).

## Must fix

1. **Wrong breakpoint (my plan said "about 980"; the page goes two-column at 961).** From 961 to 980 the page is in two columns but the swap rule still treats it as one: the kit sits squeezed in the order card (325 wide), and the value card has no kit at all (render: `winnow-kit/r2/w980.png`). Fix in join9.css: `@media (max-width:980px)` becomes `(max-width:960px)`, and the cap query `(min-width:981px)` becomes `(min-width:961px)`. Then re-check 960 and 961.
2. **/program's kit floats.** The floor shading was cleared from the file, but lab9.css:840 sets `.kit9 img{filter:none}`, so on /program the objects hang with no contact (`r2/program-kit.png`). Same correction, every instance: `filter:drop-shadow(0 14px 18px rgba(43,31,18,.14))` there too.
3. **The day pad's wood base, lower left:** the leftover step where the slab was shows as a double edge, with the wood's left side jumping in about 30 px at 1:1 (`winnow-kit/k2_step.png`). Fit one straight line from the base's top-left corner to its bottom-left corner and fill it with the wood above. It is small on the page (3 to 4 px), but this is a cut-out edge, and Sean has rejected cut-outs before ("u didnt do it properly").

## Rulings on the known leftovers

- **Coach phone, about 12% blank above the first timestamp: accept.** A chat app shows a little air between the header and the first message. The thread now fills the screen, with real lines from /join, one home bar and a clipped rounded screen. The empty slab Sean flagged is gone.
- **Pad step:** fix 3 above.

## Checked and passing

- **Order and sizes as planned:** h1, then the kit, then the caption, then the sub. At 1440 the kit runs from 482 to 860 and the caption is one line at about 866, all above the fold. At 1280x800 the 530 cap holds: the kit runs from 460 to 809 and the fold falls on the caption, not on the objects. At 1024x768 the kit (456 wide) ends at 761; the caption wraps to 2 lines just below the fold. Fine.
- **Phone and iPad:** the kit sits in the order card. At 390 it is 318 wide (423 to 661), at 360 it is 288 wide, and at 820 it is 520 wide and centred. The caption wraps to two lines on phone, which is fine. No horizontal overflow at any width (scrollWidth = viewport).
- **One kit per screen:** exactly one of `.v-kit` and `.co-kit` shows at each width, once fix 1 lands. The same URL with `?v=` means one download. Attributes 1600x980, eager, `fetchpriority="high"` on the desktop one.
- **Lower duplicate gone:** the "Here's what you get" band sits on item 01 at 22 px, the same as the bonus band to item 04 (20 and 20 on phone).
- **Collage gone:** no `.jsl` markup or CSS is left.
- **Photo at 1:1:**
  - The Vault box is plain stripe and paper, with no invented words.
  - "The worksheet pack" reads, cut cleanly by the pad.
  - The certificate stand, pad slab and phone ghosts are gone.
  - Every edge is clean on #FFFCF7, apart from fix 3.
- **Six marks:** none added. No ground, card or glow box behind the kit; the only light is a shadow that follows the alpha. The caption is word for word. The alt now says "the computer" (correct).
- **Cold buyer, first screen:** at 1440 and 1280 the left column shows the order and price, the right shows the promise and the whole bundle. On phone you see the headline, then the bundle, then the caption. Achieved.

## Nit (no blocker)

- `.j9-kit` rules at join9.css lines 14 to 16 match no element on any page. Delete them.

## Learnings candidates

1. Find a layout breakpoint by sweeping widths one pixel at a time in the browser, never by eye from a few sizes. My "about 980" put a 20 px band of widths in the wrong state.
2. Removing baked-in floor shading from a shared asset moves the shadow job into every page that uses the file. Check every CSS rule on the file (`filter:none` on /program).
