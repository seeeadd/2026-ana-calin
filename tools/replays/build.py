#!/usr/bin/env python3
"""The Exit Plan replays (free and VIP), the VIP Q&A replay and the VIP kit (Sean, Dec 5, after Jay's membershipsummit
pages). One template, every page. Run: python3 tools/replays/build.py

Pages (the VIP slugs are fixed here; never change them once sent):
  /replay-1-free/  /replay-2-free/  /replay-3-free/           free, 48 hours from each unlock
  /replay-1-vip-.../  /replay-2-vip-.../  /replay-3-vip-.../    VIP, for life
  /replay-4-vip-.../                                           the VIP Q&A and group review
  /vip-kit-.../                                                the VIP kit: every recording and every tool
Copy comes from Ana's own pages (the home page day sections, the VIP page); nothing here is new information.
Settings (times, Wistia ids, links): assets/replay-settings.js. Look and behaviour: assets/replay.css, assets/replay.js.
"""
import hashlib, html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
SLUG = {
    'v1': 'replay-1-vip-4c7e19a2b5d3', 'v2': 'replay-2-vip-9a2f6d0e8c41', 'v3': 'replay-3-vip-e15b7c3a94f6',
    'v4': 'replay-4-vip-3d8a0f62c7b9', 'kit': 'vip-kit-7b30e9d4a1c8',
    'f1': 'replay-1-free', 'f2': 'replay-2-free', 'f3': 'replay-3-free',
}

DAYS = {
    1: dict(
        name='Your people', step='Your people', date='Tue Dec 8', poster='day1a', slides=('day1a', 'day1b'), label='Day 1 of 3',
        h1='Find your first readers and give them <em>a reason to choose you.</em>',
        intro='My newsletter started with 12 subscribers. If I were starting again, I’d be very particular about who I wanted the next 12 to be. I wouldn’t want to spend months writing before finding out whether I was reaching the right people.',
        covered=[
            ('The topic inside your topic.', 'The reason someone would choose your writing when plenty of other people cover the same subject.'),
            ('Where I’d look for my first readers if nobody knew my name.', 'How I’d choose where to show up and what I’d want those people to recognise me for.'),
            ('The responses I’d pay attention to.', 'What would make me keep going with a direction, and what a few likes wouldn’t tell me.'),
        ],
        keep='You’ll leave knowing <mark>who to reach, what you want to be known for, and where to start finding those people.</mark>',
        next='Then we get to the decision that turns this into a business: what would you sell them? Bring your Exit Number.'),
    2: dict(
        name='What to sell', step='What to sell', date='Wed Dec 9', poster='replay/card-day2', slides=('day2a', 'day2b'), label='Day 2 of 3',
        h1='Choose a product <em>worth building a business around.</em>',
        intro='You’re choosing what you’ll spend your time building, what customers will pay you for, and the work you’ll have to deliver. I’ll show you the part of my business I’d start with today, and how I’d decide whether that direction made sense for you.',
        covered=[
            ('What people still buy when AI can give them information for free.', 'What I’d look for in your experience before deciding what to sell.'),
            ('The check before you trust “people seem interested.”', 'Three questions to answer before you spend weeks building.'),
            ('What your price commits you to.', 'The customer numbers and delivery work behind it, so you can judge whether it fits the business you want.'),
            ('The step AI lets you move earlier.', 'The order I use now, and what to hold off on.'),
        ],
        keep='You’ll leave with <mark>a product direction, the result someone would buy it for, a starting price,</mark> and what you still need to check with potential customers.',
        next='Bring your notes from the first two days.'),
    3: dict(
        name='First sale to steady income', step='Steady income', date='Thu Dec 10', poster='replay/card-day3', slides=('day3-p37', 'day3-p35', 'day3-p52', 'day3-p63'), label='Day 3 of 3',
        h1='From your first sale <em>to steady income.</em>',
        intro='What would it take for this business to replace your salary? A first customer would tell you something important: someone is willing to pay you. I’ll show you what comes after that: where the next customers could come from, what you can keep selling, and how the work fits into the life you’re trying to build.',
        covered=[
            ('Where the next sale could come from.', 'How the writing, email list and products work together beyond your first customer.'),
            ('What growing the income asks of you.', 'More sales bring more work. We look at what you would need to deliver and how that fits around your current commitments.'),
            ('The route from your starting point.', 'What needs to happen next, what can wait, and what building toward your income goal could involve.'),
        ],
        keep='Come away with <mark>the route from your starting point to a business you could keep growing.</mark>',
        next=''),
    4: dict(
        name='VIP Q&A and group review', step='VIP Q&amp;A', date='Fri Dec 11', poster='real/ana-live-a', slides=(), label='VIP bonus',
        h1='VIP Q&A and <em>group review.</em>',
        intro='Ninety minutes for VIPs only. You could submit your work ahead, and I reviewed selected submissions live and explained the changes. Every VIP gets this recording, whether or not their work was picked.',
        covered=[
            ('Your questions, answered live.', 'The questions VIPs brought from the three days.'),
            ('Selected work, reviewed.', 'I go through selected submissions and explain what I’d change and why.'),
            ('What to do next with yours.', 'How to take what you saw in the reviews and apply it to your own work.'),
        ],
        keep='Watch it as often as you like. <mark>It’s yours, with the three workshop recordings.</mark>',
        next=''),
}

ARR = '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
TICK = '<svg class="tk" viewBox="0 0 20 20" aria-hidden="true"><path d="m5 10.5 3.4 3.4L15 6.8" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PAINT = '../img/vip/paint/'
INF = '<svg class="inf" viewBox="0 0 64 30" aria-hidden="true"><path pathLength="1" d="M32 15c-5-7-10-11-16-11C9 4 4 9 4 15s5 11 12 11c6 0 11-4 16-11s10-11 16-11c7 0 12 5 12 11s-5 11-12 11c-6 0-11-4-16-11z" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def img(poster):
    return '../img/' + poster + '.webp' if '/' in poster else '../img/slides/' + poster + '.webp'


def ver(p):
    return hashlib.sha256((ROOT / p).read_bytes()).hexdigest()[:12]


def head(title, vip):
    fav = ('../img/fav/vip-favicon-32.png', '../img/fav/vip-apple-touch-icon.png') if vip else ('../img/fav/favicon-32.png', '../img/fav/apple-touch-icon.png')
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#FFFCF7">
<title>{html.escape(title)}</title>
<link rel="icon" type="image/png" sizes="32x32" href="{fav[0]}">
<link rel="apple-touch-icon" href="{fav[1]}">
<link rel="preload" href="../assets/fonts/g/manrope-normal-b222d8.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../assets/fonts/g/instrument-serif-normal-c008db.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/replay.css?v={ver('assets/replay.css')}">
<script>document.documentElement.className+=' js'</script>
<script src="../assets/replay-settings.js?v={ver('assets/replay-settings.js')}"></script>
</head>
'''


def foot():
    return f'''<footer class="rp-foot"><div class="rp-w"><span>© 2026 Ana Calin · How We Grow</span><a href="mailto:anaxcalin@gmail.com">anaxcalin@gmail.com</a></div></footer>
<script src="../assets/replay.js?v={ver('assets/replay.js')}"></script>
<script src="../assets/ep-count.js?v={ver('assets/ep-count.js')}"></script>
<iframe hidden title="Web analytics" referrerpolicy="no-referrer" src="/assets/web-analytics.html"></iframe>
</body>
</html>
'''


def href(d, vip):
    return '../' + SLUG[('v%d' if vip else 'f%d') % d] + '/'


def tracker(cur, vip):
    """Jason (V01 24:35): the steps come back with progress: done ticked and small, now big, next faded.
    Shown once, in the header, with the registration page's own labels."""
    out = []
    for d in (1, 2, 3) + ((4,) if vip else ()):
        D = DAYS[d]
        small = 'Bonus' if d == 4 else 'Day %d' % d
        if out:
            out.append('<i class="ts-ln" aria-hidden="true"></i>')
        out.append(f'<a class="ts{" cur" if d == cur else ""}" href="{href(d, vip)}" data-ep="{d}"{" aria-current=\"page\"" if d == cur else ""}>'
                   f'<span class="ts-c" aria-hidden="true"><b>{"Q" if d == 4 else d}</b>{TICK}</span>'
                   f'<span class="ts-t"><small>{small}</small><b>{D["step"]}</b><em class="ts-st" data-st="{d}"></em></span></a>')
    return '<nav class="rp-trk" aria-label="The sessions">' + ''.join(out) + '</nav>'


COL = {1: '#FFD400', 2: '#DF098A', 3: '#7FB4E6', 4: '#1B63A9'}


def episodes(cur, vip):
    """Sean (Dec 5): "Where are the blocks for day one, day two and day three?" Jay's episode guide, in Ana's colours
    (the email headers' day colours): one block per day under the player, the one you're on marked, done ticked,
    locked ones say when they open. This replaces the header tracker, so the days still appear once."""
    out = []
    for d in (1, 2, 3) + ((4,) if vip else ()):
        D = DAYS[d]
        lab = 'VIP · ' + D['date'] if d == 4 else 'Day %d · %s' % (d, D['date'])
        here = d == cur
        out.append(f'''<a class="ep{" here" if here else ""}" href="{href(d, vip)}" data-ep="{d}" style="--c:{COL[d]}"{" aria-current=\"page\"" if here else ""}>
  <span class="ep-th" style="background-image:url({img(D["poster"])})"><span class="ep-n" aria-hidden="true"><b>{"Q" if d == 4 else d}</b>{TICK}</span>{"<em class=\"ep-now\">You’re watching</em>" if here else ""}</span>
  <span class="ep-b"><small>{lab}</small><b>{D["step"]}</b><span class="ep-bar"><i data-prog="{d}"></i></span><span class="ep-w" data-watch="{d}"></span></span>
</a>''')
    n = 4 if vip else 3
    return (f'<nav class="rp-eps" aria-label="The sessions"><p class="eps-h">{"Every session" if vip else "The three days"}'
            f'<span>{"VIP bonus" if cur == 4 else "Day %d of 3" % cur}</span></p><div class="eps eps-{n}">' + ''.join(out) + '</div>'
            f'<p class="eps-prog" aria-hidden="true"><span>{"Q" if cur == 4 else "Day %d" % cur}</span><i style="--w:{round(cur / n * 100)}%"></i><span>{n}</span></p></nav>')


def offer_card(d, where):
    """Jason (V01 41:47): what you get, the promise big, the price small, one button."""
    hide = ''  # Thea, Dec 11: the Exit Lab card shows from the start on every day (Day 2 used to wait until 55 min in)
    return f'''<aside class="rp-offer" data-offer{hide}>
  <div class="of-sea" aria-hidden="true"><i class="of-w1"></i><i class="of-w2"></i><i class="of-gl"></i><img class="of-boat" src="../img/lab/lab-boat.webp" alt="" width="88" height="60" loading="lazy"></div>
  <div class="of-in">
  <div class="of-stage" aria-hidden="true">
    <span class="of-sun"><i></i><i></i><i></i><i></i></span>
    <div class="of-ph">
      <div class="of-scr">
        <span class="of-isl"></span>
        <p class="of-ntf"><img src="../img/lab/brand/favicon.svg" alt="" width="22" height="22"><span><b>The Exit Lab</b>Day 1 is unlocked: your Exit Number.</span></p>
        <p class="of-ah"><img src="../img/lab/brand/favicon.svg" alt="" width="18" height="18">The Exit Lab</p>
        <p class="of-dk">Tue Jan 5 · Day 1</p>
        <p class="of-tt">Your <span>Exit Number</span></p>
        <div class="of-task"><p class="of-th"><b>Today&rsquo;s task</b><small>30 to 60 min</small></p>
          <p class="of-r r1"><span class="of-cb"><svg viewBox="0 0 24 24"><path d="m5 12.5 4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span><span class="of-l">Write the monthly income that would give you a choice</span></p>
          <p class="of-r r2"><span class="of-cb"><svg viewBox="0 0 24 24"><path d="m5 12.5 4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span><span class="of-l">Pick what you could charge for one thing</span></p>
          <p class="of-r r3"><span class="of-cb"><svg viewBox="0 0 24 24"><path d="m5 12.5 4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span><span class="of-l">See what it takes to get there</span></p>
        </div>
        <div class="of-30"><p><b>Day <i class="of-dn"></i> of 30</b><small>with Ana AI Coach</small></p><span class="of-bar"><i></i></span></div>
      </div>
    </div>
    <span class="of-chip c1"><i><svg viewBox="0 0 24 24"><path d="m5 12.5 4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg></i><span>Checked by<br>Ana AI Coach</span></span>
    <span class="of-chip c2"><i class="cam"></i><span>Live review<br>with Ana, weekly</span></span>
  </div>
  <div class="of-tx">
  <p class="of-logo"><img class="of-ic" src="../img/lab/brand/favicon.svg" alt="" width="44" height="44"><img class="of-wm" src="../img/lab/brand/wordmark.svg" alt="The Exit Lab" width="132" height="25"></p>
  <h3>Your first paying customers, <em>in 30 days.</em></h3>
  <ul class="of-stack">
    <li>{CHECK}<span><b>30 days, one task a day,</b> from Tue Jan 5</span></li>
    <li>{CHECK}<span><b>Four live review calls with me,</b> one a week</span></li>
    <li>{CHECK}<span><b>Ana AI Coach,</b> checking your work every day</span></li>
    <li>{CHECK}<span><b>Three bonuses on day 1:</b> the Bonus Vault, the recordings, the worksheet pack</span></li>
  </ul>
  <a class="rp-btn" href="../program/" data-cta="replay-{d}-lab">See The Exit Lab{ARR}</a>
  <p class="of-s">$1,500, or 2 payments of $850 · <span data-close-wrap>doors close in <b data-close-cd>19d 00h</b></span></p>
  </div>
  </div>
</aside>'''


def vip_table(d):
    """Jason (V01 29:59): free and VIP as a table, built row by row. The free column is honest: '48 hours', 'no'."""
    rows = [
        ('mini-rec', 'The three workshop recordings', '48 hours each', '<span class="vt-inf">' + INF + 'For life</span>'),
        ('mini-rev', 'VIP Q&amp;A and selected-work review <small>90 min · Fri Dec 11</small>', 'no', CHECK),
        ('mini-wa', 'Private WhatsApp group with me <small>Dec 8 to 11</small>', 'no', CHECK),
        ('mini-spr', 'My Offer Clarity Sprint course', 'no', CHECK),
    ]
    tr = ''.join(f'<tr style="--i:{i}"><td><span class="vt-n"><img src="{PAINT}{ic}.webp" alt="" width="64" height="80" loading="lazy"><span>{a}</span></span></td><td class="c">{b}</td><td class="c v">{c}</td></tr>'
                 for i, (ic, a, b, c) in enumerate(rows))
    return f'''<aside class="rp-vipup" data-vipup hidden>
  <h3>Keep this replay <em>for life.</em>{INF}</h3>
  <table class="vt"><thead><tr><th scope="col"><span class="sr">What you get</span></th><th class="c" scope="col">Free</th><th class="c v" scope="col">VIP</th></tr></thead><tbody>{tr}</tbody></table>
  <a class="rp-btn yl" href="../vip/" data-cta="replay-{d}-vip">Keep every recording <small>$67, once</small>{ARR}</a>
  <p class="of-s">VIP closes in <b data-vipclose-cd>0h 00m</b></p>
</aside>'''


def take_away(vip):
    if not vip:
        return ''
    links = [
        (f'../{SLUG["kit"]}/', PAINT + 'mini-rec.webp', 'Your VIP kit', 'Every recording and every tool'),
        ('../exit-number/', '../img/exit-number-calculator-logo.svg', 'Exit Number Calculator', 'Bring it to Day 2'),
        ('https://creatingowners.thrivecart.com/the-offer-clarity-sprint/?coupon=SPRINTFREE', PAINT + 'mini-spr.webp', 'Offer Clarity Sprint', 'My course, yours to keep'),
    ]
    a = ''.join(f'<a href="{u}"{" rel=\"noopener\"" if u.startswith("http") else ""}><img src="{ic}" alt="" width="40" height="50" loading="lazy"><span><b>{t}</b><small>{s}</small></span>{ARR}</a>' for u, ic, t, s in links)
    return f'<aside class="rp-res"><h3>Yours, as a VIP</h3>{a}</aside>'


def frame(D):
    return f'''<div class="rp-frame" data-frame>
      <div class="fr-bg" style="background-image:url({img(D["poster"])})" aria-hidden="true"></div>
      <div class="fr-state" data-state="wait" role="status" aria-live="polite">
        <span class="fs-ic" aria-hidden="true"></span>
        <p class="fs-k" data-fs-k>Unlocks soon</p>
        <p class="fs-h" data-fs-h>The replay unlocks after the live session</p>
        <p class="fs-t" data-fs-t></p>
        <p class="fs-cd" data-fs-cd></p>
        <a class="rp-btn yl fs-btn" data-fs-btn hidden href="/live/">Join live on Zoom{ARR}</a>
      </div>
      <div class="fr-vid" data-vid hidden></div>
      <div class="fr-exp" data-expired hidden>
        <p class="fs-k">Free access ended</p>
        <p class="fs-h">This free replay has expired.</p>
        <p class="fs-t" data-exp-t></p>
        <a class="rp-btn yl" data-exp-btn href="../vip/">Keep every recording with VIP{ARR}</a>
      </div>
    </div>'''


def page(d, vip):
    D = DAYS[d]
    kind = 'vip' if vip else 'free'
    title = 'The Exit Plan · ' + ('VIP Q&A replay' if d == 4 else 'Day %d replay' % d) + (' · VIP' if vip and d != 4 else '') + ' · Ana Calin'
    covered = ''.join(f'<li><b>{a}</b> {b}</li>' for a, b in D['covered'])
    slides = ''
    if D['slides']:
        slides = ('<figure class="rp-slides">' + ''.join(f'<img src="{img(x)}" alt="A slide from Day {d}" width="1280" height="720" loading="lazy">' for x in D['slides'])
                  + f'<figcaption>From the Day {d} slides</figcaption></figure>')
    nxt = ''
    if D['next'] and d < 3:
        nxt = (f'<a class="rp-next rp-nx" href="{href(d + 1, vip)}" data-ep="{d + 1}" style="--c:{COL[d + 1]}">'
               f'<span class="nx-n" aria-hidden="true">{d + 1}</span>'
               f'<span class="nx-b"><small>Next · Day {d + 1} · {DAYS[d + 1]["date"]}</small><b>{D["next"]}</b><span class="nx-w" data-watch="{d + 1}"></span></span>{ARR}</a>')
    elif D['next']:
        nxt = f'<p class="rp-next rp-next-p"><b>{D["next"]}</b></p>'
    up = []
    if not vip:
        up.append(vip_table(d))
    if d >= 2:
        up.append(offer_card(d, 'page'))
    access = 'Yours for life' if vip else 'Free for 48 hours'
    who = 'VIP' if vip else 'Free replay'
    return head(title, vip) + f'''<body class="rp rp-{kind} jay" data-day="{d}" data-kind="{kind}">
<header class="rp-hd"><div class="rp-w">
  <a class="rp-brand" href="{href(1, vip)}" aria-label="The Exit Plan, Day 1"><img src="../img/fav/{"vip-favicon-192" if vip else "favicon-192"}.png" alt="" width="36" height="36"><span><b>The Exit Plan</b><small>{who} · with Ana Calin</small></span></a>
  {'<span class="rp-acc vip">Yours for life</span>' if vip else '<a class="rp-hbtn" href="../vip/" data-cta="replay-%d-hd">Keep every recording</a>' % d}
</div></header>
<div class="rp-tick" data-tick hidden aria-hidden="true"><span class="tk-now"><i></i>Here now</span><div class="tk-run"><div class="tk-tr" data-tick-track></div></div></div>
<main class="rp-w rp-main">
  <div class="rp-gcol">{episodes(d, vip)}{take_away(vip)}</div>
  <div class="rp-lead">
    <div class="rp-top">
      <p class="rp-k">{D["label"]} · {D["date"]} · <span data-rec>recorded live</span><span data-dur hidden></span></p>
      <h1>{D["h1"]}</h1>
      <p class="rp-acc{" vip" if vip else ""}" data-acc>{access}</p>
      {"" if vip else '<div class="rp-cd" data-cd hidden role="timer" aria-live="off"><p class="cd-l"><b>Your free replay closes in</b><small data-cd-at></small></p><p class="cd-n"><span><b data-cd-h>00</b><small>hours</small></span><i>:</i><span><b data-cd-m>00</b><small>min</small></span><i>:</i><span><b data-cd-s>00</b><small>sec</small></span></p></div>'}
    </div>
    {frame(D)}
    <div class="rp-under">
      <p class="rp-note">The full recording. Pause, rewind, jump ahead, and pick up where you left off.</p>
      <button class="rp-restart" type="button" data-restart hidden>Restart</button>
    </div>
    <p class="rp-saved" data-saved hidden></p>
  </div>
  <div class="rp-side">
    {''.join(up)}
  </div>
  <div class="rp-rest">
    <section class="rp-sec">
      <h2>In this session</h2>
      <p class="rp-intro">{D["intro"]}</p>
      {slides}
    </section>
    <section class="rp-sec rp-sec-cov">
      <h2>What we covered</h2>
      <ul class="rp-cov">{covered}</ul>
    </section>
    <section class="rp-keep"><p>{D["keep"]}</p></section>
    {nxt}
    <figure class="rp-ana"><img src="../img/real/ana-face.webp" alt="Ana Calin" width="160" height="160" loading="lazy"><figcaption><p>“I started with 12 subscribers, and my first workshop sold two copies. What changed everything was the order I did things in.”</p><b>Ana Calin</b> <small>How We Grow</small></figcaption></figure>
  </div>
</main>
''' + foot()


def kit():
    four = [('mini-rec', 'Recordings for life'), ('mini-rev', 'VIP Q&amp;A and review'), ('mini-wa', 'WhatsApp group'), ('mini-spr', 'Offer Clarity Sprint')]
    four_html = ''.join(f'<li><img src="{PAINT}{a}.webp" alt="" width="64" height="80">{b}</li>' for a, b in four)
    rows = []
    DESC = {4: 'Selected work reviewed live, and your questions answered.'}
    for d in (1, 2, 3, 4):
        D = DAYS[d]
        lab = 'Bonus · ' + D['date'] if d == 4 else 'Day %d · %s' % (d, D['date'])
        desc = DESC.get(d) or re.sub(r'<[^>]+>', '', D['h1'])
        badge = 'VIP Q&amp;A' if d == 4 else 'Day %d' % d
        rows.append(f"""<a class="kr kv-c" href="{href(d, True)}" data-ep="{d}" style="--c:{COL[d]}" data-t="{html.escape(D['name'])}" data-d="{lab}" data-p="{html.escape(desc)}" data-b="{badge}">
  <span class="kr-th" style="background-image:url({img(D["poster"])})"><span class="kr-pl" aria-hidden="true">{PLAY}</span><span class="kv-badge">{badge}</span><span class="kr-n" style="--c:{COL[d]}" aria-hidden="true">{"Q" if d == 4 else d}</span></span>
  <span class="kv-cb"><small>{lab}</small><b>{D["name"]}</b><span class="kv-p">{desc}</span><span class="kr-bar"><i data-prog="{d}"></i></span><span class="kv-st"><span class="kr-w" data-watch="{d}">Not started</span><em class="kr-btn">Watch</em></span></span>
</a>""")
    tools = [
        ('/vip-whatsapp/', PAINT + 'mini-wa.webp', 'Private WhatsApp group', 'I’m in there Dec 8 to 11: for 30 minutes after each session, and one morning slot.', ''),
        ('/vip-live/', PAINT + 'mini-rev.webp', 'VIP Q&amp;A on Zoom', '<span data-qa-when>Fri Dec 11, 12:00 to 1:30 pm New York</span>', ' data-qa-live'),
        ('../assets/ana-calin-vip-qa.ics', PAINT + 'planner.webp', 'Add the Q&amp;A to your calendar', 'One tap, so you don’t miss it', ' data-qa-live'),
        ('https://creatingowners.thrivecart.com/the-offer-clarity-sprint/?coupon=SPRINTFREE', PAINT + 'mini-spr.webp', 'Offer Clarity Sprint', 'My course, included with VIP and yours to keep', ''),
        ('../exit-number/', '../img/exit-number-calculator-logo.svg', 'Exit Number Calculator', 'The income that would give you a choice', ''),
        ('../assets/sheet.pdf', PAINT + 'note-y.webp', 'Head Start page', 'One page to fill in before Day 1', ''),
    ]
    t = ''.join(f'<a class="kt" href="{u}"{x}{" rel=\"noopener\"" if u.startswith("http") else ""}><img src="{ic}" alt="" width="44" height="44" loading="lazy"><span><b>{a}</b><small>{b}</small></span>{ARR}</a>' for u, ic, a, b, x in tools)
    return head('Your VIP kit · The Exit Plan · Ana Calin', True) + f'''<body class="rp rp-vip rp-kit" data-kind="vip" data-day="0">
<header class="rp-hd"><div class="rp-w">
  <a class="rp-brand" href="./"><img src="../img/fav/vip-favicon-192.png" alt="" width="36" height="36"><span><b>The Exit Plan</b><small>VIP · with Ana Calin</small></span></a>
  <span class="rp-acc vip">Yours for life</span>
</div></header>
<section class="kit-sea">
  <span class="ks-waves" aria-hidden="true"></span>
  <div class="rp-w">
    <div class="ks-x">
      <p class="rp-k">★ Your VIP kit</p>
      <h1>Everything you bought, <em>in one place.</em></h1>
      <p class="kit-sub">Bookmark this page. It’s your way back to every recording and every tool.</p>
      <ul class="kit-four" aria-label="What VIP includes">{four_html}</ul>
    </div>
    <img class="ks-badge" src="../img/badges/lifetime.webp" alt="Lifetime access to the recordings" width="640" height="602">
  </div>
</section>
<main class="rp-w kit-main kv">
  <div class="kv-top">
    <a class="kv-feat" data-feat href="{href(1, True)}">
      <span class="kv-th" data-feat-th style="background-image:url({img(DAYS[1]["poster"])})"><span class="kv-play" aria-hidden="true">{PLAY}</span><span class="kv-badge" data-feat-b>Day 1</span></span>
      <span class="kv-fb"><small class="kv-k" data-feat-k>Start here</small><small class="kv-d" data-feat-d>Day 1 · {DAYS[1]["date"]}</small><b data-feat-t>{DAYS[1]["name"]}</b><span class="kv-p" data-feat-p></span><em class="kv-go" data-feat-go>Start watching</em></span>
    </a>
    <div class="kv-aside">
      <section class="kv-tools"><h2><span>Your tools</span></h2><div class="kit-tools">{t}</div></section>
      <section class="kv-prog"><small>Your progress</small><p><b data-kv-done>0</b><span>/4 watched</span></p><span class="kv-seg">{''.join(f'<i style="--c:{COL[n]}"><u data-kv-seg="{n}"></u></i>' for n in (1, 2, 3, 4))}</span><small class="kv-note" data-kv-note>No rush. Start wherever you like.</small></section>
    </div>
  </div>
  <section class="kv-reps">
    <div class="kv-hd"><h2>Your replays</h2><span class="kv-hs">Every session · yours for life · <b data-kit-count></b></span></div>
    <div class="kv-fl" role="group" aria-label="Show"><button type="button" data-f="all" aria-pressed="true">All</button><button type="button" data-f="prog" aria-pressed="false">In progress</button><button type="button" data-f="done" aria-pressed="false">Watched</button><button type="button" data-f="new" aria-pressed="false">Not started</button></div>
    <div class="kv-grid" data-kit data-f="all">
      <div class="kv-lab">{offer_card(3, 'kit')}</div>
      {"".join(rows)}
    </div>
  </section>
</main>
''' + foot()


def write(slug, s):
    p = ROOT / slug / 'index.html'
    p.parent.mkdir(exist_ok=True)
    p.write_text(s)


if __name__ == '__main__':
    for d in (1, 2, 3):
        write(SLUG['f%d' % d], page(d, False))
    for d in (1, 2, 3, 4):
        write(SLUG['v%d' % d], page(d, True))
    write(SLUG['kit'], kit())
    print('built:', ', '.join('/' + v + '/' for v in SLUG.values()))
