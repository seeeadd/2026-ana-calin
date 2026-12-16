# Winnow, Dec 16, round 4: /exit-lab/ #inside, cards 1, 2, 4 and 6

Sean, verbatim: "ask winnow for better visuals on each. To know exactly what you do, make the comments UI look more realistic. To give them one thing: the return. I don't know why. I just don't get it. The content should be like a Google Docs UI or something. [...] 4 live reviews with me: better UI. Launch and follow-up: better UI. I think I like the past mockup for Anna AI."

**Verdict:** the current four FAIL against the bar Sean set (Yahya's cards, and band-03 on card 5). They are made-up objects (a tilted paper sheet with a polaroid, a comments card beside a tilted phone frame, a dark "live" panel of grey initials boxes, a tiny Sheet with a round bubble). None reads as a real product at first glance, and Ana appears the same way three times: a tilted rectangle or circle of her stuck on the side. The mock below replaces each with a **real product UI** (Substack comments, Google Docs, Zoom, Gmail). Each is a different product, and Ana sits in a different place in each. Cards 3 (Offer Flow) and 5 (band-03) are untouched.

## How it was judged and built
- Real Chromium (Playwright) on the live local page, http://localhost:8793/exit-lab/, at 1440, 390 and 320 (DPR 2). No repo file was edited.
- The injector replaces the four `<figure>`s via `outerHTML` and changes one caption. Then I took element screenshots.
- Mock files:
  - `/tmp/claude-0/s/060562286461/scratchpad/w7/mock/inject.js` (the injector)
  - `/tmp/claude-0/s/060562286461/scratchpad/w7/mock/inject.css` (all CSS, scoped `#inside .w7*`)
  - `/tmp/claude-0/s/060562286461/scratchpad/w7/mock/run.js` (render + checks)
  - `fig1.html`, `fig2.html`, `fig4.html`, `fig6.html` (the expanded HTML, the same as below)

## Ana, four different ways (plus card 3's title-bar face)
| card | product | where Ana is | size | moving? |
|---|---|---|---|---|
| 1 Finding Your Buyer | Substack comment thread | round screen-recording bubble, bottom-right, with a black stop/pause pill (she is recording a review of your comments) | 56 px circle (48 at 320) | yes, a2 loop |
| 2 Your Offer and Price | Google Docs, Suggesting mode | collaborator avatar with a red ring by Share; her red caret in the text; her suggestion card in the margin | 20 px and 18 px face | no (smallest on purpose) |
| 4 Four Live Reviews | Zoom with screen share | active-speaker tile, top of the right column, yellow speaker border, Zoom name label | about 92x82 px, the biggest Ana of the four | yes, a3 loop |
| 6 Launch and Follow-Up | Gmail inbox search | top email in the list, starred and tinted, with a playing video-reply thumbnail | 26 px avatar plus a 46x30 thumb | yes, a4 loop |

## Per card: what and why

### 1. Finding Your Buyer: Substack comments
- **What it shows:**
  - Comments / Restacks tabs with a "Top" sort.
  - Three comments (Sam 2d, Lena 4d, Priya 1w), each with an initial avatar, a name, the age, the text, and a like row (heart and count, Reply, Share). Sam's row has "1 reply", the nesting cue.
  - The repeated phrase "the gap on my CV" in the yellow highlighter.
- **Why:** this is the real comments fidelity Sean asked for. The point still lands in one look: three people, one question.
- **Ana:** a recording bubble over the page. She is reviewing *your* comments. That is honest, since the readers are the member's, not Ana's. She is smaller than before.
- **Phones:** the figure grows to fit (219 px at 390, 268 at 320). At 320 the last comment gets right padding so the bubble never covers text.

### 2. Your Offer and Price: Google Docs (the paper sheet and "The Return" are gone)
- **Title bar:**
  - doc icon;
  - doc name "Back to Work: my offer";
  - the menu File / Edit / View / Insert / Format / Tools;
  - Ana's avatar and Share.
- **Toolbar:**
  - undo, redo, print;
  - Normal text;
  - B I U, link, comment;
  - a green "Suggesting" chip.
- **The page:**
  - The heading "Your first paid role after a career break" is the offer itself, so no invented product name is needed.
  - "**You get:** your CV rewritten for the role you want, ten applications sent with feedback", followed by a red struck-through suggestion: ", a weekly group call and a private community".
  - "**Price:** $149, six weeks, one payment", with $149 lightly highlighted.
- **Margin:** Ana's suggestion card: her face, "Ana Calin", accept ✓ / reject ×, "Delete: "a weekly group call and a…"", then her note "Keep it to one thing."
- **Why:** Sean asked for exactly this (Google Docs). It shows all three decisions the body names: what they get, what it costs and what you leave out.

### 4. Four Live Reviews With Me: Zoom
- **Top bar:** REC, a green shield, "Live review with Ana", "Week 2 of 4", and a gallery icon.
- **Left:** the member's shared screen:
  - Zoom's green "You are screen sharing" bar with a red "Stop Share";
  - the member's sales page: "Back to Work" nav with a Join button, the headline "Your first paid role after a career break.", one line of what they get, and a yellow "Join for $149" button;
  - Ana's red hand-drawn annotation loop around the button (Zoom's annotate tool).
- **Right:** three tiles: Ana (playing, yellow speaker border, mic on), You (muted), Dana (muted).
- **Bottom:** Zoom's control bar: mic off, video, participants, chat, a green Share, record, reactions, and a red End.
- **Why:** this is the most product-real card of the six, at Yahya's level. It also shows what the call does: you share the bit you're stuck on and she marks it.

### 6. Launch and Follow-Up: Gmail
- **Top:** Gmail's search pill, holding the launch email's subject "Back to Work is open", and a "You" avatar.
- **Rows:**
  - Ana's email, starred: "Answer Jo first. She's ready to pay." with a video-reply thumbnail;
  - Jo, unread: "Yes. Where do I pay?";
  - Sam, read: "Is it live or recorded?";
  - Lena, unread: "Can I start in March?"
- Read and unread rows are told apart the way Gmail does it: bold on white versus grey-blue.
- **Why:** "send it to real people and read what comes back" is literally an inbox of replies. It is a different product from the Sheet, which the timeline's week 4 sits close to. The reply lines are the same ones already approved on the current Sheet card.

## Exact HTML per figure
Each replaces the card's current `<figure>`. The videos use the site's `ofv` lazy pattern, and `ofv.js` is already loaded on /exit-lab/.

Card 1:
```html
<figure class="w7 w7-cm" aria-hidden="true"><div class="tabs"><b>Comments</b><span>Restacks</span><em>Top <svg class="w7i dn" viewBox="0 0 24 24" aria-hidden="true"><path d="m15 18-6-6 6-6"></path></svg></em></div><div class="c"><i class="av" style="background:#7A8F6A">S</i><div class="bd"><p class="nm">Sam <span>2d</span></p><p class="tx">How do I explain <mark>the gap on my CV</mark>?</p><p class="ac"><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7Z"></path></svg><span>4</span><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"></path></svg><span>Reply</span><span class="mr"><svg class="w7i dn" viewBox="0 0 24 24" aria-hidden="true"><path d="m15 18-6-6 6-6"></path></svg>1 reply</span></p></div></div><div class="c"><i class="av" style="background:#B9785A">L</i><div class="bd"><p class="nm">Lena <span>4d</span></p><p class="tx">What do I write for <mark>the gap on my CV</mark>?</p><p class="ac"><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7Z"></path></svg><span>2</span><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"></path></svg><span>Reply</span><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8"></path><path d="m16 6-4-4-4 4"></path><path d="M12 2v13"></path></svg><span>Share</span></p></div></div><div class="c"><i class="av" style="background:#6C7FA8">P</i><div class="bd"><p class="nm">Priya <span>1w</span></p><p class="tx">Any tips for <mark>the gap on my CV</mark>?</p><p class="ac"><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7Z"></path></svg><span>3</span><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"></path></svg><span>Reply</span><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8"></path><path d="m16 6-4-4-4 4"></path><path d="M12 2v13"></path></svg><span>Share</span></p></div></div><span class="lm"><video class="ofv" muted="" loop="" playsinline="" preload="none" width="360" height="380" poster="../img/lab/ana-loop/a2.jpg" data-src="../img/lab/ana-loop/a2.mp4"></video></span><span class="lmc"><i class="st"></i><i class="pa"></i></span></figure>
```
Card 2:
```html
<figure class="w7 w7-doc" aria-hidden="true"><div class="hd"><svg class="di" viewBox="0 0 14 19"><path d="M9 0H1.5A1.5 1.5 0 0 0 0 1.5v16A1.5 1.5 0 0 0 1.5 19h11a1.5 1.5 0 0 0 1.5-1.5V5z" fill="#4285F4"></path><path d="M9 0v5h5z" fill="#A1C2FA"></path><path d="M3.5 9h7M3.5 11.5h7M3.5 14h4.5" stroke="#fff" stroke-width="1.3"></path></svg><div class="tt"><b>Back to Work: my offer</b><p class="mn"><span>File</span><span>Edit</span><span>View</span><span>Insert</span><span>Format</span><span>Tools</span></p></div><img class="fc" src="../img/real/ana-face.webp" alt="" width="40" height="40" loading="lazy"><span class="shr">Share</span></div><div class="tb"><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M9 14 4 9l5-5"></path><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"></path></svg><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="m15 14 5-5-5-5"></path><path d="M20 9H9.5a5.5 5.5 0 0 0 0 11H13"></path></svg><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9V2h12v7"></path><rect x="6" y="14" width="12" height="8" rx="1"></rect><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"></path></svg><i class="sep"></i><span class="dd">Normal text</span><i class="sep"></i><b class="fm">B</b><b class="fm i">I</b><b class="fm u">U</b><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"></path><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"></path></svg><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2Z"></path><path d="M12 7v6M9 10h6"></path></svg><span class="mode"><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M21.2 6.8a2.8 2.8 0 0 0-4-4L3.8 16.2a2 2 0 0 0-.5.8l-1.3 4.4a.5.5 0 0 0 .6.6l4.4-1.3a2 2 0 0 0 .8-.5Z"></path></svg>Suggesting</span></div><div class="ws"><div class="pg"><p class="h1">Your first paid role after a career break</p><p><b>You get:</b> your CV rewritten for the role you want, ten applications sent with feedback<del>, a weekly group call and a private community</del><span class="cur"></span></p><p><b>Price:</b> <span class="pr">$149</span>, six weeks, one payment</p></div><div class="sg"><p class="who"><img class="fc" src="../img/real/ana-face.webp" alt="" width="40" height="40" loading="lazy"><b>Ana Calin</b><span class="ok"><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"></path></svg></span><span class="no"><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"></path></svg></span></p><p class="dl">Delete: <del>“a weekly group call and a…”</del></p><p class="nt">Keep it to one thing.</p></div></div></figure>
```
Card 4:
```html
<figure class="w7 w7-zm" aria-hidden="true"><div class="top"><span class="rec"><i></i>REC</span><span class="sh"><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M20 13c0 5-3.5 7.5-7.7 9a1 1 0 0 1-.6 0C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.2-2.7a1.2 1.2 0 0 1 1.6 0C14.5 3.8 17 5 19 5a1 1 0 0 1 1 1Z"></path></svg></span><b>Live review with Ana</b><span class="wk">Week 2 of 4</span><svg class="w7i gr" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1"></rect><rect x="14" y="3" width="7" height="7" rx="1"></rect><rect x="3" y="14" width="7" height="7" rx="1"></rect><rect x="14" y="14" width="7" height="7" rx="1"></rect></svg></div><div class="bd"><div class="scr"><p class="bn"><i></i>You are screen sharing<span>Stop Share</span></p><div class="pg"><p class="nv"><b>Back to Work</b><span>Join</span></p><p class="hl">Your first paid role after a career break.</p><p class="sb">Your CV rewritten for the role you want. Ten applications, sent with feedback.</p><p class="cw"><span class="cta">Join for $149</span><svg class="ann" viewBox="0 0 100 40" preserveAspectRatio="none"><path d="M18 6C40 0 84 1 95 12s-4 24-40 25S2 33 4 20 30 4 52 5" fill="none" stroke="#E0322B" stroke-width="2.2" stroke-linecap="round" vector-effect="non-scaling-stroke"></path></svg></p></div></div><div class="tl"><div class="t sp"><video class="ofv" muted="" loop="" playsinline="" preload="none" width="360" height="380" poster="../img/lab/ana-loop/a3.jpg" data-src="../img/lab/ana-loop/a3.mp4"></video><span class="nm"><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="2" width="6" height="12" rx="3"></rect><path d="M19 10v1a7 7 0 0 1-14 0v-1M12 18v4"></path></svg>Ana Calin</span></div><div class="t"><i style="background:#B9785A">Y</i><span class="nm"><svg class="w7i off" viewBox="0 0 24 24" aria-hidden="true"><path d="m2 2 20 20"></path><path d="M18.9 13.4A7 7 0 0 0 19 12v-2M5 10v2a7 7 0 0 0 12 5"></path><path d="M15 9.3V5a3 3 0 0 0-5.7-1.3M9 9v3a3 3 0 0 0 5.1 2.1M12 19v3"></path></svg>You</span></div><div class="t"><i style="background:#6C7FA8">DT</i><span class="nm"><svg class="w7i off" viewBox="0 0 24 24" aria-hidden="true"><path d="m2 2 20 20"></path><path d="M18.9 13.4A7 7 0 0 0 19 12v-2M5 10v2a7 7 0 0 0 12 5"></path><path d="M15 9.3V5a3 3 0 0 0-5.7-1.3M9 9v3a3 3 0 0 0 5.1 2.1M12 19v3"></path></svg>Dana</span></div></div></div><div class="ctl"><span><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="m2 2 20 20"></path><path d="M18.9 13.4A7 7 0 0 0 19 12v-2M5 10v2a7 7 0 0 0 12 5"></path><path d="M15 9.3V5a3 3 0 0 0-5.7-1.3M9 9v3a3 3 0 0 0 5.1 2.1M12 19v3"></path></svg></span><span><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="m16 13 5.2 3.5a.5.5 0 0 0 .8-.4V7.9a.5.5 0 0 0-.8-.4L16 11"></path><rect x="2" y="6" width="14" height="12" rx="2"></rect></svg></span><span><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"></path></svg></span><span><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2Z"></path></svg></span><span class="on"><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="m17 8-5-5-5 5"></path><path d="M12 3v12"></path><rect x="3" y="15" width="18" height="6" rx="2"></rect></svg></span><span><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"></circle><circle cx="12" cy="12" r="4" fill="currentColor"></circle></svg></span><span><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10"></circle><path d="M8 14s1.5 2 4 2 4-2 4-2M9 9h.01M15 9h.01"></path></svg></span><b>End</b></div></figure>
```
Card 6:
```html
<figure class="w7 w7-gm" aria-hidden="true"><div class="top"><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"></path></svg><div class="srch"><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="m21 21-4.3-4.3"></path></svg><span>Back to Work is open</span><svg class="w7i " viewBox="0 0 24 24" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"></path></svg></div><i class="me">You</i></div><div class="r ana un"><span class="av"><img class="fc" src="../img/real/ana-face.webp" alt="" width="40" height="40" loading="lazy"></span><div class="bd"><p class="l1"><b>Ana Calin</b><svg class="w7i stt" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5L2.5 9.4l6.6-.9z"></path></svg><span>10:12 AM</span></p><p class="l2">Answer Jo first. She’s ready to pay.</p></div><span class="th"><video class="ofv" muted="" loop="" playsinline="" preload="none" width="360" height="380" poster="../img/lab/ana-loop/a4.jpg" data-src="../img/lab/ana-loop/a4.mp4"></video><svg class="w7i pl" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"></path></svg></span></div><div class="r un"><i class="av" style="background:#8A6FA8">J</i><div class="bd"><p class="l1"><b>Jo</b><span>9:47 AM</span></p><p class="l2">Yes. Where do I pay?</p></div></div><div class="r"><i class="av" style="background:#7A8F6A">S</i><div class="bd"><p class="l1"><b>Sam</b><span>9:30 AM</span></p><p class="l2">Is it live or recorded?</p></div></div><div class="r un"><i class="av" style="background:#B9785A">L</i><div class="bd"><p class="l1"><b>Lena</b><span>8:58 AM</span></p><p class="l2">Can I start in March?</p></div></div></figure>
```
Card 6 caption changes to: `<p class="w6-cap">Example: the replies to your launch email</p>`

**CSS:** `/tmp/claude-0/s/060562286461/scratchpad/w7/mock/inject.css`. Append it as-is to the end of `assets/lab11.css`. Order matters, because the phone blocks at the bottom override the earlier ones. Once the four old figures are gone, the old `.w6-reel`, `.w6-paper`, `.w6-live`, `.w6-gs` rules can be deleted.

**Builder traps found while mocking:**
1. `.ic` is already a class on this page: a lined card with `padding:26px 22px; min-height:186px`. That is why the icons use `.w7i`.
2. `.sr` is taken, probably screen-reader-only, and hid the Gmail search. Hence `.srch`.
3. `.xr-six li` styles every `li` inside a figure, so the mock uses no `li`.
4. `.xr-six figure img` forces 100% size and `object-fit:cover`. The face images override it with `!important`.

## New copy lines (for Sean to veto)
Everything else is reused from the page or from approved art. These are new:
1. Card 1: the "Comments", "Restacks", "Top" tabs; the ages "2d / 4d / 1w"; the like counts "4 / 2 / 3"; "1 reply".
2. Card 2:
   - the doc name "Back to Work: my offer";
   - the labels "You get:" and "Price:";
   - the suggestion ", a weekly group call and a private community" (the same two cuts as the old sheet);
   - Ana's note **"Keep it to one thing."**
3. Card 4: "Live review with Ana" and "Week 2 of 4" are reused from the current card; "Dana" as a participant name and the UI label "You are screen sharing / Stop Share" are new.
4. Card 6:
   - the launch subject **"Back to Work is open"**;
   - Ana's email **"Answer Jo first. She's ready to pay."**;
   - the times "10:12 AM / 9:47 AM / 9:30 AM / 8:58 AM";
   - the new caption **"Example: the replies to your launch email"**.
- All names are the page's example people (Sam, Lena, Priya, Dana, Jo). The only price is the example's own $149. There are no Ana revenue or reader numbers, and no testimonials.

## Checks run
- **Overflow:** a script walked every element in the four figures at 1440, 390 and 320. Nothing crosses the figure's edges, and no text is clipped. Page horizontal overflow is 0 at all three widths.
  - The only ellipsis is Google Docs truncating the doc title at 320 ("Back to Work: my…"), which is how Docs behaves.
- **Sizes:**
  - Figures are 326x210 at 1440.
  - At 390 they are 296 wide: cards 4 and 6 stay at 210 (Gmail is auto, 214); cards 1 and 2 grow to fit (219 and 236).
  - At 320 the figure is actually **226 px wide**, not 270. Narrow rules hide secondary chrome there: print, link and comment icons, "Normal text", "Stop Share", the subline on the shared page, the Gmail star. The Docs suggestion card moves below the page.
- **Smallest text:** 8.5 px (Zoom tile name labels, which are that small in Zoom too). Body text inside the mocks is 10 to 12.5 px.
- **Em dashes:** none in the four figures, the captions, inject.js or inject.css (grep for U+2014 is 0).
- **Ana:** four products and four placements (table above), with three of the four moving.

## Screenshots
`/tmp/claude-0/s/060562286461/scratchpad/w7/mock/`
- `m-card1-1440.png`, `m-card1-390.png`, `m-card1-320.png` (and the same for card2, card4, card6)
- `m-inside-1440.png`, `m-inside-390.png` (the full section)
