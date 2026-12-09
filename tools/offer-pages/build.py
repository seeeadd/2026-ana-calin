#!/usr/bin/env python3
"""Builds the offer long (/program, v8) from tools/offer-pages/program-v8.src.html.

Fills in, from Ana's approved registration page (index.html): {{SPRITE}} (her symbols: the sunflower #sf, the arrow
#arr ...) and {{VIL}} (the footer village); from tools/offer-pages/parts/: {{INC:name}} (the v6 pieces Sean kept, the
December calendar, her signature); and from the data below: {{WALL1}} {{WALL2}} (the wall of love) and {{BOARD}}
(January, all 30 tasks). Every fact here is Ana's (her drafts, chosen by Sean Dec 2) or a real reader's own words.

/join is not built here: Sean chose the v6 design with the new offer (Dec 2), built by tools/offer-pages/join_from_v6.py.
The v7 sources (program.src.html, join.src.html) are kept as sources only.
Run from anywhere: python3 tools/offer-pages/build.py"""
import os, re, html as H
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = os.path.join(R, 'tools/offer-pages')
reg = open(os.path.join(R, 'index.html')).read()
i = reg.find('<symbol id="sf"'); a = reg.rfind('<svg', 0, i); b = reg.find('</svg>', reg.find('<symbol id="tk"', i)) + 6
sprite = reg[a:b]
assert '<symbol id="arr"' in sprite and sprite.count('<svg') >= 1
i = reg.find('<svg class="ft-vil"'); vil = reg[i:reg.find('</svg>', i) + 6]

# ---- the wall of love: the named results (each with her painted object), readers' real screenshots, readers' notes
RES = [
    ('mic', 'Jill made <b>$1,500</b> in a month from under 400 subscribers.', 'I’ve implemented Ana’s money map and make $1500 over the last month with a less than 400 subscriber base!', 'Jill Hart', 'Podcast host, World Changer'),
    ('knight', 'One post has converted <b>$3,500</b> in paid subscriptions.', 'I used Ana’s system to name my best post. It drives much of my profit.', 'Nate Solon', 'Writes about chess'),
    ('book', '<b>17</b> new paid subscribers in two weeks, after 4.5 years of writing.', 'I launched my 90-Day Write-Grow-Monetize System. 30 paid subscribers in total.', 'Neera Mahajan', 'Author and book coach'),
    ('mirror', 'Her 8k newsletter made a few hundred dollars in a year. <b>Three days</b> changed that.', 'I’ve done more in 3 days toward real revenue generation than in the previous 13 months.', 'Amaya Dinesa', 'Self As Source'),
    ('hourglass', 'Added <b>$2k</b> in a week, after 9 hours on work that didn’t pay.', 'The 2-hour model forced me to focus on what actually converts.', 'Jessy', 'Creator'),
    ('cups', 'Enrolled an <b>$11k</b> 1:1 client who replied to one of her posts.', 'It all started with Ana helping me identify my “thing” and it’s really resonating with the right people!', 'Marni Battista', 'Coach'),
    ('parcel', 'Crossed his first <b>$1,000</b>, then <b>$2,000</b>, after moving an 18,000-subscriber list.', 'I joined her bootcamp, and it gave me the clarity and direction I needed to grow on Substack.', 'Sharyph', 'Moved his list from X and LinkedIn'),
]
SHOTS = [
    ('highticket', '27 → 88 in 15 days', 'From 27 to 88 subscribers in 15 days', 900, 364, 'The High-Ticket Closer'),
    ('suzanne', '+3 paid in week 1', 'Suzanne: #62 Rising, 16 subscribers and 3 paid in a week', 900, 388, 'Suzanne Harrison'),
    ('kwame', '+18 in 30 days', 'Kwame: +18 subscribers, 2 paid away from double digits', 900, 353, 'Kwame Twumasi-Ankrah'),
    ('asteria', 'First 100 subs', 'Asteria: first 100 subs', 900, 555, 'Asteria Rose'),
    ('jessica', '52 subscribers', 'Jessica: woke up to 52 subscribers', 900, 275, 'Jessica Donovan'),
    ('jenna', 'Raised her price', 'Jenna: increased the price, updated paid subscription', 900, 378, 'Jenna Garagiola'),
    ('stephanie', 'Rebranded in week 1', 'Stephanie: rebranded her Substack in week one', 900, 265, 'Stephanie Frank'),
    ('malinda', 'A name she loves', 'Malinda: first week of the challenge has been amazing', 900, 342, 'Malinda Zarate'),
    ('andrea', 'On the hot seat', 'Andrea on the Thursday hot seat', 900, 333, 'Andrea Dell'),
    ('lab-jessy', '+$2k in a week', 'Jessy: the 2-hour model added $2k to my revenue in a week', 580, 510, 'Jessy'),
    ('lab-marni', 'An $11k 1:1 client', 'Marni: enrolled an 11k 1-1 client who responded to a post', 813, 900, 'Marni Battista'),
    ('lab-juliana', 'Her first paid subscriber', 'Juliana: started implementing what she learned from Ana and saw her first paid subscriber', 618, 900, 'Juliana S.'),
]
NOTES = [
    ('adora', 'I finally see <mark>the possibility of monetizing</mark> here!', 'Adora Lee', 'Reader, Apr 2025'),
    ('gustavo', 'Can I just say that <mark>you have over delivered</mark>. Wow! It’s nice to have a clear map.', 'Gustavo Karakey', 'Student, Apr 2025'),
    ('annemarie', 'You are wicked smart and share such valuable information … <mark>you are helping me do just that</mark>.', 'Anne-Marie Duchene', 'Reader, Apr 2025'),
    ('hilde', 'Thank you so much, this was <mark>so worth my time and money</mark>', 'Hilde Palladino', 'Student, May 2025'),
    ('sue', 'I was particularly thrilled about the content strategy and <mark>how that was all interrelated with the paywall strategy</mark>.', 'Sue Bolton', 'Student, Apr 2025'),
    ('jeanette', 'What a <mark>brilliant, actionable, organised, inspiring</mark> bootcamp. Thank you, Ana.', 'Jeanette Martin', 'Student, Apr 2025'),
]


PHOTO = {'Jill Hart': 'jill', 'Nate Solon': 'nate', 'Neera Mahajan': 'neera', 'Amaya Dinesa': 'amaya', 'Jessy': 'jessy', 'Marni Battista': 'marni', 'Sharyph': 'sharyph'}


STARS = '<span class="wc-st" aria-label="5 stars">' + '<i></i>' * 5 + '</span>'


def AV(n):   # Jessy's photo isn't public: her painted hourglass stands in (Dec 2 rule)
    return 'lab-hourglass' if n == 'Jessy' else 'people/' + PHOTO[n]


def res(r):   # their real photo (Sean confirmed the people, Dec 2), the painted object kept as a sticker
    o, line, q, n, w = r
    return (f'<figure class="wc wr"><img class="wc-o" src="../img/lab/lab-{o}.webp" alt="" width="84" height="84" loading="lazy">'
            f'{STARS}<p class="wc-r">{line}</p><blockquote>{q}</blockquote><figcaption><img class="wc-ph" src="../img/lab/{AV(n)}.webp" alt="" width="44" height="44" loading="lazy"><span><b>{n}</b>{w}</span></figcaption></figure>')


def shot(s):
    f, tag, alt, w, h, n = s
    return (f'<figure class="wc ws"><span class="wc-tag">{tag}</span><img src="../img/wins/{f}.webp" alt="{H.escape(alt)}" width="{w}" height="{h}" loading="lazy">'
            f'<figcaption><b>{n}</b>From Ana’s Wall of Love</figcaption></figure>')


def note(n):
    f, q, who, when = n
    return (f'<figure class="wc wn">{STARS}<blockquote>{q}</blockquote><figcaption><img src="../img/av/{f}.webp" alt="" width="40" height="40" loading="lazy">'
            f'<span><b>{who}</b>{when}</span></figcaption></figure>')


# Winnow 3 (Dec 2): the moving wall keeps typed words (named results and readers' notes); every screenshot lives once,
# in "Word for word" below, so nothing shows twice
row1 = [note(NOTES[0]), res(RES[2]), note(NOTES[2]), res(RES[3])]   # nobody twice on the page (Winnow 4): Jill, Nate and Marni lead above, Jessy and Marni are in Word for word
row2 = [note(NOTES[3]), res(RES[6]), note(NOTES[4]), note(NOTES[5])]


def track(cards):   # the row twice, the second copy hidden from screen readers, so the drift loops without a seam
    return '<div class="wl-set">' + ''.join(cards) + '</div><div class="wl-set" aria-hidden="true">' + ''.join(cards) + '</div>'


# ---- January: Ana's day list (her draft), four weeks, the sheet of paper one state further each week
WEEKS = [
    ('1', 'Your People', 'Jan 5 to 11', 'wk1', [('1', 'Your Exit Number'), ('2', 'What people already ask you for'), ('3', 'Choose your reader'), ('4', 'The topic inside your topic'), ('5', 'Set up your Substack'), ('6', 'Your welcome email and a reason to subscribe'), ('7', 'Invite 10 real people')],
     'I review your invitations', 'By January 11, real people know what you’re building.', '10 people, by day 7'),
    ('2', 'What to Sell', 'Jan 12 to 18', 'wk2', [('8', 'Read the replies'), ('9', 'Pick one product'), ('10', 'Format and delivery limit'), ('11', 'Set your price'), ('12', 'Check it before you build it'), ('13', 'Your offer page'), ('14', 'Terms and checkout')],
     'I review your offers', 'By January 18, you have something people can buy.', 'something to buy'),
    ('3', 'Sell It in Writing', 'Jan 19 to 25', 'wk3', [('15', 'The sales email'), ('16', 'Subject lines and your story'), ('17', 'Objections'), ('18', 'Launch emails'), ('19', 'Notes that point to your offer'), ('20', 'Launch calendar'), ('21', 'Launch day')],
     'I review your sales emails', 'By January 25, you’ve launched.', 'launched!'),
    ('4', 'Deliver, Read, Repeat', 'Jan 26 to Feb 1', 'wk5', [('22, 23', 'Read the numbers, the replies and DMs'), ('24', 'Mid-launch check'), ('25', 'Close, and follow up with “not yet”'), ('26, 27', 'Deliver, collect feedback, recurring income'), ('28', 'Your 2-hour week'), ('29', 'Your next cycle at 5x'), ('30', 'Share your result')],
     'I review your next-cycle plans', 'By February 1, you know what to do next.', 'what to do next'),
]


def week(w):
    n, name, dates, art, days, call, win, stamp = w
    tiles = ''.join(f'<li><span class="bd-d">{"Days" if "," in d else "Day"} {d}</span><span class="bd-x">{x}</span><i aria-hidden="true"></i></li>' for d, x in days)
    return (f'<article class="bd-w w{n}" data-w="{n}"><header class="bd-wh"><span class="bd-sheet"><img src="../img/vip/paint/{art}.webp" alt="" loading="lazy"></span>'
            f'<span class="bd-k">Week {n}</span><h3>{name}</h3><span class="bd-dt">{dates}</span></header>'
            f'<ol class="bd-days">{tiles}</ol>'
            f'<div class="bd-call"><small>Live review call {n}</small><b>{call}</b><span>60 minutes · with Ana</span></div>'
            f'<p class="bd-win"><span class="bd-stamp">{stamp}</span>{win}</p></article>')


board = ''.join(week(w) for w in WEEKS)


WK9ALT = {'1': 'Replies to your invitations', '2': 'A checkout that works', '3': 'Your offer page and launch emails', '4': 'Launch day, sent'}   # the four week screens from /join (example newsletter Back to Work), exported to img/lab/wk9-N.webp


def week9(w):   # v9 (Winnow Dec 5, part 6; Sean Dec 5 "no horizontal scroll"): each week a summary card, the day titles in one list under all four
    n, name, dates, art, days, call, win, stamp = w
    k = sum(len(d.split(',')) for d, _ in days)   # tasks in the week (week 4 has 9: Days 22 to 30)
    return (f'<article class="jn w{n}"><header class="jn-hd"><img src="../img/vip/paint/{art}.webp" alt="" width="64" height="64" loading="lazy">'
            f'<div><small>Week {n}<span class="jn-dt">{dates}</span></small><h3>{name}</h3></div></header><figure class="jn-s"><img src="../img/lab/wk9-{n}.webp" alt="Example screen, week {n}: {WK9ALT[n]}" width="760" height="874" loading="lazy"></figure>'
            f'<p class="jn-win">{win}</p><div class="jn-ft"><p class="jn-ch"><span>{k} tasks</span></p><p class="jn-call"><b>Live review call {n}.</b> {call}, 60 minutes.</p></div></article>')


def days9(w):   # one week's day titles, for the "All 30 days" list under the cards
    n, name, dates, art, days, call, win, stamp = w
    li = ''.join(f'<li><span>{"Days" if "," in d else "Day"} {d}</span>{x}</li>' for d, x in days)
    return f'<div class="jd w{n}"><h4>Week {n} · {name}</h4><ol class="jn-d">{li}</ol></div>'


weeks9 = ''.join(week9(w) for w in WEEKS)


def sum9(w):
    n, name, dates, art, days, call, win, stamp = w
    k = sum(len(d.split(',')) for d, _ in days)
    return (f'<li class="sm w{n}"><figure class="sm-s"><img src="../img/lab/wk9-{n}.webp" alt="Example screen, week {n}: {WK9ALT[str(n)]}" width="760" height="874" loading="lazy"></figure>'
            f'<div class="sm-b"><small><b>Week {n}</b> · {dates}</small><h3>{name}</h3><p class="sm-win">{win}</p><p class="sm-t">{k} tasks · live review call {n}</p></div></li>')
sum9all = '<ol class="sm-row">' + ''.join(sum9(w) for w in WEEKS) + '</ol>'
days9all = ''.join(days9(w) for w in WEEKS)

SRC = os.environ.get('SRC', 'program-v9.src.html')   # v9 (Dec 5, Winnow's simpler page); v8 is kept as a page at /program-v8/
src = open(os.path.join(P, SRC)).read()
def inc(name):   # a part; its v6 buttons say which section they're in (utm_content at checkout)
    h = open(os.path.join(P, 'parts', name + '.html')).read()
    if name.startswith(('v6-', 'v9-')):
        h = re.sub(r'data-join(?! data-cta)>', 'data-join data-cta="' + name[3:] + '">', h)
    return h


for _ in range(3):   # parts can include parts (the road sits inside "Everything inside")
    src = re.sub(r'\{\{INC:([\w-]+)\}\}', lambda m: inc(m.group(1)), src)
src = src.replace('<section class="inside">', '<section class="inside" id="everything">').replace('<section class="dec" data-dec>', '<section class="dec" id="weeks" data-dec>')
sprite = re.sub(r'<symbol id="tk".*?</symbol>', '', sprite, flags=re.S)
src = src.replace('{{FAQ}}', open(os.path.join(P, 'parts', 'faq-pairs.html')).read())
cards = row1 + row2   # the wall of love: three columns drifting up and down in turn, like her Testimonial.to wall
cols = [[note(NOTES[0]), res(RES[3]), note(NOTES[4]), res(RES[2])], [note(NOTES[3]), note(NOTES[5]), note(NOTES[2]), res(RES[6])]]   # two columns, four different people each, so a loop never shows one card twice (Winnow 5)
wallcols = ''.join(f'<div class="wl-col" data-dir="{"up" if k != 1 else "down"}"><div class="wl-colt"><div class="wl-set">' + ''.join(c) + '</div><div class="wl-set" aria-hidden="true">' + ''.join(c) + '</div></div></div>' for k, c in enumerate(cols))
all8 = cols[0] + cols[1]   # phones: one column of all eight, looping (Winnow 6: two columns were too narrow on phones)
wallcols += '<div class="wl-col wl-one" data-dir="up"><div class="wl-colt"><div class="wl-set">' + ''.join(all8) + '</div><div class="wl-set" aria-hidden="true">' + ''.join(all8) + '</div></div></div>'
src = src.replace('{{WALLCOLS}}', wallcols)
PX = '<div class="px-t"><div class="tk"><img src="../img/vip/paint/planner.webp" alt="" loading="lazy"><small>Starts</small><b>Tue Jan 5</b><span>ends Mon Feb 1, 2027</span></div><div class="tk"><img src="../img/lab/lab-hourglass.webp" alt="" loading="lazy"><small>Each day</small><b>30 to 60 min</b><span>one task, unlocked each morning</span></div><div class="tk"><img src="../img/vip/paint/mini-rev.webp" alt="" loading="lazy"><small>Live review calls</small><b>4 × 60 min</b><span>one a week, 3 to 5 reviews each</span></div><div class="tk"><img src="../img/vip/paint/mini-wa.webp" alt="" loading="lazy"><small>Ana AI Coach</small><b>Every day</b><span>feedback between calls</span></div><div class="tk"><img src="../img/vip/paint/dk-box.webp" alt="" loading="lazy"><small>Bonuses</small><b>3 on day 1</b><span>Vault, recordings, worksheets</span></div><div class="tk"><img src="../img/vip/paint/seal.webp" alt="" loading="lazy"><small>Guarantee</small><b>First sale</b><span>or every penny back by Feb 28, 2027</span></div><div class="tk tk-p"><img src="../img/vip/paint/dk-coin.webp" alt="" loading="lazy"><small>Price</small><b>$1,500</b><span>or 2 × $850</span></div><div class="tk"><img src="../img/vip/paint/clocks.webp" alt="" loading="lazy"><small>Doors close</small><b>Thu Dec 24</b><span>11:59 pm New York</span></div></div>'   # the practical details as eight admission tickets (Sean, cycle 5: skimmable, fun)
src = re.sub(r'<dl class="px-l">.*?</dl>', PX, src, flags=re.S)
for side, head in (('yes', '<div><h3>Join if you</h3>'), ('no', '<div><h3>Don’t join if you</h3>')):   # Sean's Gemini images, one per column, once they exist
    f = next((x for x in ('webp', 'png') if os.path.exists(os.path.join(R, 'img/lab/fit-' + side + '.' + x))), None)
    if f:
        src = src.replace(head, head[:5] + '<img class="nb8-col" src="../img/lab/fit-' + side + '.' + f + '" alt="" loading="lazy">' + head[5:], 1)
PROOF = [('lab-jessy', 'Jessy'), ('highticket', 'The High-Ticket Closer'), ('suzanne', 'Suzanne Harrison'), ('asteria', 'Asteria Rose'), ('lab-juliana', 'Juliana S.'), ('kwame', 'Kwame Twumasi-Ankrah'), ('jessica', 'Jessica Donovan'), ('jenna', 'Jenna Garagiola'), ('andrea', 'Andrea Dell'), ('stephanie', 'Stephanie Frank'), ('malinda', 'Malinda Zarate')]   # all 12, once (Winnow 3)
TAG = {x[0]: x[1] for x in SHOTS}
PROOF_MORE = set()   # v9: every screenshot shows, no "See all" (Sean Dec 5: "put full ss no toggle")
DIM = {x[0]: (x[3], x[4]) for x in SHOTS}
def pf(n, w):
    more = ' data-more' if SRC.startswith('program-v9') and n in PROOF_MORE else ''
    return f'<button type="button" class="pf"{more}><span class="pf-tag">{TAG.get(n, "")}</span><img src="../img/wins/{n}.webp" alt="A message from {w}" width="{DIM[n][0]}" height="{DIM[n][1]}" loading="lazy"><span>{w}</span></button>'
cols, hts = [[], [], []], [0, 0, 0]   # balanced columns: each card goes to the shortest one (Winnow 23.1)
for i, (n, w) in enumerate(PROOF):
    ok = [0, 1, 2]
    k = min(ok, key=lambda j: hts[j]); cols[k].append(pf(n, w)); hts[k] += DIM[n][1] / DIM[n][0] * 360 + 96
src = src.replace('{{PROOFGRID}}', ''.join('<div class="pf-c">' + ''.join(c) + '</div>' for c in cols))
CHIPS = {'Jan 5 to 11': '7 tasks', 'Jan 12 to 18': '7 tasks', 'Jan 19 to 25': '7 tasks', 'Jan 26 to Feb 1': '9 tasks'}   # depth at a glance (Jeremy's count chips)
for when, n in CHIPS.items():
    src = re.sub(r'(<b>' + when + r'</b>[^<]*</span><h3>.*?</h3>)', lambda m: m.group(1) + '<p class="fr-chips"><span>' + n + '</span><span>1 live review</span><span>a worksheet each</span></p>', src, count=1, flags=re.S)
src = src.replace('<div class="in-h">', '<div class="in-h"><span class="in-kick">Not another course to watch alone</span>', 1)
for price, art in (('$67', 'vip/paint/mini-wa'), ('$197', 'vip/paint/mini-spr'), ('$1,000', 'lab/chair')):   # the price ruler, more visual (cycle 5)
    src = src.replace('<i></i><b>' + price + '</b>', '<img class="rl-art" src="../img/' + art + '.webp" alt="" loading="lazy"><i></i><b>' + price + '</b>', 1)
src = src.replace('<div class="ed-doc">\n', '<div class="ed-doc">\n<p class="ev-kick" data-ev-kick></p>\n', 1) if '<div class="ed-doc">\n' in src else src.replace('<div class="ed-doc">', '<div class="ed-doc"><p class="ev-kick" data-ev-kick></p>', 1)
# (the hero chyron now lives in parts/v6-hero.html, inside the Zoom laptop)
for k in range(1, 8):   # the mockups: Sean's Gemini photo (img/lab/mock-0N.webp) replaces Claude's flat design when it exists
    if os.path.exists(os.path.join(R, 'img/lab/mock-0%d.webp' % k)):
        src = src.replace('src="../img/lab/band-0%d.webp"' % k, 'src="../img/lab/mock-0%d.webp"' % k)
src = src.replace('{{SUM9}}', sum9all).replace('{{WEEKS9}}', weeks9).replace('{{DAYS9}}', days9all)
if os.path.exists(os.path.join(R, 'img/lab/real/kit.webp')):   # Sean's Gemini kit photo (GEMINI-PHYSICAL-dec5.md, prompt 00) replaces the digital still
    src = re.sub(r'<figure class="in-shot sl2">.*?</figure>', '<figure class="in-shot sl2 kit9"><img src="../img/lab/real/kit.webp?v=39a931e9" width="1600" height="980" alt="Pictured as objects: the computer, the phone, the day pad, the workbook, the Vault box and the certificate" loading="lazy"><figcaption>Shown as objects so you can see it all at once. Everything in The Exit Lab is online.</figcaption></figure>', src, count=1, flags=re.S)
REAL = os.path.join(R, 'img/lab/real/')   # Sean's Gemini photos, fixed and cut out (Dec 7): each replaces its digital stand-in when it exists
def real(n): return os.path.exists(REAL + n + '.webp')
for n, band, alt in (('02-calls', 'band-02', 'Pictured as objects: a live review call on the laptop, and the printed offer page with Ana\u2019s pink-pen notes'),
                     ('03-coach', 'band-03', 'Pictured as objects: Ana AI Coach on the phone, helping write one sentence, beside the Exit Lab box')):
    if real(n):
        src = re.sub(r'<figure class="ib-pic"><picture>(?:(?!</figure>).)*?' + band + r'\.webp.*?</figure>', '<figure class="ib-pic ib-real"><img src="../img/lab/real/' + n + '.webp" alt="' + alt + '" loading="lazy"></figure>', src, count=1, flags=re.S)
for n, old, alt in (('04-vault', r'<div class="bn9-p"><img src="\.\./img/lab/vault\.webp"[^>]*></div>', 'Pictured as objects: the Bonus Vault as an archive box, the folder Your First $1K After Corporate in front'),
                    ('05-recordings', r'<div class="bn9-p bn9-v">.*?</div>(?=\s*<div class="bn9-t">)', 'Pictured as objects: The Exit Plan recordings playing on a laptop, beside the Exit Lab box'),
                    ('06-worksheets', r'<div class="bn9-p"><img src="\.\./img/lab/worksheet\.webp"[^>]*></div>', 'Pictured as objects: the worksheet pack as a spiral workbook')):
    if real(n):
        src = re.sub(old, '<div class="bn9-p bn9-real"><img src="../img/lab/real/' + n + '.webp" alt="' + alt + '" loading="lazy"></div>', src, count=1, flags=re.S)
if real('07-guarantee'):
    src = src.replace('<img class="gq8-arch" src="../img/lab/brand/seal-arch.svg" alt="The Exit Lab seal" width="164" height="224" loading="lazy">', '<img class="gq8-arch gq8-real" src="../img/lab/real/07-guarantee.webp" alt="Pictured as an object: the signed guarantee on an easel, with its sealed envelope" loading="lazy">', 1)
STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 0c.9 6.4 5.6 11.1 12 12-6.4.9-11.1 5.6-12 12-.9-6.4-5.6-11.1-12-12C6.4 11.1 11.1 6.4 12 0z"/></svg>'
# Ana AI Coach as its own thing (Sean, Dec 7): a blue card, AI sparkle stars, its own tag
src = src.replace('<article class="ib" data-r><figure class="ib-pic ib-real"><img src="../img/lab/real/03-coach.webp"', '<article class="ib ib-ai" data-r><span class="ai-sp s1">' + STAR + '</span><span class="ai-sp s2">' + STAR + '</span><span class="ai-sp s3">' + STAR + '</span><span class="ai-sp s4">' + STAR + '</span><figure class="ib-pic ib-real"><img src="../img/lab/real/03-coach.webp"', 1)
src = src.replace('<span class="ib-n">03</span><h3>Ana AI Coach, every day</h3><p>Trained on how I teach. It checks your work as you write it, at 10 pm or before work, between the calls.</p>', '<span class="ai-tag">' + STAR + 'Ana AI Coach</span><span class="ib-n">03</span><h3>Ana AI Coach, <em>every day.</em></h3><p>It checks your work as you write it, at 10 pm or before work, between the calls.</p><p class="ai-not">' + STAR + '<span>Trained on my own methods and case studies, <b>not a generic chatbot.</b></span></p>', 1)
src = src.replace('<li><b>Ana AI Coach, every day</b>', '<li class="st-ai"><b>Ana AI Coach, every day <i class="ai-mini">' + STAR + '</i></b>', 1)
src = src.replace('{{SPRITE}}', sprite).replace('{{VIL}}', vil).replace('{{WALL1}}', track(row1)).replace('{{WALL2}}', track(row2))
left = re.findall(r'\{\{[^}]+\}\}', src)
assert not left, left
for img in sorted(set(re.findall(r'src="\.\./(img/[^"?]+)', src))):
    assert os.path.exists(os.path.join(R, img)), 'missing ' + img
import hashlib
def ver(m):   # every asset link carries a hash of the file, so a change is never hidden by a cached copy
    f = os.path.join(R, 'assets', m.group(1))
    return '../assets/' + m.group(1) + ('?v=' + hashlib.md5(open(f, 'rb').read()).hexdigest()[:10] if os.path.exists(f) else '')
src = re.sub(r'\.\./assets/([\w./-]+\.(?:css|js))(?:\?v=[\w]+)?', ver, src)
NW = re.compile(r'February 28, 2027|Feb 28, 2027|January 25|[Ss]ave \$200|Thu Dec 24|Tue Jan 5|Mon Feb 1')   # dates and amounts never split (Winnow G9)
def _nw(m):
    t = m.group(1)
    return '>' + NW.sub(lambda x: '<span class="nw">' + x.group(0) + '</span>', t) + '<'
_parts = re.split(r'(<script.*?</script>|<style.*?</style>|<title>.*?</title>)', src, flags=re.S)
src = ''.join(p if p.startswith(('<script', '<style', '<title')) else re.sub(r'>([^<>]+)<', _nw, p) for p in _parts)
src = src.replace('<span data-btnp>$850 today</span>, <span data-ctaline>or $1,500 in full</span>.', '<span data-payline>$1,500, or 2 payments of $850.</span>')
src = src.replace('$850 today, or $1,500 in full.', '<span data-payline>$1,500, or 2 payments of $850.</span>')   # one price phrase everywhere (Winnow G10); pay in full updates it (B8)   # pay in full updates these (Winnow B8)
open(os.path.join(R, 'program/index.html'), 'w').write(src)
print('built program/index.html', len(src))
