"""/join (Dec 2): the v6 short page Sean likes (join-v6/index.html), with Ana's Exit Lab offer (her drafts at
howwegrowtoday.com/exit-lab/ and /b.html) and three new sections: results, the First Sale Guarantee, a short FAQ.
join-v6 stays as it is; this writes join/index.html. Run from the repo root: python3 tools/offer-pages/join_from_v6.py"""
import re

s = open('join-v6/index.html').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)


def sub(pat, b, n=1):
    global s
    s, c = re.subn(pat, b, s, flags=re.S)
    assert c == n, (c, pat[:90])


# ---- head and scripts
rep('<!-- KEPT: /join-v6/ (the v6 short page with Sean\'s January date edit, kept Dec 2; the live /join/ is v7) -->\n', '')
sub(r'<!-- Ana Calin, offer short \(/join\), v6:.*?-->',
    '<!-- Ana Calin, offer short (/join), Dec 2: the v6 design Sean likes, with Ana\'s Exit Lab offer (Jan 5 to Feb 1, four live '
    'review calls, Ana AI Coach, three bonuses, the First Sale Guarantee, doors close Thu Dec 24) and three new sections: results, '
    'the guarantee, a short FAQ. Built from join-v6/index.html by tools/offer-pages/join_from_v6.py. Settings: ../assets/lab-settings.js. '
    'Script: ../assets/offer-lab.js (a copy of offer.js, ThriveCart checkout). -->')
rep('<link rel="stylesheet" href="../assets/wins.css">', '<link rel="stylesheet" href="../assets/wins.css">\n<link rel="stylesheet" href="../assets/join-lab.css">')
rep('<script src="../assets/offer-settings.js"></script>\n<script src="../assets/offer.js"></script>',
    '<script src="../assets/lab-settings.js"></script>\n<script src="../assets/offer-lab.js"></script>')

# ---- sticky pill and the brand line
rep('<div class="cd-num" data-t1>Mon</div>', '<div class="cd-num" data-t1>Thu</div>')
rep('<div class="cd-num" data-t2>Dec 21</div>', '<div class="cd-num" data-t2>Dec 24</div>')
rep('<a class="sticky-cta" href="#checkout" data-toorder>Start my offer</a>', '<a class="sticky-cta" href="#checkout" data-toorder>Join The Exit Lab</a>')
rep('<div class="right">Round 1 of <span data-prog>The Exit Lab</span>: <b>2 payments of $850, or $1,500</b></div>',
    '<div class="right"><span data-prog>The Exit Lab</span>, Jan 5 to Feb 1: <b>2 payments of $850, or $1,500</b></div>')

# ---- the order card
rep('<h2 class="co-h2">You\'re one step from <em>your first launch.</em></h2>', '<h2 class="co-h2">You\'re one step from <em>your first sale.</em></h2>')
rep('<span><span data-prog>The Exit Lab</span>, Round 1<small>Mon Jan 4 to Wed Feb 3, 2027</small></span>',
    '<span><span data-prog>The Exit Lab</span><small>Tue Jan 5 to Mon Feb 1, 2027</small></span>')
sub(r'<ul class="rl-items">.*?</ul>',
    '<ul class="rl-items"><li><span>30 days, one task a day</span><i></i><em>Included</em></li>'
    '<li><span>Four live review calls with me</span><i></i><em>Included</em></li>'
    '<li><span>Ana AI Coach, every day</span><i></i><em>Included</em></li>'
    '<li><span>Bonus: the Bonus Vault</span><i></i><em>Included</em></li>'
    '<li><span>Bonus: The Exit Plan recordings</span><i></i><em>Included</em></li>'
    '<li><span>Bonus: the worksheet pack</span><i></i><em>Included</em></li>'
    '<li><span>My First Sale Guarantee</span><i></i><em>Included</em></li></ul>')
rep('<dt>Payment 2, <span data-pay2>in 30 days</span></dt>', '<dt>Payment 2, <span data-pay2>in a month</span></dt>')
rep('<span class="cta-tx">Start my first paid offer, <span data-btnp>$850 today</span></span>',
    '<span class="cta-tx">Yes, I want my first sale, <span data-btnp>$850 today</span></span>')
sub(r'(<div class="secured">.*?</svg>)Secure checkout\. No refunds outside my do-the-work promise\.</div>',
    r'\1Secure checkout. Choose the same payment option there, and add a private 1:1 with me if you like.</div>')
rep('<div class="co-note"><b>This is the founding round</b>, so this is the lowest it will ever cost. Later rounds will cost more.</div>',
    '<div class="co-note"><b>My First Sale Guarantee.</b> Do the work and make no sale by February 28, 2027, and you get every penny back. '
    '<a href="#guarantee">The three conditions</a></div>')
sub(r'<div class="co-note"><b>Join if you\'ll do the work\.</b>.*?</div>',
    '<div class="co-note"><b>Join if you\'ll do the work.</b> 30 to 60 minutes a day in January, one task at a time. '
    'Questions first? <a href="mailto:anaxcalin@gmail.com">anaxcalin@gmail.com</a></div>')

# ---- Ana's note
rep('<h1 class="value-h1">You wrote it this week. <em>Now we send it.</em></h1>', '<h1 class="value-h1">Come launch it <em>with me in January.</em></h1>')
sub(r'<p class="value-sub">.*?</p>',
    '<p class="value-sub">You saw the first part of each step at The Exit Plan. In The Exit Lab we do all of it, together: one task a day, '
    'four live reviews with me, and an AI coach that checks your work. If you do the work and don\'t make a sale, you get every penny back.</p>')
rep('aria-label="Everything in Round 1: the daily task, Ana AI Coach and your sentence"', 'aria-label="Inside The Exit Lab: the daily task, Ana AI Coach and your reader"')
rep('<b>The Exit Lab</b><span>Round 1</span><em>Week 1</em>', '<b>The Exit Lab</b><span>Your People</span><em>Week 1</em>')
for a, b in (('Your one reader', 'Your Exit Number'), ('Your sentence', 'What people ask you for'), ('Send your one question', 'Choose your reader'),
             ('Read the replies', 'The topic inside your topic'), ('Lock the price', 'Set up your Substack'), ('Name it', 'Your welcome email')):
    rep('<small>' + a + '</small>', '<small>' + b + '</small>')
rep('<small>Wed Jan 6 · Day 3</small><b>Send your one question</b>', '<small>Week 1 · Day 3</small><b>Choose your reader</b>')
rep('<span class="u-lp">Send your sentence to your whole list, as a question. Then close the laptop and let the replies come in.</span>',
    '<span class="u-lp">Out of everyone who already asks you for help, pick the one person you most want to help. Write her down in one line.</span>')
rep('Write it in one line</span>', 'List who asks you for help</span>')
rep('Ask: would you want this?</span>', 'Pick the one you most want to help</span>')
rep('<span class="u-lc"><i></i>Send it to everyone</span>', '<span class="u-lc"><i></i>Write her in one line</span>')
rep('<div class="u-thread"><div class="u-b me">Is $149 too much for this?</div><div class="u-b ai">Not for a first paid role after a career break. Keep $149, then lock it tonight.</div><div class="u-b me">Locked. Sending the question now.</div></div>',
    '<div class="u-thread"><div class="u-b me">Is my reader too broad? "Women going back to work."</div><div class="u-b ai">Narrow it: mothers going back after a one to five year break. They\'re the ones asking you.</div><div class="u-b me">That\'s her. Writing it down.</div></div>')
rep('<small>Day 1 · the sentence</small><div class="u-cp">Your first paid role after a career break.</div>',
    '<small>Day 3 · my reader</small><div class="u-cp">Mothers going back to work after a career break.</div>')
rep('<span><b>$1.4M</b>from her newsletter</span><span><b>16,907</b>buyers</span><span><b>0</b>sales calls</span>',
    '<span><b>$1.4M</b>from one newsletter</span><span><b>80,000</b>readers today</span><span><b>0</b>sales calls, ever</span>')
rep('<div class="band"><b>The biggest thing I\'ve ever offered.</b> Here\'s what you get</div>', '<div class="band"><b>The Exit Lab.</b> Here\'s what you get</div>')


def inc(t, b):
    return '<div class="inc"><img class="mk" src="../img/mark.png" alt=""><div><h3 class="inc-title">' + t + '</h3><p class="inc-body">' + b + '</p></div></div>'


sub(r'(<div class="band"><b>The Exit Lab\.</b> Here\'s what you get</div>\s*).*?(\s*<div class="band">)The bonuses</div>.*?(\s*<p class="pg-k">)',
    r'\1' + inc('30 days, one task a day', '30 to 60 minutes, unlocked each morning, in the order I\'d do it myself. By February 1 you have an offer, a price, a page and a launch you\'ve sent.')
    + inc('Four live review calls with me', '60 minutes, once a week. I review 3 to 5 people\'s work live each time: invitations, offers, sales emails, next-cycle plans. So you never wonder if you\'re doing it right.')
    + inc('Ana AI Coach, every day', 'Trained on how I teach. It checks your invitation, your offer, your price and your sales email as you write them, between calls.')
    + r'\2Three bonuses, yours on day 1</div>'
    + inc('The Bonus Vault', '15 extra lessons, workshops and prompt packs, including my full workshop Your First $1K After Corporate, six AI prompt packs, pricing, and workshops that convert.')
    + inc('The Exit Plan recordings', 'All three days of the live event: your people, what to sell, and from first sale to steady income. Go back to any part, any time.')
    + inc('The worksheet pack', 'A worksheet for every step: your Exit Number, the working page, the offer builder, pricing, 5 launch email templates, objection scripts and trust templates.')
    + r'\3')


def pg(d, t, x):
    return '<div class="pg"><span class="pg-m">January</span><b class="pg-d">' + d + '</b><span class="pg-t">' + t + '</span><span class="pg-x">' + x + '</span></div>'


sub(r'<div class="pages">.*?</div></div>\s*<a class="more-link"',
    '<div class="pages">' + pg('5 to 11', 'Your People', 'Your Exit Number, your reader, 10 real people invited.')
    + pg('12 to 18', 'What to Sell', 'One offer, one price, a page and a checkout.')
    + pg('19 to 25', 'Sell It in Writing', 'The sales email, your launch emails, launch day.')
    + pg('26 to Feb 1', 'Deliver, Read, Repeat', 'Read the numbers, close, deliver, plan the next cycle.') + '</div>\n        <a class="more-link"')
rep('data-keep>See everything inside the 30 days</a>', 'data-keep>See everything inside The Exit Lab</a>')

# ---- the weeks: Ana's four weeks, the example screens put where they fit (week 2 the checkout, week 3 the page and emails)
arts = re.findall(r'<article class="wr">.*?</article>', s, re.S)
assert len(arts) == 4
scr = [a[a.find('<div class="wr-s">'):] for a in arts]


def dots(done, on):
    return ''.join('<i class="done"></i>' if k < done else '<i class="on"></i>' if k < done + on else '<i class=""></i>' for k in range(30))


def wr(k, rng, h3, dos, done, on, keep, screen):
    return ('<article class="wr"><div class="wr-t"><span class="wr-k">' + k + '</span><h3>' + h3 + '</h3><ul class="wr-do">'
            + ''.join('<li>' + d + '</li>' for d in dos) + '</ul><div class="mbar" aria-label="' + rng + ', in the 30 days"><div class="mbar-d" aria-hidden="true">'
            + dots(done, on) + '</div><span class="mbar-e"><b>Jan 5</b><b></b><b>Feb 1</b></span></div><span class="wr-keep"><img class="mk" src="../img/mark.png" alt=""><span>You keep: <b>'
            + keep + '</b></span></span></div>\n        ' + screen)


new = [
    wr('Week 1 · Your People, Jan 5 to 11', 'Jan 5 to 11', 'Real people tell you <mark>yes</mark> before you build a thing.',
       ['Your Exit Number, and what people already ask you for', 'Choose your reader and the topic inside your topic', 'Set up your Substack and invite 10 real people'],
       0, 7, '10 real people who know what you\'re building', scr[0]),
    wr('Week 2 · What to Sell, Jan 12 to 18', 'Jan 12 to 18', 'Something people can <mark>buy</mark>, with a checkout that works.',
       ['Read the replies and pick one product', 'Set your price, and check it before you build it', 'Your offer page, your terms and your checkout'],
       7, 7, 'One offer, a price, a page and a checkout', scr[2]),
    wr('Week 3 · Sell It in Writing, Jan 19 to 25', 'Jan 19 to 25', 'Your sales email and launch emails, <mark>written</mark> and sent.',
       ['The sales email, your subject lines and your story', 'Answer the objections before anyone asks', 'Your launch emails, a launch calendar, and launch day'],
       14, 7, 'A launch, sent to the people who trust you', scr[1]),
    wr('Week 4 · Deliver, Read, Repeat, Jan 26 to Feb 1', 'Jan 26 to Feb 1', 'Read the replies, <mark>close</mark>, and plan the next round.',
       ['Read the numbers, the replies and the DMs', 'Close, and follow up with the "not yet"s', 'Deliver, collect feedback, and plan your next cycle at 5x'],
       21, 9, 'A plan for your next cycle', scr[3]),
]
i = s.find(arts[0]); j = s.find(arts[3]) + len(arts[3])
s = s[:i] + '\n      '.join(new) + s[j:]
# the screens: no calendar dates on days (Jan 5 to Feb 1 is 28 days for 30 tasks), so the captions say the day
rep('<span class="wr-cap">Wed Jan 6, 9:41 pm</span>', '<span class="wr-cap">Day 7, 9:41 pm</span>')
rep('<span class="wr-cap">Wed Jan 20, 8:52 pm</span>', '<span class="wr-cap">Day 14, 8:52 pm</span>')
rep('<span class="wr-cap">Wed Jan 13, 9:14 pm</span>', '<span class="wr-cap">Day 18, 9:14 pm</span>')
rep('<span class="wr-cap">Mon Feb 1, 8:00 am</span>', '<span class="wr-cap">Day 25, 8:14 am</span>')
sub(r'<span><b>You sent "One question"</b> to 1,214 readers at 8:31 pm: "Your first paid role after a career break\. Would you want this\?"</span>',
    '<span><b>You invited 10 people</b> at 8:31 pm: "I\'m writing for mothers going back to work after a break. Would you read it?"</span>')
rep('<span class="u-subj">Re: One question</span>', '<span class="u-subj">Re: Would you read it?</span>', 6)
for a, b in (('Mon Feb 1, 8:00 am', 'Launch day, 8:00 am'), ('Tue Feb 2, 8:00 am', 'Day 2, 8:00 am'), ('Wed Feb 3, 6:00 pm', 'Last day, 6:00 pm')):
    rep(a + '</small>', b + '</small>')
rep('<span class="u-edt">The Return is open</span><span class="u-eds">Your first paid role after a career break. Doors close Wed Feb 3.</span>',
    '<span class="u-edt">Last call: The Return closes tonight</span><span class="u-eds">Your first paid role after a career break. Doors close at midnight.</span>')
rep('<span class="u-date">Monday, February 1</span>', '<span class="u-date">Last day of the launch</span>')
sub(r'Re: The Return is open<br>', 'Re: Last call<br>', 4)
rep('<div class="a-h"><h2>What you walk away with, week by week.</h2>', '<div class="a-h"><h2>Four weeks. A win every week.</h2>')

# ---- results (new) above the readers' notes
R = [
    ('big', 'Podcast host', 'Jill made <b>$1,500</b> in a month from under 400 subscribers.', 'I\'ve implemented Ana\'s money map and make $1500 over the last month with a less than 400 subscriber base!', 'people/jill.webp', 'Jill Hart', 'Podcast host, World Changer'),
    ('', 'Chess writer', 'One post has converted <b>$3,500</b> in paid subscriptions.', 'I used Ana\'s system to name my best post. It drives much of my profit.', 'people/nate.webp', 'Nate Solon', 'Writes about chess'),
    ('', 'Book coach', '<b>17</b> new paid subscribers in two weeks, after 4.5 years of writing.', 'I launched my 90-Day Write-Grow-Monetize System. 30 paid subscribers in total.', 'people/neera.webp', 'Neera Mahajan', 'Author and book coach'),
    ('', 'Newsletter writer', 'Her 8k newsletter made a few hundred dollars in a year. <b>Three days</b> changed that.', 'I\'ve done more in 3 days toward real revenue generation than in the previous 13 months.', 'people/amaya.webp', 'Amaya Dinesa', 'Self As Source'),
    ('', 'Creator', 'Added <b>$2k</b> in a week, after 9 hours on work that didn\'t pay.', 'The 2-hour model forced me to focus on what actually converts.', 'lab-hourglass.webp', 'Jessy', 'Creator'),
    ('', 'Coach', 'Enrolled an <b>$11k</b> 1:1 client who replied to one of her posts.', 'It all started with Ana helping me identify my "thing" and it\'s really resonating with the right people!', 'people/marni.webp', 'Marni Battista', 'Coach'),
    ('', 'Moved his list', 'Crossed his first <b>$1,000</b>, then <b>$2,000</b>, after moving an 18,000-subscriber list.', 'I joined her bootcamp, and it gave me the clarity and direction I needed to grow on Substack.', 'people/sharyph.webp', 'Sharyph', 'Moved his list from X and LinkedIn'),
]
rz = ''.join('<figure class="rz' + (' ' + c if c else '') + '"><span class="rz-k">' + k + '</span><p class="rz-r">' + r + '</p><blockquote>' + q
             + '</blockquote><figcaption><img class="ini' + (' obj' if 'people/' not in ini else '') + '" src="../img/lab/' + ini + '" alt="" width="36" height="36" loading="lazy"><span><b>' + n + '</b>' + w + '</span></figcaption></figure>' for c, k, r, q, ini, n, w in R)
rep('<div class="a-h"><h2>In their own words.</h2><p>Readers and students of How We Grow, word for word. The words are theirs; the highlighting is mine.</p></div>\n    <div class="nq-g">',
    '<div class="a-h"><h2>People like you, <em>getting paid.</em></h2><p>Coaches, authors, podcasters and teachers, with small lists, in niches you wouldn\'t expect.</p></div>\n'
    '    <div class="rz-g">' + rz + '<p class="rz-note">From my Wall of Love and past programs. Individual results vary and are not typical or guaranteed.</p></div>\n'
    '    <div class="own-h"><b>In their own words.</b><span>Readers and students of How We Grow, word for word. The words are theirs; the highlighting is mine.</span></div>\n'
    '    <div class="nq-g">')
s = s.replace('<section class="a-sec">\n  <div class="a-in">\n    <div class="a-h"><h2>People like you,', '<section class="a-sec" id="results">\n  <div class="a-in">\n    <div class="a-h"><h2>People like you,', 1)
# Jill's older note ($3K) would sit beside her newer number ($1,500) from Ana's draft; the draft wins
sub(r'\s*<figure class="aw-c aw-note"><span class="aw-r">\$3K\+ in a month</span>.*?</figure>', '')
rep('show all 11 wins', 'show all 10 wins')

# ---- the coach and the promises
rep('<div class="a-h"><h2>Bonuses and promises.</h2><p>What every seat includes, and the bonuses that go with joining live this week.</p></div>',
    '<div class="a-h"><h2>Your coach, and my promises.</h2><p>Ana AI Coach checks your work every day between calls. Here\'s what else you can count on.</p></div>')
sub(r'<div class="phz" aria-label="Where we are this week">.*?</div>\s*</div>\s*<div class="live-b">.*?</div></div>',
    '<div class="phz" aria-label="Where we are">\n'
    '      <div class="ph" data-ph="1"><span class="ph-d">Before Dec 8</span><b>Doors are open</b><small>Join early, before the workshop</small><span class="ph-e">open now</span></div>\n'
    '      <div class="ph" data-ph="2"><span class="ph-d">Dec 8 to 10</span><b>The Exit Plan, live</b><small>I walk you through the Lab on Day 2</small><span class="ph-e">during the workshop</span></div>\n'
    '      <div class="ph" data-ph="3"><span class="ph-d">Thu Dec 24</span><b>Doors close</b><small>11:59 pm New York</small><span class="ph-e">the last day to join</span></div>\n'
    '      <div class="ph" data-ph="4"><span class="ph-d">Tue Jan 5</span><b>Day 1</b><small>Everyone starts together</small><span class="ph-e">the first task unlocks</span></div>\n'
    '    </div>')
rep('<span class="coach-k">Included, any hour</span>', '<span class="coach-k">Included, every day</span>')
sub(r'<h3>Ana AI Coach</h3><p>Trained on how I built the newsletter.*?</p>',
    '<h3>Ana AI Coach</h3><p>Trained on how I teach. Between calls, it checks your work as you write it: your invitation, your offer, your price and your sales email. You\'re never stuck waiting a week for an answer.</p>')
sub(r'<ul class="coach-q">.*?</ul>',
    '<ul class="coach-q"><li>What\'s my Exit Number?</li><li>Who is my reader?</li><li>Check my invitation</li><li>Is this price too high?</li><li>Check my sales email</li><li>What do I do next cycle?</li></ul>')
rep('Then ask your list tonight.', 'Then put it in your invitation tonight.')
sub(r'<ul class="prom"><li>(<i>.*?</i>)<b>A missed day costs nothing</b><span>.*?</span></li><li>(<i>.*?</i>)<b>A real person answers</b><span>.*?</span></li>',
    r'<ul class="prom"><li>\1<b>Your first sale, or every penny back</b><span>Do the work and make no sale by February 28, 2027, and you get every penny back. <a href="#guarantee">The three conditions</a>.</span></li>'
    r'<li>\2<b>A real person answers</b><span>Questions before you join? Email <a href="mailto:anaxcalin@gmail.com">anaxcalin@gmail.com</a>. I’d rather you feel sure than rushed.</span></li>')
sub(r'<div class="why2"><b>Why there\'s a deadline</b><p>.*?</p></div>',
    '<div class="why2"><b>Why there\'s a deadline</b><p>Everyone starts together on Tue Jan 5, so we can review your work at the same moments and you\'re never a week behind. That\'s why the doors close on Thu Dec 24 at 11:59 pm New York.</p></div>')

# ---- the guarantee (new), after the coach and promises
SF = '<svg viewBox="282 107 708 708" aria-hidden="true"><use href="#hwg-head"/></svg>'
GQ = ('<section class="a-sec" id="guarantee">\n  <div class="a-in">\n    <div class="gq">\n'
      '      <div><div class="gq-seal">' + SF + '<span>First Sale Guarantee</span></div><span class="gq-k">My First Sale Guarantee</span>'
      '<h2>Your first sale, <em>or every penny back.</em></h2></div>\n'
      '      <div><ol class="gq-c"><li><i>1</i>Complete the 30 daily tasks</li><li><i>2</i>Join at least 3 of the 4 live review calls</li><li><i>3</i>Send your sales email to at least 10 real people</li></ol>\n'
      '        <p class="gq-r">If you\'ve done those three things and haven\'t made a single sale by <b>February 28, 2027</b>, email me your work and get every penny back. On either payment option.</p>\n'
      '        <div class="gq-s"><p>You bring the work. I carry the risk.</p><div><span class="sig">Ana</span><small>Ana Calin · How We Grow</small></div></div></div>\n'
      '    </div>\n  </div>\n</section>\n')
rep('<section class="a-sec" id="buildmap">', GQ + '<section class="a-sec" id="buildmap">')

# ---- January, on the wall calendar
rep('<div class="a-h"><h2>January, start to finish.</h2><p>The program, the AI coach for a year, every workshop I\'ve run, and your launch in front of my readers. One enrollment, 2 payments or 1.</p></div>',
    '<div class="a-h"><h2>January, start to finish.</h2><p>The 30 days, four live reviews with me, the AI coach and three bonuses. One enrollment, 2 payments or 1.</p></div>')
rep('aria-label="January 2027: doors close Mon Dec 21, Day 1 on Mon Jan 4, the launch Feb 1 to 3"',
    'aria-label="January 2027: doors close Thu Dec 24, Day 1 on Tue Jan 5, launched by Jan 25, the last day Mon Feb 1"')


def dc(n, cls='on', em='', dl='', feb=False):
    return ('<div class="dc ' + cls + '"><span class="dn">' + str(n) + ('<small>Feb</small>' if feb else '') + '</span>'
            + ('<em>' + em + '</em>' if em else '') + ('<span class=dl>' + dl + '</span>' if dl else '') + '</div>')


cells = [dc(4, 'out'), dc(5, 'on start', 'Week 1', 'Day 1')] + [dc(n) for n in range(6, 11)] + [dc(11, 'on', '', '10 people invited'), dc(12, 'on', 'Week 2')]
cells += [dc(n) for n in range(13, 18)] + [dc(18, 'on', '', 'Something to buy'), dc(19, 'on', 'Week 3')] + [dc(n) for n in range(20, 25)]
cells += [dc(25, 'launch', '', 'Launch day'), dc(26, 'on', 'Week 4')] + [dc(n) for n in range(27, 32)]
cells += [dc(1, 'on', '', 'Next cycle planned', True)] + [dc(n, 'out', feb=True) for n in range(2, 8)]
sub(r'(<div class="dcal-g">(?:<span>[A-Za-z]{3}</span>){7}).*?(</div>\s*</div>\s*<div class="full-side">)', r'\1' + ''.join(cells) + r'\2')
sub(r'<ol class="keys">.*?</ol>',
    '<ol class="keys"><li><b>Thu Dec 24</b><span>Doors close, 11:59 pm New York.</span></li><li><b>Tue Jan 5</b><span>Day 1. Everyone starts together.</span></li>'
    '<li><b>Jan 5 to 11</b><span>Week 1: Your People</span></li><li><b>Jan 12 to 18</b><span>Week 2: What to Sell</span></li>'
    '<li><b>Jan 19 to 25</b><span>Week 3: Sell It in Writing</span></li><li><b>Jan 26 to Feb 1</b><span>Week 4: Deliver, Read, Repeat</span></li></ol>')
sub(r'<div class="allm"><p>All month</p><ul>.*?</ul></div>',
    '<div class="allm"><p>All month</p><ul><li><b>Ana AI Coach</b><span>feedback every day</span></li><li><b>Live review calls</b><span>four, one a week</span></li>'
    '<li><b>Three bonuses</b><span>yours on day 1</span></li></ul></div>')

# ---- the FAQ (new), before the signed close
FAQ = [
    ('I have no newsletter and no readers. Is it too early?', 'No. Day 1 is your Exit Number, then one reader, one topic and your Substack setup. By day 7 you invite 10 real people.'),
    ('I have a full-time job. Can I really do this?', 'Yes. 30 to 60 minutes a day, one task at a time, with a worksheet for each and feedback from Ana AI Coach every day.'),
    ('I’ve bought courses before and nothing changed. Why is this different?', 'It has a start date, a task every day, four live review calls, feedback every day between calls, and a guarantee that only pays out if you did the work and still didn’t sell.'),
    ('Will you look at my work personally?', 'I review 3 to 5 people\'s work on every live call, 12 to 20 across the Lab. Everyone gets daily feedback from Ana AI Coach. You can add a private 1:1 with me at checkout.'),
    ('My topic isn’t business. Will this work for me?', 'You don’t need to teach business. Health, education, books, coaching, parenting, creative work: the lessons look at who needs your help and what they would pay for.'),
    ('Is there a payment plan?', 'Yes: 2 monthly payments of $850, or $1,500 paid in full. You choose at checkout.'),
    ('Why $1,500?', 'Thirty days, four live reviews with me and the coach cost a little more than one private session with me. Six sales of a $297 offer cover the whole Lab, and if you do the work and make no sale by February 28, 2027, you get every penny back.'),
    ('Can I make money from this?', 'That\'s the point, and the guarantee means you\'re not the only one taking the risk. What you earn depends on what you sell, who you reach and the work you put in, so I can\'t promise you a number.'),
]
FQ = ('<section class="a-sec tint" id="faq">\n  <div class="a-in">\n    <div class="a-h"><h2>Quick answers.</h2><p>The questions people asked most during the workshop week.</p></div>\n    <div class="fq">'
      + ''.join('<details' + (' open' if k == 0 else '') + '><summary><span>' + q + '</span></summary><p>' + a + '</p></details>' for k, (q, a) in enumerate(FAQ))
      + '</div>\n    <p class="fq-more">Something else? Email <a href="mailto:anaxcalin@gmail.com">anaxcalin@gmail.com</a></p>\n  </div>\n</section>\n')
rep('<section class="sign">', FQ + '<section class="sign">')

# ---- the signed close and the footer
rep('<h2>Your first offer, sent to the readers who already trust you.</h2>', '<h2>Start January knowing exactly what to do.</h2>')
sub(r'<p class="sign-lede">The three days wrote it\..*?</p>\s*<p class="sign-lede">Round 1 runs.*?</p>',
    '<p class="sign-lede">On January 5, bring the idea you had during the workshop. If you\'ve already started, bring the draft.</p>\n'
    '    <p class="sign-lede">The Exit Lab runs Tue Jan 5 to Mon Feb 1, 2027. Doors close Thu Dec 24 at 11:59 pm New York.</p>')
rep('<span>Start my first paid offer, <span data-btnp>$850 today</span></span></a>', '<span>Yes, I want my first sale, <span data-btnp>$850 today</span></span></a>')
rep('<a href="#checkout" data-toorder>See both options</a>. Secure checkout.</p>', '<a href="#checkout" data-toorder>See both options</a>. Covered by my First Sale Guarantee.</p>')
rep('data-keep>Read everything inside the 30 days</a>', 'data-keep>Read everything inside The Exit Lab</a>')
rep('<span class="ft-t"><span data-prog>The Exit Lab</span>, Round 1: Mon Jan 4 to Wed Feb 3, 2027. Doors close Mon Dec 21, 11:59 pm New York.</span>',
    '<span class="ft-t"><span data-prog>The Exit Lab</span>: Tue Jan 5 to Mon Feb 1, 2027. Doors close Thu Dec 24, 11:59 pm New York.</span>')
rep('<a href="mailto:sean@theafterharvest.com">sean@theafterharvest.com</a></span>', '<a href="mailto:anaxcalin@gmail.com">anaxcalin@gmail.com</a></span>')
rep('The quotes are word for word; the highlighting is Ana\'s. No refunds outside Ana\'s promise.</p>',
    'The quotes are word for word; the highlighting is Ana\'s. The results are from Ana\'s Wall of Love and past programs; individual results vary and are not typical or guaranteed. Refunds follow Ana\'s First Sale Guarantee.</p>')

# ---- the live event (Sean, Dec 2: "make the sales page more connected to the 3-day event, with more urgency ... like
# live selling", "tiny design details that, when you put them together ... 'Oh, this is live'", "the dark colors ...
# a very, very dark brown", "fix the sticky header ... it looks random"). /program's header, phone bar and event layer,
# sized for the short page. Styles: assets/join-lab.css (the end). Clock: assets/join-event.js (a copy of /program's).
EYES = re.search(r'<path class="sf-eyes" d="([^"]+)"', s).group(1)
MOUTH = re.search(r'<path class="sf-mouth" d="([^"]+)"', s).group(1)
rep('</g></defs></svg>\n<div class="sticky-wrap">',
    '</g><g id="sf-face"><use href="#hwg-head"/><path d="' + EYES + '" fill="#1A1412"/><path d="' + MOUTH + '" fill="#1A1412"/></g></defs></svg>\n<div class="sticky-wrap">')
SFB = '<span class="sf-b" aria-hidden="true"><svg viewBox="282 107 708 708"><use href="#sf-face"/></svg></span>'
ARR = '<svg class="ar" viewBox="0 0 16 16" aria-hidden="true"><path d="M4.5 11.5 11.5 4.5M5.5 4.5h6v6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CDU = ''.join('<span class="lcd-u' + (' s' if k == 's' else '') + '"><b data-cd="' + k + '">00</b><small>' + w + '</small></span>' + ('' if k == 's' else '<span class="lcd-c" aria-hidden="true">:</span>')
              for k, w in (('d', 'days'), ('h', 'hrs'), ('m', 'min'), ('s', 'sec')))
HX = ('<!-- the header (/program\'s): one cream bar, her mark and the name, the time and the ticket as an espresso pair; the red pill only while '
      'Ana is live, the thin event line only during the event -->\n'
      '<header class="hx" id="hx">\n  <div class="hx-bar">\n'
      '    <a class="hx-id" href="#top" aria-label="The Exit Lab with Ana Calin, to the top"><img src="../img/mark.png" alt="" width="34" height="34">'
      '<span><b>The Exit Lab</b><small data-local-close>with Ana Calin · Jan 5 to Feb 1</small></span></a>\n'
      '    <span class="hx-live" data-ev-air hidden><i></i><b data-ev-airtxt>Live now · Day 2</b></span>\n'
      '    <div class="lcd hx-cd" role="timer" aria-label="Time until doors close"><span class="lcd-k"><i></i><span data-cd-label>Doors close in</span></span>' + CDU + '</div>\n'
      '    <span class="hx-shut" data-ev-shut hidden><i></i>Doors closed <b>Thu Dec 24</b></span>\n'
      '    <a class="btn sm" href="#checkout" data-join data-cta="header" data-closed-text="Get on the list">' + SFB
      + '<span class="bt">Join <small class="bq" data-btnp>$850 today</small></span>' + ARR + '</a>\n'
      '    <span class="hx-prog" aria-hidden="true"><i data-ev-fill></i></span>\n'
      '  </div>\n</header>\n'
      '<div class="pbar lab-pbar" id="pbar" role="region" aria-label="The Exit Lab, doors close">\n'
      '  <img class="pb-ic" src="../img/mark.png" alt="" width="38" height="38">\n'
      '  <span class="pb-t"><small data-pb-note><span>The Exit Lab</span><span class="pb-x"> · with Ana Calin</span></small><b class="pb-d">Jan 5 to Feb 1</b></span>\n'
      '  <span class="pb-cd"><small data-cd-label>Doors close in</small><b class="pb-n"><span data-cd="d">00</span><i>d</i> <span data-cd="h">00</span><i>h</i> <span data-cd="m">00</span><i>m</i> <span data-cd="s">00</span><i>s</i></b></span>\n'
      '</div>\n')
sub(r'<div class="sticky-wrap">.*?<a class="sticky-cta"[^>]*>[^<]*</a>\n</div></div>\n', HX)
# the brand line and the facts ticker under it (a news crawl of real lines; it stops under the pointer)
rep('<header class="brandhead">', '<header class="brandhead" id="top">')
rep('Jan 5 to Feb 1: <b>2 payments of $850, or $1,500</b></div></header>',
    'Jan 5 to Feb 1: <b data-ev-price>2 payments of $850, or $1,500</b></div></header>')
FACTS = ['Doors close Thu Dec 24, 11:59 pm New York', 'Everyone starts together Tue Jan 5', 'First Sale Guarantee: your first sale, or every penny back',
         '$1,500, or 2 payments of $850', '4 live review calls with Ana', 'Ana AI Coach, every day']
TICK = ('<div class="ev-tick" role="marquee" aria-label="The facts, in one line"><b class="ev-tk-k"><i></i><span data-ev-tkk>The Exit Plan</span></b>'
        '<div class="ev-tk-v"><div class="ev-tk-t"><span data-ev-tkline class="ev-hot"></span>' + ''.join('<span>' + f + '</span>' for f in FACTS)
        + '<span data-ev-tkline class="ev-hot" aria-hidden="true"></span>' + ''.join('<span aria-hidden="true">' + f + '</span>' for f in FACTS) + '</div></div></div>\n')
rep('or $1,500</b></div></header>\n', 'or $1,500</b></div></header>\n' + TICK)
# the hero's kicker follows the day; the order card carries the time the doors opened, live
rep('<p class="by"><img src="../img/real/ana-real-b.webp" alt="">', '<p class="ev-kick" data-ev-kick></p>\n        <p class="by"><img src="../img/real/ana-real-b.webp" alt="">')
sub(r'(<div class="rl-h"><span><span data-prog>The Exit Lab</span><small>Tue Jan 5 to Mon Feb 1, 2027</small></span><b>\$1,500</b></div>)',
    r'\1\n          <p class="ev-stamp soon" data-ev-stamp><span>Doors are open now</span><span class="st-t"> · live on Day 2, Wed Dec 9</span></p>')
# every Join button says where it is (utm_content at checkout: the button, then the plan)
rep('<a class="cta cta-buy join has-sf" href="#" data-join>', '<a class="cta cta-buy join has-sf" href="#" data-join data-cta="order">')
rep('<a class="sbtn join has-sf" href="#" data-join>', '<a class="sbtn join has-sf" href="#" data-join data-cta="close">')
# phones: the ticket at the bottom once the order card has gone by (the old pill's button)
JBAR = ('<div class="jbar" id="jbar"><a class="btn" href="#checkout" data-join data-cta="mbar" data-closed-text="Get on the list">' + SFB
        + '<span class="bt">Join The Exit Lab <small class="bq" data-btnp>$850 today</small></span>' + ARR + '</a></div>\n')
rep('<script>window.OFFER_PAGE = \'join\';</script>', JBAR + '<script>window.OFFER_PAGE = \'join\';</script>')
rep('<script src="../assets/offer-lab.js"></script>', '<script src="../assets/offer-lab.js"></script>\n<script src="../assets/join-event.js"></script>')
# the Exit Lab page counter (Thea, Dec 10): views and checkout clicks, no cookies (assets/ep-count.js, api/ep-hit.js)
rep('</body>', '<script src="../assets/ep-count.js"></script>\n</body>')
rep('Script: ../assets/offer-lab.js (a copy of offer.js, ThriveCart checkout). -->',
    'Script: ../assets/offer-lab.js (a copy of offer.js, ThriveCart checkout). The live event layer and the header (/program\'s, '
    'Dec 2): ../assets/join-event.js and the end of ../assets/join-lab.css. -->')

# ---- Winnow's review (Dec 2), items 31 to 35
# 31: no "Example", "Illustration" or "Test mode" labels on the screens (the footer says they are examples); the card
# field shows only its last four digits, the name field the reader's
sub(r'<span class="u-ex">(?:Example|Illustration)</span>', '', 6)
sub(r'\s*<span class="u-tm">Test mode</span>', '')
rep('data-cps="22">4242 4242 4242 4242</span>', 'data-cps="22">•••• 4242</span>')
rep('data-cps="20">Test payment</span>', 'data-cps="20">Your reader</span>')
rep('<b>Test payment succeeded</b>', '<b>Payment succeeded</b>')
# 33: her traced signature in place of the typed "Ana" (tools/offer-pages/parts/sig.html, /program's), on the guarantee
# card and the signed close; each copy gets its own ids so the two pens write separately (assets/join-event.js)
SIG = open('tools/offer-pages/parts/sig.html').read().strip()
SIG_IDS = re.findall(r'id="(sig[a-z]+)"', SIG)
assert sorted(SIG_IDS) == ['sigink', 'sigm', 'signib', 'sigsoft'], SIG_IDS


def sig(suffix, cls):
    t = SIG
    for i in SIG_IDS:
        t = t.replace('id="' + i + '"', 'id="' + i + suffix + '"').replace('url(#' + i + ')', 'url(#' + i + suffix + ')')
    return t.replace('<span class="sig-w">', '<span class="sig-w ' + cls + '">', 1)


rep('<div><span class="sig">Ana</span><small>Ana Calin · How We Grow</small></div>', '<div>' + sig('-g', 'gq-sig') + '<small>Ana Calin · How We Grow</small></div>')
rep('<span class="sig">Ana</span>\n    <a class="sign-more"', sig('-c', 'sign-sig') + '\n    <a class="sign-more"')
# 35: the phone ticket says the price; no date, time or amount ever splits across two lines
rep('<span class="bt">Join The Exit Lab <small class="bq" data-btnp>$850 today</small></span>', '<span class="bt">Join · <small class="bq" data-btnp>$850 today</small></span>')
MON = r'(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)'
DAY = r'(?:(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*,? )?' + MON + r' \d{1,2}\b(?:, \d{4})?'
NW = re.compile(DAY + r'(?: to (?:' + DAY + r'|\d{1,2}\b(?:, \d{4})?))?'                    # Thu Dec 24 · Jan 26 to Feb 1 · Jan 5 to 11
                r'|\b\d{1,2} to (?:' + MON + r' )?\d{1,2}\b'                                 # 26 to Feb 1 · 5 to 11
                r'|\b\d{1,2}(?::\d{2})? ?(?:am|pm)\b(?: New York)?'                          # 11:59 pm New York
                r'|\$\d(?:[\d,.]*\d)?(?:[kKM]\b)?(?: (?:today|each))?')                            # $850 today · $1,500 · $1.4M
# ---- Winnow on the offer short with its layout locked (Sean, Dec 2: "keep it as it is, especially the top part. Just
# change some stuff, like the content and some design, but I kind of want to really keep the layout"). Same sections, grid
# and order; directives 1 to 10 and the polish list. Styles: the end of assets/join-lab.css.
# 1: Ana's studio photo, in the note's byline (a round crop of her face) and her numbers card
rep('<p class="by"><img src="../img/real/ana-real-b.webp" alt="">A note from Ana, after the workshop</p>',
    '<p class="by"><span class="by-ph"><img src="../img/real/ana-studio.webp" alt="" width="720" height="1280"></span><span data-ev-by>A note from Ana, after the workshop</span></p>')
rep('<div class="host"><img src="../img/real/ana-real-b.webp" alt="Ana Calin">', '<div class="host"><img src="../img/real/ana-studio.webp" alt="Ana Calin" width="720" height="1280">')
# 2: the note's picture: /program's painted still life (tools/offer-pages/parts/v6-inside.html), at the column's width,
# every word 12 px or more, no tape; phones keep the one readable crop of Day 1 (band-01-m)
STILL = ('<div class="value-shot">\n'
         '        <div class="jsl" role="img" aria-label="Inside The Exit Lab: today\'s task on the laptop, Ana AI Coach on the phone, and your reader written down">\n'
         '          <div class="sl-lap"><div class="sl-tb"><i></i><i></i><i></i><span><svg viewBox="0 0 12 14" aria-hidden="true"><rect x="1.5" y="6" width="9" height="7" rx="1.6"/><path d="M3.5 6V4.3a2.5 2.5 0 0 1 5 0V6" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>howwegrowtoday.com/exit-lab</span></div>\n'
         '            <div class="sl-scr"><div class="sl-bar"><img src="../img/mark.png" alt=""><b>The Exit Lab</b><em>Week 1</em></div>\n'
         '              <small>Week 1 · Day 3</small><b class="sl-t">Choose your reader</b>\n'
         '              <ul><li class="d">List who asks you for help</li><li class="d">Pick the one you most want to help</li><li>Write her in one line</li></ul>\n'
         '              <span class="sl-btn">Mark as done</span></div></div>\n'
         '          <div class="sl-ph">\n'
         '            <div class="sl-ps"><div class="sl-ph-h"><img src="../img/mark.png" alt=""><b>Ana AI Coach</b></div>\n'
         '              <span class="me">Is my reader too broad? “Women going back to work.”</span><span class="ai">Narrow it: mothers going back after a one to five year break. They’re the ones asking you.</span><span class="me">That’s her. Writing it down.</span></div></div>\n'
         '          <div class="sl-sheet"><img src="../img/vip/paint/sub-sheet.webp" alt="" width="600" height="700"><p><small>Day 3 · my reader</small>Mothers going back to work after a career break.</p></div>\n'
         '        </div></div>')
sub(r'<div class="value-shot">.*?</div></div></div>(?=\s*<div class="host">)', STILL.replace('\\', r'\\'))
# 5: the six parts: a painted piece each (/program's), a number, a Bonus pill on the three bonuses, a bigger title
PARTS = [('dk-tagback', ''), ('mini-rev', ''), ('mini-wa', ''), ('dk-box', 'Bonus'), ('mini-rec', 'Bonus'), ('ws-sm', 'Bonus')]
_k = iter(range(6))


def _part(m):
    k = next(_k); art, pill = PARTS[k]
    return ('<div class="inc"><img class="inc-art" src="../img/vip/paint/' + art + '.webp" alt="" width="72" height="72" loading="lazy"><div>'
            '<span class="inc-m"><b>' + '%02d' % (k + 1) + '</b>' + ('<i>' + pill + '</i>' if pill else '') + '</span><h3 class="inc-title">')


s, _n = re.subn(r'<div class="inc"><img class="mk" src="\.\./img/mark\.png" alt=""><div><h3 class="inc-title">', _part, s)
assert _n == 6, _n
rep('including my full workshop Your First $1K After Corporate,', 'including my full workshop <b>Your First $1K After Corporate</b>,')   # polish: the workshop's title
# 6: the guarantee: her painted wax seal, no ribbon (the paragraph and numbers in her sans, the signature in pink: CSS)
sub(r'<div class="gq-seal">.*?</div>', '<div class="gq-seal"><img src="../img/vip/paint/seal.webp" alt="" width="260" height="260"></div>')
# 7: the FAQ's lead (the questions themselves are in FAQ above)
rep('<p>The questions people asked most during the workshop week.</p>', '<p>If you\'re still deciding, start here.</p>')
# 8: her readers, as she counts them; the coach's label
rep('<span><b>80,000</b>readers today</span>', '<span><b><i>about</i> 80,000</b>readers today</span>')
rep('<small>Trained on how Ana built How We Grow</small>', '<small>Trained on how Ana teaches</small>')
# 9: the coach's questions as honest text (they are things to ask it, not buttons)
rep('<ul class="coach-q"><li>', '<ul class="coach-q" aria-label="Things to ask it"><li class="coach-ask">Ask it:</li><li>')
# polish: the receipt's three bonuses tagged as bonuses
for a in ('the Bonus Vault', 'The Exit Plan recordings', 'the worksheet pack'):
    rep('<li><span>Bonus: ' + a + '</span><i></i><em>Included</em></li>', '<li class="rl-b"><span>' + a[0].upper() + a[1:] + '</span><i></i><em>Bonus</em></li>')
# polish: the guarantee note in the order column carries the seal
rep('<div class="co-note"><b>My First Sale Guarantee.</b>', '<div class="co-note co-g"><img class="co-seal" src="../img/vip/paint/seal.webp" alt="" width="260" height="260"><b>My First Sale Guarantee.</b>')
# polish: the brand line follows the plan picked in the order card
rep('<b data-ev-price>2 payments of $850, or $1,500</b>', '<b data-ev-price data-planline>2 payments of $850, or $1,500</b>')
# polish: a painted sticker on each result (/program's wall does the same)
for k, o in (('Podcast host', 'lab-mic'), ('Chess writer', 'lab-knight'), ('Book coach', 'lab-book'), ('Newsletter writer', 'lab-mirror'),
             ('Coach', 'lab-cups'), ('Moved his list', 'lab-parcel')):
    sub(r'(<figure class="rz(?: big)?">)(<span class="rz-k">' + re.escape(k) + '</span>)',
        r'\1<img class="rz-o" src="../img/lab/' + o + r'.webp" alt="" width="84" height="84" loading="lazy">\2')
# polish: on phones the two card rows say they swipe
rep('or guaranteed.</p></div>\n    <div class="own-h">', 'or guaranteed.</p></div>\n    <p class="sw-hint" aria-hidden="true">Swipe for more</p>\n    <div class="own-h">')
rep('</figure></div>\n    <!-- the wins:', '</figure></div>\n    <p class="sw-hint nq-hint" aria-hidden="true">Swipe for more</p>\n    <!-- the wins:')
# polish: January's milestones carry a painted piece
for lab, o in (('Day 1', 'dk-sunflower'), ('10 people invited', 'lab-invites'), ('Something to buy', 'lab-offer'), ('Launch day', 'lab-boat'), ('Next cycle planned', 'planner')):
    src = '../img/vip/paint/' if o in ('dk-sunflower', 'planner') else '../img/lab/'
    sub(r'(<span class=dl>' + re.escape(lab) + '</span>)', r'<img class="dc-o" src="' + src + o + r'.webp" alt="" loading="lazy">\1')
# polish: each week's "You keep" carries what you keep, painted
_w = iter(['../img/lab/lab-invites.webp', '../img/lab/lab-offer.webp', '../img/vip/paint/env.webp', '../img/vip/paint/planner.webp'])
s, _n = re.subn(r'<span class="wr-keep"><img class="mk" src="\.\./img/mark\.png" alt="">', lambda m: '<span class="wr-keep"><img class="wk-o" src="' + next(_w) + '" alt="" loading="lazy">', s)
assert _n == 4, _n
# polish: the promises carry painted pieces
_p = iter(['../img/vip/paint/seal.webp', '../img/vip/paint/env.webp', '../img/vip/paint/dk-stamp.webp'])
_seg = s[s.find('<ul class="prom">'):]; _seg = _seg[:_seg.find('</ul>')]
_new, _n = re.subn(r'<i><svg.*?</svg></i>', lambda m: '<i><img src="' + next(_p) + '" alt="" loading="lazy"></i>', _seg, flags=re.S)
assert _n == 3, _n
s = s.replace(_seg, _new, 1)
# polish: the hero's line keeps "with me" and "in January." whole
rep('<h1 class="value-h1">Come launch it <em>with me in January.</em></h1>', '<h1 class="value-h1">Come launch it <em><no-br>with me</no-br> <no-br>in January.</no-br></em></h1>')
# polish: once doors close, these say so (assets/join-event.js swaps them)
rep('<p class="sign-lede">The Exit Lab runs Tue Jan 5 to Mon Feb 1, 2027. Doors close Thu Dec 24 at 11:59 pm New York.</p>',
    '<p class="sign-lede" data-closed="The Exit Lab runs Tue Jan 5 to Mon Feb 1, 2027. Doors closed Thu Dec 24 at 11:59 pm New York.">The Exit Lab runs Tue Jan 5 to Mon Feb 1, 2027. Doors close Thu Dec 24 at 11:59 pm New York.</p>')
rep('<span class="ft-t"><span data-prog>The Exit Lab</span>: Tue Jan 5 to Mon Feb 1, 2027. Doors close Thu Dec 24, 11:59 pm New York.</span>',
    '<span class="ft-t" data-closed="The Exit Lab: Tue Jan 5 to Mon Feb 1, 2027. Doors closed Thu Dec 24, 11:59 pm New York."><span data-prog>The Exit Lab</span>: Tue Jan 5 to Mon Feb 1, 2027. Doors close Thu Dec 24, 11:59 pm New York.</span>')
rep('<li><b>Thu Dec 24</b><span>Doors close, 11:59 pm New York.</span></li>', '<li><b>Thu Dec 24</b><span data-closed="Doors closed, 11:59 pm New York.">Doors close, 11:59 pm New York.</span></li>')
sub(r'(<div class="why2"><b>Why there\'s a deadline</b>)<p>(Everyone starts together on Tue Jan 5, so we can review your work at the same moments and you\'re never a week behind\. That\'s why the doors )close( on Thu Dec 24 at 11:59 pm New York\.)</p>',
    r'\1<p data-closed="Everyone starts together on Tue Jan 5, so we can review your work at the same moments and you’re never a week behind. That’s why the doors closed on Thu Dec 24 at 11:59 pm New York.">\2close\3</p>')
# polish: a line under the closing button that follows the event (assets/join-event.js writes it)
rep('<p class="msg soon">Doors open Wed Dec 9, live on Day 2.</p>\n    <p class="sign-fine">', '<p class="msg soon">Doors open Wed Dec 9, live on Day 2.</p>\n    <p class="ev-closeline" data-ev-closeline></p>\n    <p class="sign-fine">')
# 10: one type system: Instrument Serif and Manrope (no Newsreader)
rep('&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400', '')
# typography: apostrophes inside words become real ones (the page mixed ' and ’)
_h, _b = s.split('<body>', 1)
_parts, _skip = re.split(r'(<[^>]+>)', _b), 0
for _i, _t in enumerate(_parts):
    if _t.startswith('<'):
        _m = re.match(r'<(/?)(script|style|svg|title)\b', _t)
        if _m: _skip += -1 if _m.group(1) else (0 if _t.endswith('/>') else 1)
    elif not _skip:
        _parts[_i] = re.sub(r"(?<=[A-Za-z])'(?=[A-Za-z])|(?<=s)'(?= )", '’', _t)
s = _h + '<body>' + ''.join(_parts)

head, body = s.split('<body>', 1)
parts, skip = re.split(r'(<[^>]+>)', body), 0
for k, t in enumerate(parts):
    if t.startswith('<'):
        m = re.match(r'<(/?)(script|style|svg|title)\b', t)
        if m: skip += -1 if m.group(1) else (0 if t.endswith('/>') else 1)
    elif not skip and t.strip():
        parts[k] = NW.sub(lambda m: '<no-br>' + m.group(0) + '</no-br>', t)   # its own tag: no span rule of the page's reaches it
s = head + '<body>' + ''.join(parts)

# the brand (Sean, Dec 2: "Yes, place it"): the flask is the mark. The flask and the wordmark in the header and on the
# order line, the flask tile in the phone bar and as the favicon, the arch seal on the guarantee (round 2, flask primary)
B = '../img/lab/brand/'
sub(r'<link rel="icon" href="\.\./img/fav/favicon\.ico[^"]*" sizes="any">\n<link rel="icon" type="image/png" sizes="32x32" href="[^"]*">\n'
    r'<link rel="icon" type="image/png" sizes="192x192" href="[^"]*">\n<link rel="apple-touch-icon" href="[^"]*">',
    '<link rel="icon" href="' + B + 'favicon.svg" type="image/svg+xml">\n<link rel="icon" type="image/png" sizes="32x32" href="' + B + 'favicon-32.png">\n'
    '<link rel="icon" type="image/png" sizes="192x192" href="' + B + 'favicon-192.png">\n<link rel="apple-touch-icon" href="' + B + 'apple-touch-icon.png">')
rep('<img src="../img/mark.png" alt="" width="34" height="34"><span><b>The Exit Lab</b>',
    '<img class="hx-fl" src="' + B + 'flask.svg" alt="" width="17" height="34"><span><b class="hx-wm"><img src="' + B + 'wordmark.svg" alt="The Exit Lab" width="115" height="22"></b>')
rep('<img class="pb-ic" src="../img/mark.png" alt="" width="38" height="38">',
    '<img class="pb-ic pb-lab" src="' + B + 'favicon.svg" alt="" width="38" height="38">')
rep('<div class="rl-h"><span><span data-prog>The Exit Lab</span><small>',
    '<div class="rl-h"><img class="rl-fl" src="' + B + 'flask.svg" alt="" width="24" height="50"><span><img class="rl-wm" src="' + B + 'wordmark.svg" alt="The Exit Lab" width="136" height="26"><small>')
rep('<div class="gq-seal"><img src="../img/vip/paint/seal.webp" alt="" width="260" height="260"></div>',
    '<div class="gq-seal gq-arch"><img src="' + B + 'seal-arch.svg" alt="The Exit Lab seal" width="164" height="224"></div>')

# nothing old left
for old in ('Dec 21', 'Jan 4', 'Feb 3', 'Round 1', 'founding', 'do-the-work', '16,907', 'sean@theafterharvest', 'audit', 'data-calls', 'data-bname', 'data-safety'):
    assert old not in s, old
s = s.replace('This post will be emailed to 1,214 subscribers and published on Back to Work.', 'This post will be emailed to your subscribers and published on Back to Work.')   # no invented subscriber count (Winnow realism)
s = re.sub(r'<b>Sent</b><span>to 1,214 subscribers, ', '<b>Sent</b><span>to your subscribers, ', s)
assert '1,214' not in s
import hashlib, os

# ---- Dec 5 (Sean: "a little bit more design distinction ... more colors, but still focused"; Winnow's plan, part B):
# the layout stays; colour now says what each part is. Styles: assets/join9.css (loaded last).
rep('<link rel="stylesheet" href="../assets/join-lab.css">', '<link rel="stylesheet" href="../assets/join-lab.css">\n<link rel="stylesheet" href="../assets/join9.css">')
s = s.replace('<body>', '<body data-v="9">', 1)
# Sean (Dec 5): "Shouldn't the first option be 1,500?" Pay in full comes first and is chosen when the page opens (offer-lab.js reads data-plan0)
s = s.replace('<body data-v="9">', '<body data-v="9" data-plan0="full">', 1)
s = re.sub(r'(<div class="tg"[^>]*>)(<button type="button" data-plan="plan" aria-pressed="true">.*?</button>)(<button type="button" data-plan="full" aria-pressed="false">.*?</button>)',
           lambda m: m.group(1) + m.group(3).replace('aria-pressed="false"', 'aria-pressed="true"') + m.group(2).replace('aria-pressed="true"', 'aria-pressed="false"'), s)
rep('<div class="band"><b>The Exit Lab.</b> Here’s what you get</div>', '<div class="band b-get"><b>The Exit Lab.</b> Here’s what you get</div>')
rep('<div class="band">Three bonuses, yours on day 1</div>', '<div class="band b-bonus">Three bonuses, yours on day 1</div>')   # soft pink: the bonuses never outrank the core (Winnow round 2)
def _wk(n):   # the Lab's weeks run Tuesday to Monday: Jan 5 to 11, 12 to 18, 19 to 25, Jan 26 to Feb 1
    return 4 if n < 5 else 1 if n <= 11 else 2 if n <= 18 else 3 if n <= 25 else 4   # 1 is Feb 1
s = re.sub(r'<div class="dc on([^"]*)"><span class="dn">(\d+)</span>', lambda m: '<div class="dc on' + m.group(1) + ' k' + str(_wk(int(m.group(2)))) + '"><span class="dn">' + m.group(2) + '</span>', s)
# the photos Sean makes in Gemini (assets/offer/GEMINI-PHYSICAL-dec5.md) go in as soon as they exist in img/lab/real/
R9 = 'img/lab/real/'
if os.path.exists(R9 + 'kit.webp'):
    rep('<div class="band b-get"><b>The Exit Lab.</b> Here’s what you get</div>', '<div class="band b-get"><b>The Exit Lab.</b> Here’s what you get</div><figure class="j9-kit"><img src="../' + R9 + 'kit.webp" alt="Pictured as objects: the computer, the phone, the day pad, the workbook, the Vault box and the certificate" loading="lazy"><figcaption>Shown as objects so you can see it all at once. Everything in The Exit Lab is online.</figcaption></figure>')
for k, f in (('01', '01-days'), ('02', '02-calls'), ('03', '03-coach'), ('04', '04-vault'), ('05', '05-recordings'), ('06', '06-worksheets')):
    if os.path.exists(R9 + f + '.webp'):
        s = re.sub(r'<img class="inc-art" src="[^"]+"([^>]*)><div><span class="inc-m"><b>' + k + '</b>', '<img class="inc-art inc-ph" src="../' + R9 + f + '.webp"\\1><div><span class="inc-m"><b>' + k + '</b>', s, count=1)

def _ver(m):   # every asset link carries a hash of the file, so a CDN never serves a stale copy (as on /program)
    f = os.path.join('assets', m.group(1))
    return '../assets/' + m.group(1) + ('?v=' + hashlib.md5(open(f, 'rb').read()).hexdigest()[:10] if os.path.exists(f) else '')
s = re.sub(r'\.\./assets/([\w./-]+\.(?:css|js))(?:\?v=[\w]+)?', _ver, s)
open('join/index.html', 'w').write(s)
print('join/index.html', len(s))
