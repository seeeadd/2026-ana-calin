#!/usr/bin/env python3
"""Puts four v6 pieces into the v7 long page (Sean, Dec 2): the newsletter-post hero, the hours toggle, the three ways
January can go, and the price ruler with the receipt. Each comes from program-v6/index.html, keeps its design, gets
Ana's new facts, and sits in a <div class="v6"> (styled by assets/exitlab-v6.css). Writes into program.src.html."""
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
old = open(os.path.join(R, 'program-v6/index.html')).read()
def sec(cls):
    i = old.find('<section class="' + cls + '"'); j = old.find('</section>', i) + len('</section>')
    return old[i:j]
SF = re.search(r'<span class="sf" aria-hidden="true"><svg viewBox="282 107 708 708">.*?</svg></span>', old, re.S).group(0)
COMMON = [('Round 1', 'The Exit Lab'), ('Mon Jan 4', 'Tue Jan 5'), ('Wed Feb 3', 'Mon Feb 1'), ('Jan&nbsp;4', 'Jan&nbsp;5'), ('Jan 4', 'Jan 5'),
          ('Feb 3', 'Feb 1'), ('Mon Dec 21', 'Thu Dec 24'), ('Dec 21', 'Dec 24'), ('Start my first paid offer', 'Yes, I want my first sale'),
          ('about 30 minutes', '30 to 60 minutes'), ('About 30 minutes', '30 to 60 minutes')]
def common(h):
    for a, b in COMMON: h = h.replace(a, b)
    h = re.sub(r'<p class="msg closed">.*?</p>', '', h); h = re.sub(r'<p class="msg soon">.*?</p>', '', h)
    return h

# ---- hero ----
h = sec('hero')
h = h.replace('<section class="hero">', '<section class="hero" data-hero>', 1)
h = re.sub(r'<!-- \[Ana.s promise line.*?-->', '', h)
h = re.sub(r'<h1>.*?</h1>', '<h1>Your first paying customers, <mark class="hl-sweep">in 30 days</mark>.</h1>', h, flags=re.S)
h = re.sub(r'<p class="sub">.*?</p>', '<p class="sub">Turn what you already know into income that doesn’t need your boss. <span data-prog>The Exit Lab</span> is everything I teach at The Exit Plan, done with you: one task a day, four live reviews with me, and an AI coach that checks your work, even if you’re starting with zero readers.</p>', h, flags=re.S)
h = re.sub(r'<span class="v-play">.*?</span></button>', '</button>', h, flags=re.S)
h = h.replace('<video playsinline preload="none"></video>', '').replace('aria-label="Play the offer video"', 'aria-label="Ana, live on Day 2" tabindex="-1"')
h = re.sub(r'<p class="alt">.*?</p>', '<p class="alt">$1,500, or 2 payments of $850. Doors close Thu Dec 24. <a href="#order">See both options</a></p>', h, flags=re.S)
h = re.sub(r'<blockquote>.*?</blockquote>', '<blockquote>I started with 12 subscribers, and my first workshop sold two copies. <b>What changed everything was the order I did things in.</b></blockquote>', h, flags=re.S)
h = re.sub(r'<div class="ed-facts">.*?</div>\s*</div>', '''<div class="ed-facts">
          <div><span>When</span><b>Tue Jan 5 to Mon Feb 1</b><small>2027</small></div>
          <div><span>Each day</span><b>One task, 30 to 60 minutes</b><small>Unlocked each morning</small></div>
          <div><span>Doors close</span><b>Thu Dec 24, 11:59 pm New York</b><small>Everyone starts together</small></div>
        </div>''', h, count=1, flags=re.S)
h = h.replace('No ads, no sales calls, no growing your list first.', 'No ads and no sales calls. Backed by my First Sale Guarantee.')
h = common(h)

# ---- the hours ----
e = sec('eve')
e = re.sub(r'<figure class="q pp">.*?</figure>', '', e, flags=re.S)   # reader quotes: not in Ana's new copy
e = common(e)

# ---- three ways ----
c = sec('cross')
c = c.replace('I want to sell to the readers I already have.', 'I want income from what I already know.')
c = common(c)

# ---- the price: the ruler and the receipt, new facts ----
p = sec('price')
ruler_svg = re.search(r'<div class="ruler".*?(<svg.*?</svg>)', p, re.S).group(1)
X = lambda v: 30.29 * __import__('math').log10(v / 10)
price = f'''<section class="price" id="price">
  <div class="wrap">
    <div class="pc-h">
      <h2>What it costs</h2>
      <p>$1,500, or two payments of $850. Here’s where that sits next to what I sell. Thirty days, four live reviews with me and the coach cost a little more than one private session with me.</p>
    </div>
    <div class="ruler" data-anim aria-label="What Ana charges, side by side: $67 for VIP, $197 for the Offer Clarity Sprint, $1,000 for one private session, $1,500 for The Exit Lab">
      {ruler_svg}
      <span class="rl-mj" style="--x:0.00%">$10</span><span class="rl-mj" style="--x:30.29%">$100</span><span class="rl-mj" style="--x:60.59%">$1K</span><span class="rl-mj" style="--x:90.88%">$10K</span><span class="rl-p" style="--x:{X(67):.2f}%;--o:1"><i></i><b>$67</b><small>VIP</small></span><span class="rl-p" style="--x:{X(197):.2f}%;--o:2"><i></i><b>$197</b><small>the Offer Clarity Sprint</small></span><span class="rl-p" style="--x:{X(1000):.2f}%;--o:4"><i></i><b>$1,000</b><small>one private session</small></span><span class="rl-me" style="--x:{X(1500):.2f}%"><span class="rl-pin"><b>$1,500</b><small><span data-prog>The Exit Lab</span></small></span><i></i></span>
    </div>
    <div class="pc-g">
      <div class="rcpt ob" id="order" data-anim>
      <div class="rc-paper">
        <div class="rc-h"><img src="../img/mark.png" alt=""><span>how we grow</span><small>Order summary</small></div>
        <h3><span data-prog>The Exit Lab</span></h3>
        <p class="rc-d">Tue Jan 5 to Mon Feb 1, 2027.</p>
        <table class="rc-t">
          <thead><tr><th class="q" scope="col">Qty</th><th scope="col">What you get</th><th class="a" scope="col">Price</th></tr></thead>
          <tbody>
            <tr><td class="q">30</td><td><b>Daily tasks</b><small>One a day from Tue Jan 5, 30 to 60 minutes each, with a worksheet.</small></td><td class="a">Included</td></tr>
            <tr><td class="q">4</td><td><b>Live review calls with me</b><small>60 minutes each. I review 3 to 5 people’s work live on every call.</small></td><td class="a">Included</td></tr>
            <tr><td class="q">1</td><td><b>Ana AI Coach</b><small>Every day. Trained on how I teach, it checks your work as you write it.</small></td><td class="a">Included</td></tr>
            <tr><td class="q">1</td><td><b>The Bonus Vault</b><small>15 extra lessons, workshops and prompt packs, yours on day 1.</small></td><td class="a">Included</td></tr>
            <tr><td class="q">3</td><td><b>The Exit Plan recordings</b><small>All three days. Rewatch any part, any time.</small></td><td class="a">Included</td></tr>
            <tr><td class="q">1</td><td><b>The worksheet pack</b><small>A worksheet for every step, 5 launch email templates, objection scripts.</small></td><td class="a">Included</td></tr>
            <tr><td class="q">1</td><td><b>First Sale Guarantee</b><small>Your first sale by Feb 28, 2027, or every penny back.</small></td><td class="a">Included</td></tr>
          </tbody>
        </table>
        <div class="rc-leave">
          <p>What you leave with on Mon Feb 1</p>
          <ul><li>Your reader, and 10 real people who know what you’re building</li><li>One offer with a price that fits your Exit Number</li><li>A page and a checkout that work</li><li>A launch you’ve sent</li><li>A plan for your next cycle</li></ul>
        </div>
        <div class="rc-pay">
          <div class="rc-how"><span>How you pay</span>
            <div class="tiers mini" role="group" aria-label="How to pay">
              <button type="button" data-plan="plan" aria-pressed="true">2 payments</button>
              <button type="button" data-plan="full" aria-pressed="false">Pay in full <em class="t-b">Save $200</em></button>
            </div>
          </div>
          <dl class="rc-sum">
            <div data-later><dt>Payment 1, today</dt><dd>$850.00</dd></div>
            <div data-later><dt>Payment 2, in a month</dt><dd>$850.00</dd></div>
            <div data-later class="tot"><dt>Total</dt><dd>$1,700.00</dd></div>
            <div data-full hidden><dt>One payment, today</dt><dd>$1,500.00</dd></div>
            <div data-full hidden class="tot"><dt>Total</dt><dd>$1,500.00</dd></div>
          </dl>
          <p data-full hidden class="rc-save">You save $200 compared with 2 payments.</p>
        </div>
        <div class="o-tot"><span>Due today</span><b data-total>$850.00</b></div>
        <a class="btn join has-sf" href="#" data-join>{SF}<span class="bt">Yes, I want my first sale</span></a>
        <p class="o-trust">Secure checkout. You choose the payment option there, and can add a private 1:1 with me.</p>
        <p class="rc-end">Doors close Thu Dec 24, 11:59 pm New York</p>
      </div>
    </div>
      <div class="pc-side">
        <div class="pc-next">
          <h3>What happens when you join</h3>
          <ol>
            <li><b>Now</b><span>You pay at a secure checkout: $1,500, or $850 today and $850 in a month.</span></li>
            <li><b>Day 1</b><span>The bonuses are yours: the Bonus Vault, the recordings and the worksheet pack.</span></li>
            <li><b>Tue Jan 5</b><span>Day 1 of the Lab opens. Everyone starts the same task, with Ana AI Coach from the first morning.</span></li>
            <li><b>Every week</b><span>A live review call with me: your invitations, your offer, your sales email, your next cycle.</span></li>
            <li><b>Mon Feb 1</b><span>You’ve launched, and you know what to do next.</span></li>
          </ol>
        </div>
        <div class="pc-next">
          <h3>My First Sale Guarantee</h3>
          <ol>
            <li><b>Do the work</b><span>Complete the 30 daily tasks, join at least 3 of the 4 live calls, and send your sales email to at least 10 real people.</span></li>
            <li><b>Feb 28, 2027</b><span>If you haven’t made a single sale, email me your work and get every penny back.</span></li>
          </ol>
        </div>
      </div>
    </div>
  </div>
</section>'''

src = os.path.join(R, 'tools/offer-pages/program.src.html'); s = open(src).read()
def swap(start, end_marker, new):
    global s
    i = s.find(start); assert i >= 0, start
    j = s.find('</section>', i) + len('</section>')
    s = s[:i] + new + s[j:]
swap('<!-- 1. hero -->', None, '<!-- 1. hero: v6, the offer as one of her newsletter posts -->\n<div class="v6">' + h + '</div>')
swap('<!-- 6. time -->', None, '<!-- 6. time: v6, the hours it fits into, and the three ways January can go -->\n<div class="v6">' + e + '\n' + c + '</div>')
swap('<!-- 8. price -->', None, '<!-- 8. price: v6, the ruler and the receipt -->\n<div class="v6">' + price + '</div>')
s = s.replace('<link rel="stylesheet" href="../assets/exitlab.css?v=1">', '<link rel="stylesheet" href="../assets/exitlab.css?v=1">\n<link rel="stylesheet" href="../assets/exitlab-v6.css?v=1">')
s = s.replace('<script src="../assets/exitlab.js?v=1"></script>', '<script src="../assets/exitlab.js?v=1"></script>\n<script src="../assets/offer-sun.js?v=1"></script>')
open(src, 'w').write(s); print('ported')
