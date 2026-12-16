# Winnow, Dec 16, round 5: /exit-lab/ #weeks, the five timeline mockups

Sean, verbatim: "better mockups", "incomplete mockup" (about week 4: the "Last call: The Return closes tonight" post with a phone over it, cut off at the bottom, and a green blob half visible).

**Verdict on the current five: FAIL.**
- Weeks 1, 3 and 4 are cut off by the frame. Week 1's phone is cut off at the bottom. Week 3's checkout ends on an email field. Week 4's phone and post run off the bottom, with a green blob showing.
- Week 2 is plain, and it is an inbox, the same kind as the six-ways card 6 (Gmail).
- Week 5 is a toy card over the painting, not a newsletter.
- "The Return" appears twice (weeks 2 and 4), and Sean doesn't understand the name.

**The fix:** five different product screens, each one complete inside its frame. Each screen shows the step its heading promises. None of them repeats a six-ways screen (Substack comments, Google Docs, Zoom, Gmail inbox, Offer Flow, the coach phone). "The Return" is gone. The offer is "Your first paid role after a career break", sold by the newsletter "Back to Work", as in round 4.

## How it was judged and built
- Real Chromium (Playwright) on http://localhost:8793/exit-lab/ at 1440, 390 and 320 (DPR 2). No repo file was edited.
- The injector replaces only each step's `<figure>`. The `li`, its numbered dot (`li:before`) and `.xr-tl-c` are untouched, so lab11.js's light-up (`tl-js`, `li.lit`, `--tlp`) works as before.
- For the screenshots only, the not-yet-lit fade is turned off, so every picture shows at full strength.
- Files in `/tmp/claude-0/s/060562286461/scratchpad/w8/mock/`:
  - `inject.js`: the injector
  - `inject.css`: all CSS, scoped `#weeks .w8*`
  - `run.js`: renders the shots and runs the checks
  - `fig-wk1.html` to `fig-wk5.html`: the expanded HTML, the same as below

## The five screens
| step | screen | what it proves | Ana |
|---|---|---|---|
| 1 Who it's for | **Google Calendar, week view**, Tue 5 to Fri 8 Jan 2027 | the calls are booked: "Call: Sam", "Call: Lena", "Call: Priya", plus "Task 1: pick a problem", the all-day "Exit Lab: Day 1", Friday's "Notes: what they said", and the red now-line on Tuesday | no |
| 2 What it costs | **"Add a product" panel in a checkout tool** (Stripe-like, espresso Save button) | the name "Your first paid role after a career break", what they get (two ticked lines), Pricing "One payment" picked over "Payment plan", Amount "$149.00 USD" highlighted, and the hint "Six weeks, one payment" | no |
| 3 Written, and it's out | **an email tool's broadcast screen** (Kit-like): New broadcast, DRAFT, Preview, a yellow "Send now" | "To: Asked about the CV gap" (the readers from six-ways card 1), the subject "Back to Work is open" (the same subject card 6's replies answer), and the email itself with a "Join for $149" button to the page | no |
| 4 Learn from replies | **Google Forms, Responses tab**, themed espresso and cream | "Back to Work: week 1 check-in", 3 responses, "What do you still want to ask?", with Sam, Lena and Priya's questions: interview answers, cover letter, follow-up | no |
| 5 February | **the How We Grow newsletter, February issue** | the masthead (real wordmark) with Ana's byline (face and name); the painted sea as the issue's header art, with a "★ Featured launch" pill; the feature row with the "B" cover tile, "Back to Work", "by you, a member of The Exit Lab", the offer line and a "See the offer →" button | yes: the byline, because it is her newsletter |

**Why these:**
- **Step 1:** "talk to the people who have it" is shown as calls in a calendar, not a task page. This also ends the third browser-plus-phone combo on the page.
- **Step 2:** "what they'll get, what you'll charge" is literally the form where you type both.
- **Step 3:** "your sales email goes to real people" is the send screen. Sending is a different moment from card 6's inbox of replies, and the shared subject line ties the two together.
- **Step 4:** "see what people asked" is the responses to the member's own check-in form.
- **Step 5:** the coordinator's brief: keep the February feature idea and make it a real newsletter.
- **Ana:** only on step 5, where she belongs. The brief said she isn't required on every step, and the six-ways cards already carry her.

## Exact HTML per figure
Each replaces the step's current `<figure>` (week 5's `figure.xr-tl-mail` included). No `li` is used inside; every inner class is `q-*`, since the page already uses `.ic`, `.sr`, `.btn`, `.tag` and others.

Week 1:
```html
<figure class="w8 w8-cal" aria-hidden="true"><div class="q-hd"><svg class="q-i " viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"></path></svg><span class="q-cl"><i>5</i></span><b class="q-nm">Calendar</b><span class="q-td">Today</span><svg class="q-i q-nv" viewBox="0 0 24 24" aria-hidden="true"><path d="m15 18-6-6 6-6"></path></svg><svg class="q-i q-nv" viewBox="0 0 24 24" aria-hidden="true"><path d="m9 18 6-6-6-6"></path></svg><b class="q-mo">January 2027</b><span class="q-vw">Week<svg class="q-i " viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"></path></svg></span></div><div class="q-gr"> <div class="q-row q-days"><span class="q-g"></span><div class="q-now"><small>TUE</small><b>5</b></div><div><small>WED</small><b>6</b></div><div><small>THU</small><b>7</b></div><div class="q-fri"><small>FRI</small><b>8</b></div></div> <div class="q-row q-ad"><span class="q-g"></span><div><span class="q-chip"><span class="q-x">Exit Lab: </span>Day 1</span></div><div></div><div></div><div class="q-fri"></div></div> <div class="q-row q-bd"><span class="q-g"><i>9 AM</i><i>10 AM</i><i>11 AM</i><i>12 PM</i></span>  <div><span class="q-ev q-task" style="top:12.5%;height:25%"><b>Task 1: pick a problem</b></span><span class="q-line" style="top:60%"></span></div>  <div><span class="q-ev q-call" style="top:25%;height:12.5%"><b>Call: Sam</b></span></div>  <div><span class="q-ev q-call" style="top:0%;height:12.5%"><b>Call: Lena</b></span><span class="q-ev q-call" style="top:62.5%;height:12.5%"><b>Call: Priya</b></span></div>  <div class="q-fri"><span class="q-ev q-call q-dn" style="top:37.5%;height:18%"><b>Notes: what they said</b></span></div> </div></div></figure>
```
Week 2:
```html
<figure class="w8 w8-prd" aria-hidden="true"><div class="q-hd"><svg class="q-i " viewBox="0 0 24 24" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"></path></svg><b>Add a product</b><span class="q-cn">Cancel</span><span class="q-sv">Save product</span></div><div class="q-bd"> <div class="q-l">  <p class="q-lb">Name</p><p class="q-in">Your first paid role after a career break</p>  <p class="q-lb">What they get</p><p class="q-in q-ta"><span><svg class="q-i " viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"></path></svg>Your CV rewritten for the role you want</span><span><svg class="q-i " viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"></path></svg>Ten applications, sent with feedback</span></p> </div> <div class="q-r">  <p class="q-lb">Pricing</p><p class="q-seg"><b>One payment</b><span>Payment plan</span></p>  <p class="q-lb">Amount</p><p class="q-in q-amt"><span>$</span><b>149.00</b><em>USD</em></p>  <p class="q-hint">Six weeks, one payment</p> </div></div></figure>
```
Week 3:
```html
<figure class="w8 w8-kit" aria-hidden="true"><div class="q-hd"><span class="q-bc">Broadcasts</span><svg class="q-i " viewBox="0 0 24 24" aria-hidden="true"><path d="m9 18 6-6-6-6"></path></svg><b>New broadcast</b><span class="q-dr">Draft</span><span class="q-pv"><svg class="q-i " viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12Z"></path><circle cx="12" cy="12" r="3"></circle></svg>Preview</span><span class="q-snd"><svg class="q-i " viewBox="0 0 24 24" aria-hidden="true"><path d="M14.5 21.7a.5.5 0 0 0 .9 0L22 2.6a.5.5 0 0 0-.6-.6L2.3 8.6a.5.5 0 0 0 0 .9l7.9 3.2a2 2 0 0 1 1.1 1.1z"></path><path d="m21.9 2.1-10.9 10.9"></path></svg>Send now</span></div><div class="q-meta"><p><span>To</span><i><svg class="q-i " viewBox="0 0 24 24" aria-hidden="true"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"></path></svg>Asked about the CV gap</i></p><p><span>Subject</span><b>Back to Work is open</b></p></div><div class="q-cv"><div class="q-em"> <p class="q-t">You asked me how to explain the gap on your CV. I made the plan for it.</p> <p class="q-h">Your first paid role after a career break</p> <p class="q-s">Your CV rewritten for the role you want. Ten applications, sent with feedback. Six weeks, one payment.</p> <p class="q-b"><span>Join for $149</span></p></div></div></figure>
```
Week 4:
```html
<figure class="w8 w8-frm" aria-hidden="true"><div class="q-hd"><svg class="q-fi" viewBox="0 0 14 19" aria-hidden="true"><path d="M9 0H1.5A1.5 1.5 0 0 0 0 1.5v16A1.5 1.5 0 0 0 1.5 19h11a1.5 1.5 0 0 0 1.5-1.5V5z" fill="#7A4E2D"></path><path d="M9 0v5h5z" fill="#C9A27E"></path><circle cx="4" cy="9" r="1" fill="#fff"></circle><circle cx="4" cy="12" r="1" fill="#fff"></circle><circle cx="4" cy="15" r="1" fill="#fff"></circle><path d="M6.3 9h4.5M6.3 12h4.5M6.3 15h4.5" stroke="#fff" stroke-width="1.2"></path></svg><b>Back to Work: week 1 check-in</b><svg class="q-i " viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12Z"></path><circle cx="12" cy="12" r="3"></circle></svg><span class="q-sd">Send</span></div><div class="q-tabs"><span>Questions</span><b>Responses <i>3</i></b><span>Settings</span></div><div class="q-bg"> <div class="q-card q-top"><b>3 responses</b><span class="q-acc">Accepting responses<i></i></span></div> <div class="q-card q-q"><p class="q-qt">What do you still want to ask?</p><p class="q-a"><i style="background:#7A8F6A">S</i>Can we practise interview answers?</p><p class="q-a"><i style="background:#B9785A">L</i>Is a cover letter included?</p><p class="q-a"><i style="background:#6C7FA8">P</i>How do I follow up after I apply?</p></div></div></figure>
```
Week 5:
```html
<figure class="w8 w8-nl" aria-hidden="true"><div class="q-top"><img class="q-wm" src="../img/how-we-grow-wordmark.png" alt="" width="62" height="43"><span class="q-is">February issue</span><span class="q-by"><img class="q-fc " src="../img/real/ana-face.webp" alt="" width="40" height="40" loading="lazy"><b>Ana Calin</b></span></div><div class="q-hero"><span class="q-k"><svg class="q-i " viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5L2.5 9.4l6.6-.9z"></path></svg>Featured launch</span></div><div class="q-ft"><span class="q-cv">B</span><div class="q-tx"><b>Back to Work</b><small>by you, a member of The Exit Lab</small><p>Your first paid role after a career break. Six weeks, one payment.</p></div><span class="q-go">See the offer<svg class="q-i " viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"></path></svg></span></div></figure>
```

**CSS:** `/tmp/claude-0/s/060562286461/scratchpad/w8/mock/inject.css`.
- Append it as-is to the end of `assets/lab11.css`. Order matters, because the phone blocks at the bottom override the earlier rules.
- Once built, the old `.xr-tl-mail` / `.xr-feat` rules for the timeline can go, and the images `band-01.webp`, `wk9-1.webp`, `wk9-2.webp`, `wk9-4.webp` are no longer used here.
- Check first whether other sections still use those images: wk9-1 and wk9-4 left the six-ways cards in round 4.

## New copy lines (for Sean to veto)
Everything below is new. Everything else is reused from round 4 or from the page.
- **Week 1:** "Exit Lab: Day 1", "Task 1: pick a problem", "Call: Sam / Lena / Priya", "Notes: what they said". The call times (9, 10 and 11:30) are example calendar slots, not claims.
- **Week 2:** the labels "Add a product", "What they get", "One payment / Payment plan", "Six weeks, one payment". The name, lines and $149 are the example's own.
- **Week 3:**
  - the audience "Asked about the CV gap";
  - the subject "Back to Work is open" (already used on card 6);
  - the email's opening line **"You asked me how to explain the gap on your CV. I made the plan for it."**;
  - the button "Join for $149".
- **Week 4:**
  - the form name "Back to Work: week 1 check-in";
  - the question **"What do you still want to ask?"**;
  - the answers **"Can we practise interview answers?" (Sam), "Is a cover letter included?" (Lena), "How do I follow up after I apply?" (Priya)**.
  - "3 responses" is the count of the three example people, not a result.
- **Week 5:** "February issue", "Featured launch", **"by you, a member of The Exit Lab"**, "See the offer".

**Truth:**
- Names are only the page's example people. The only price is the example's $149.
- There are no reader counts, revenue or results inside any mock. The 80,000 figure stays only in the approved step copy, not in the picture.
- Ana's face and the How We Grow wordmark are real assets; the sea painting is the approved lab-view-v3.

## Checks run
- **Complete inside the frame:** a script walked every element of the five figures at 1440, 390 and 320. Nothing crosses a figure edge and no text is clipped.
  - The only ellipsis is Google Forms truncating its own title at 390 and 320 ("Back to Work: week 1 che…"), which Forms does too.
  - There is no partly visible element anywhere (no cut phones, no half blobs).
- **Overflow:** page horizontal overflow is 0 at 1440, 390 and 320.
- **Sizes:**
  - Desktop figures stay 445x230.
  - On phones (≤900, where the timeline stacks) the figures grow to fit instead of cropping: at 390 they are 284 wide and 233 to 315 tall; at 320 they are 214 wide and 251 to 358 tall.
  - Narrow rules drop secondary chrome only: the calendar's Friday column and Week pill, the checkout's Cancel and ×, the email tool's breadcrumb, Preview and Draft, the Forms eye icon and the toggle's label.
- **Smallest visible text:** 8.5 px (calendar day and hour labels, as in Google Calendar). Body text in the mocks is 10 to 12.5 px. At 320 the "Accepting responses" label is hidden with font-size 0, which is why the checker reports 0 there; the toggle stays.
- **Em dashes:** none in the five figures, inject.js or inject.css (grep for U+2014 is 0).
- **Light-up animation:** structure kept (`li` > `figure` + `.xr-tl-c`, dot on `li:before`).

## Screenshots
`/tmp/claude-0/s/060562286461/scratchpad/w8/mock/`
- `m-wk1-1440.png`, `m-wk1-390.png`, `m-wk1-320.png` (and the same for wk2 to wk5)
- `m-weeks-1440.png`, `m-weeks-390.png` (the full section)
