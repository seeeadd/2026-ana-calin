"""Offer long v8 (Dec 2): Sean wants every section of the v6 long page (/program-v6/) kept, "like the concept of them,
especially the 'everything inside the Exit Lab'", with the design fixed. This takes those v6 sections out of
program-v6/index.html, puts Ana's Exit Lab facts in (her drafts, chosen by Sean Dec 2), and writes each one to
tools/offer-pages/parts/v6-<name>.html, wrapped in <div class="v6"> (styled by assets/exitlab-v6.css, lifted by
assets/lab8.css). build.py puts them into the page. Run from the repo root: python3 tools/offer-pages/port_v6_long.py"""
import re

V6 = open('program-v6/index.html').read()


def sec(cls):
    i = V6.find(f'<section class="{cls}"')
    assert i > 0, cls
    # the matching </section>, counting nested sections
    d, k = 0, i
    for m in re.finditer(r'<(/?)section\b[^>]*>', V6[i:]):
        d += -1 if m.group(1) else 1
        if d == 0:
            return V6[i:i + m.end()]


class Part:
    def __init__(self, s): self.s = s
    def rep(self, a, b, n=1):
        c = self.s.count(a); assert c == n, (c, a[:100]); self.s = self.s.replace(a, b); return self
    def sub(self, pat, b, n=1):
        self.s, c = re.subn(pat, b, self.s, flags=re.S); assert c == n, (c, pat[:100]); return self
    def save(self, name, check=True):
        if check:
            for old in ('Jan 4', 'Feb 3', 'Dec 21', 'Round 1', 'founding', '16,907', 'sean@theafterharvest', 'audit seat', 'data-calls'):
                assert old not in self.s, (name, old)
        open(f'tools/offer-pages/parts/v6-{name}.html', 'w').write('<div class="v6">' + self.s + '</div>\n'); print('parts/v6-' + name)


BTN_SOON = '<p class="msg closed">Doors are closed. Thank you.</p><p class="msg soon">Doors open Wed Dec 9, live on Day 2.</p>'

# ---- hook: "My most-liked post made $0."
p = Part(sec('hook'))
p.rep('Round 1 is 30 evenings of writing it, testing it on your readers and sending it.',
      'The Exit Lab is 30 days of writing it, testing it on real people and sending it.')
p.save('hook')

# ---- hinge: "Why listen to me on this." (her numbers; the quotes and wins move to the wall of love right after it)
p = Part(sec('hinge'))
p.rep('<div><b>16,907</b><span>people have bought something from me</span></div>', '<div><b>80,000</b><span>readers today</span></div>')
k = p.s.find('<div class="hg-res"'); assert k > 0
p.s = p.s[:k] + '</div>\n</section>'
p.save('hinge')

# ---- inside: "Everything inside The Exit Lab." (the mock, the list, the method, the practical details)
p = Part(sec('inside'))
p.sub(r'(?<=</h2>)\s*<p>The biggest thing I\'ve ever offered\..*?</p>',
      '<p class="in-lede">Thirty days of one task a day, four live reviews with me, an AI coach that checks your work, three bonuses, and a guarantee. Here’s all of it.</p>')
for a, b in (('Your one reader', 'Your Exit Number'), ('Your sentence', 'What people ask you for'), ('Send your one question', 'Choose your reader'),
             ('Read the replies', 'The topic inside your topic'), ('Lock the price', 'Set up your Substack'), ('Name it', 'Your welcome email')):
    p.rep('<small>' + a + '</small>', '<small>' + b + '</small>')
p.rep('<span>Round 1</span>', '<span>Your People</span>')
p.rep('aria-label="Everything in Round 1: the daily task, Ana AI Coach and your sentence"', 'aria-label="Inside The Exit Lab: the daily task, Ana AI Coach and your reader"')
p.rep('<small>Wed Jan 6 · Day 3</small><b>Send your one question</b>', '<small>Week 1 · Day 3</small><b>Choose your reader</b>')
p.rep('<span class="u-lp">Send your sentence to your whole list, as a question. Then close the laptop and let the replies come in.</span>',
      '<span class="u-lp">Out of everyone who already asks you for help, pick the one person you most want to help. Write her down in one line.</span>')
p.rep('Write it in one line</span>', 'List who asks you for help</span>').rep('Ask: would you want this?</span>', 'Pick the one you most want to help</span>')
p.rep('<span class="u-lc"><i></i>Send it to everyone</span>', '<span class="u-lc"><i></i>Write her in one line</span>')
p.sub(r'<div class="u-thread"><div class="u-b me">Is \$149 too much for this\?</div>.*?</div></div>',
      '<div class="u-thread"><div class="u-b me">Is my reader too broad? "Women going back to work."</div><div class="u-b ai">Narrow it: mothers going back after a one to five year break. They’re the ones asking you.</div><div class="u-b me">That’s her. Writing it down.</div></div>')
p.sub(r'<small>Day 1 · the sentence</small>\s*<div class="u-cp">Your first paid role after a career break\.</div>',
      '<small>Day 3 · my reader</small><div class="u-cp">Mothers going back to work after a career break.</div>')
p.sub(r'<ul class="in-stack">.*?</ul>',
      '<ul class="in-stack"><li><b>30 days, one task a day</b><small>30 to 60 minutes, unlocked each morning, with a worksheet for every task.</small></li>'
      '<li><b>Four live review calls with me</b><small>60 minutes, once a week. I review 3 to 5 people’s work live on each.</small></li>'
      '<li><b>Ana AI Coach, every day</b><small>Trained on how I teach. It checks your work as you write it.</small></li>'
      '<li><b>The Bonus Vault</b><small>15 extra lessons, workshops and prompt packs.</small></li>'
      '<li><b>The Exit Plan recordings</b><small>All three days of the workshop, to rewatch any time.</small></li>'
      '<li><b>The worksheet pack</b><small>A worksheet for every step, and 5 launch email templates.</small></li>'
      '<li class="g"><b>My First Sale Guarantee</b><small>Your first sale, or every penny back.</small></li></ul>')
# the method: four v6 steps become the three-step road (lab8.css), the usual way against the Lab
p.sub(r'<ol class="in-st" data-anim>.*?</ol>', '{{INC:road}}')
p.rep('<h3>Readers first. The offer comes out of what they tell you.</h3>', '<h3>People first. The offer comes out of what they tell you.</h3>')
p.sub(r'<div class="ow-c new"><b>Round 1</b><ol>.*?</ol></div>',
      '<div class="ow-c new"><b>The Exit Lab</b><ol><li>Invite 10 real people first</li><li>Build the one offer they ask for</li><li>Sell it in writing, by January 25</li></ol></div>')
p.rep("Your readers' replies tell you who it's for, what to call it and what to charge.", 'Their replies tell you who it’s for, what to sell and what to charge.')
p.sub(r'<dl class="px-l">.*?</dl>',
      '<dl class="px-l"><div><dt>When</dt><dd>Tue Jan 5 to Mon Feb 1, 2027. Everyone starts together.</dd></div>'
      '<div><dt>Each task</dt><dd>One a day, 30 to 60 minutes, unlocked each morning. A missed day costs nothing; the next task waits.</dd></div>'
      '<div><dt>Live review calls</dt><dd>Four, one a week, 60 minutes each. I review 3 to 5 people’s work on every call.</dd></div>'
      '<div><dt>Ana AI Coach</dt><dd>Feedback every day, between calls.</dd></div>'
      '<div><dt>Bonuses</dt><dd>The Bonus Vault, The Exit Plan recordings and the worksheet pack, yours on day 1.</dd></div>'
      '<div><dt>Guarantee</dt><dd>Do the work and make no sale by Feb 28, 2027: every penny back.</dd></div>'
      '<div><dt>Price</dt><dd>$1,500, or 2 payments of $850. Doors close Thu Dec 24, 11:59 pm New York.</dd></div></dl>')
p.sub(r'<div class="in-cta">.*?</div>\s*(?=</div>\s*</section>)',
      '<div class="in-cta"><a class="btn" href="#price" data-join data-cta="inside"><span class="sf-b" aria-hidden="true"><svg><use href="#sf"/></svg></span><span class="bt">Yes, I want my first sale</span><svg class="ar"><use href="#arr"/></svg></a>'
      '<p class="alt">$850 today, or $1,500 in full. Doors close Thu Dec 24. <a href="#price">See both options</a></p></div>')
p.save('inside')

# ---- January: the month moving sideways, one frame per week, every task open (no toggles)
CHECK = '<i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.2 4.2L19 7"/></svg></i>'
W = [
    ('Jan 5 to 11', 'Week 1 · Your People', 'Real people know <em>what you’re building.</em>', [('1', 'Your Exit Number'), ('2', 'What people already ask you for'), ('3', 'Choose your reader'), ('4', 'The topic inside your topic'), ('5', 'Set up your Substack'), ('6', 'Your welcome email and a reason to subscribe'), ('7', 'Invite 10 real people')], 1, 'I review your invitations', '10 real people, invited by day 7'),
    ('Jan 12 to 18', 'Week 2 · What to Sell', 'Something people <em>can buy.</em>', [('8', 'Read the replies'), ('9', 'Pick one product'), ('10', 'Format and delivery limit'), ('11', 'Set your price'), ('12', 'Check it before you build it'), ('13', 'Your offer page'), ('14', 'Terms and checkout')], 2, 'I review your offers', 'One offer, a price, a page and a checkout'),
    ('Jan 19 to 25', 'Week 3 · Sell It in Writing', 'Your sales email, <em>sent. Launched.</em>', [('15', 'The sales email'), ('16', 'Subject lines and your story'), ('17', 'Objections'), ('18', 'Launch emails'), ('19', 'Notes that point to your offer'), ('20', 'Launch calendar'), ('21', 'Launch day')], 3, 'I review your sales emails', 'A launch, with zero sales calls'),
    ('Jan 26 to Feb 1', 'Week 4 · Deliver, Read, Repeat', 'Read the replies, close, <em>plan the next round.</em>', [('22, 23', 'Read the numbers, the replies and DMs'), ('24', 'Mid-launch check'), ('25', 'Close, and follow up with “not yet”'), ('26, 27', 'Deliver, collect feedback, recurring income'), ('28', 'Your 2-hour week'), ('29', 'Your next cycle at 5x'), ('30', 'Share your result')], 4, 'I review your next-cycle plans', 'A plan for your next cycle, at 5x'),
]
p = Part(sec('dec'))
frs = re.findall(r'<div class="fr-t">.*?</div>(?=\s*<div class="fr-s">)', p.s, re.S)
assert len(frs) == 5, len(frs)
new = ['<div class="fr-t"><span class="fr-when"><b>Tue Jan 5</b>Day 1</span><h3>Start with <em>your Exit Number.</em></h3>'
       '<p>The income that would give you a choice, and what it takes to get there. Then what people already ask you for. Stuck at 10 pm? Ana AI Coach answers the same day.</p>'
       '<span class="keep">' + CHECK + 'You keep: Your Exit Number</span></div>']
for when, wk, h3, days, n, call, keep in W:
    tiles = ''.join(f'<li><span>{"Days" if "," in d else "Day"} {d}</span>{x}</li>' for d, x in days)
    new.append(f'<div class="fr-t"><span class="fr-when"><b>{when}</b>{wk}</span><h3>{h3}</h3><ol class="fr-days">{tiles}</ol>'
               f'<div class="fr-call"><small>Live review call {n} · 60 minutes</small><b>{call}</b></div><span class="keep">{CHECK}You keep: {keep}</span></div>')
for a, b in zip(frs, new):
    p.s = p.s.replace(a, b, 1)
# the screens: week 2 shows the checkout, week 3 the page and the launch emails
scr = re.findall(r'<div class="fr-s">.*?</div></div></div>(?=\s*</article>)', p.s, re.S)
assert len(scr) == 5, len(scr)
p.s = p.s.replace(scr[2], '@@S2@@', 1).replace(scr[3], '@@S3@@', 1).replace('@@S2@@', scr[3]).replace('@@S3@@', scr[2])
for a, b in (('data-from="4" data-to="4"', 'data-from="5" data-to="5"'), ('data-from="4" data-to="10"', 'data-from="5" data-to="11"'),
             ('data-from="11" data-to="17"', 'data-from="12" data-to="18"'), ('data-from="18" data-to="24"', 'data-from="19" data-to="25"'),
             ('data-from="25" data-to="34"', 'data-from="26" data-to="32"')):
    p.rep(a, b)
p.sub(r'<span><b>You sent "One question"</b> to 1,214 readers at 8:31 pm: "Your first paid role after a career break\. Would you want this\?"</span>',
      '<span><b>You invited 10 people</b> at 8:31 pm: "I’m writing for mothers going back to work after a break. Would you read it?"</span>')
p.rep('<span class="u-subj">Re: One question</span>', '<span class="u-subj">Re: Would you read it?</span>', 6)
for a, b in (('Mon Feb 1, 8:00 am', 'Launch day, 8:00 am'), ('Tue Feb 2, 8:00 am', 'Day 2, 8:00 am'), ('Wed Feb 3, 6:00 pm', 'Last day, 6:00 pm')):
    p.rep(a + '</small>', b + '</small>')
p.s = re.sub(r'<span class="u-edt">The Return is open</span><span class="u-eds">Your first paid role after a career break\. Doors close Wed Feb 3\.</span>',
             '<span class="u-edt">Last call: The Return closes tonight</span><span class="u-eds">Your first paid role after a career break. Doors close at midnight.</span>', p.s)
p.s = p.s.replace('<span class="u-date">Monday, February 1</span>', '<span class="u-date">Last day of the launch</span>').replace('Re: The Return is open<br>', 'Re: Last call<br>')
cells = ''.join(f'<i class="o">{d}</i>' for d in range(1, 5)) + ''.join(f'<i data-day="{d}" class="">{d}</i>' for d in range(5, 32)) + '<i data-day="32" class="l">1</i>'
p.sub(r'<div class="dc-d" style="grid-template-columns:repeat\(34,minmax\(0,1fr\)\)">.*?</div>', '<div class="dc-d" style="grid-template-columns:repeat(32,minmax(0,1fr))">' + cells + '</div>')
p.rep('<span class="dc-now" data-daylab>Mon Jan 4</span>', '<span class="dc-now" data-daylab>Tue Jan 5</span>')
p.save('dec')

p = Part(sec('dec-h'))
p.rep("<h2>Your January, about 30 minutes at a time.</h2>", "<h2>Your January, <em>30 to 60 minutes at a time.</em></h2>")
p.rep('Five stretches, one launch.', 'Four weeks, a win every week, every task in view.')
p.save('dec-h')

BTN = lambda label, cta: (f'<a class="btn" href="#price" data-join data-cta="{cta}"><span class="sf-b" aria-hidden="true"><svg><use href="#sf"/></svg></span>'
                          f'<span class="bt">{label}</span><svg class="ar"><use href="#arr"/></svg></a>')
OLD_BTN = r'<a class="btn join has-sf" href="#" data-join><span class="sf" aria-hidden="true">.*?</span><span>Start my first paid offer</span></a>'
ALT_OLD = r'<p class="alt"><span data-btnp>\$850 today</span>, <span data-ctaline>or \$1,500 in full</span>\. Doors close Mon Dec 21\.(?: <a href="#order" data-toorder>See both options</a>)?</p>'
ALT_NEW = '<p class="alt">$850 today, or $1,500 in full. Doors close Thu Dec 24. <a href="#price">See both options</a></p>'
MSGS = r'<p class="msg closed">Doors are closed\. Thank you\.</p>\s*<p class="msg soon">Doors open Wed Dec 9, live on Day 2\.</p>'

p = Part(sec('dec-end'))
p.rep("<h3>That's the month. It starts Mon Jan 4.</h3><p class=\"de-after\">By Wed Feb 3 you have:</p>", '<h3>That’s the month. It starts Tue Jan 5.</h3><p class="de-after">By Mon Feb 1 you have:</p>')
p.sub(r'<ul class="de-list">.*?</ul>', '<ul class="de-list"><li>Your Exit Number, your reader and your topic</li><li>10 real people who know what you’re building</li><li>One offer with a price, a page and a checkout</li><li>Your sales email and launch emails, sent</li><li>A plan for your next cycle</li></ul>')
p.sub(OLD_BTN, BTN('Yes, I want my first sale', 'month')).sub(ALT_OLD, ALT_NEW).sub(MSGS, '')
p.save('dec-end')

p = Part(sec('ana'))
p.rep('30 days, one launch, in a room instead of alone.', '30 days, one launch, with me checking your work instead of alone.')
p.rep('Round 1 starts Mon Jan 4, and doors close Mon Dec 21.', 'The Exit Lab starts Tue Jan 5, and doors close Thu Dec 24.')
p.save('ana')

FAQ = """{{FAQ}}"""
p = Part(sec('faq'))
p.rep("<h2>What's stopping you, answered.</h2>", '<h2>What’s stopping you, <em>answered.</em></h2>')
p.s = p.s.replace('sean@theafterharvest.com', 'anaxcalin@gmail.com')
p.sub(OLD_BTN, BTN('Yes, I want my first sale', 'faq')).sub(ALT_OLD, ALT_NEW).sub(MSGS, '')
p.sub(r'<div class="fq-l">.*?</div>\s*(?=</div>\s*</section>)', '<div class="fq-l">{{FAQ}}</div>')
p.save('faq')

p = Part(sec('fin'))
p.sub(r'<img class="bdg bdg-lock" src="\.\./img/badges/doors-close\.webp"[^>]*>\s*', '')   # the painted badge says Dec 21
p.rep('<i data-n="21" class="rd" style="--i:21">21</i>', '<i data-n="21" style="--i:21">21</i>').rep('<i data-n="24" style="--i:24">24</i>', '<i data-n="24" class="rd" style="--i:24">24</i>')
p.rep('Doors close on the 21st at 11:59 pm New York. Round 1 starts Mon Jan 4.', 'Doors close on the 24th at 11:59 pm New York. The Exit Lab starts Tue Jan 5.')
p.rep('<h2>Doors close Monday, December 21.</h2>', '<h2>Doors close Thursday, <em>December 24.</em></h2>')
p.sub(r'<p>Everyone in Round 1 starts together on Mon Jan 4.*?</p>', '<p>Everyone starts together on Tue Jan 5, so we can review your work at the same moments and you’re never a week behind. That’s why the doors close on Thu Dec 24 at 11:59 pm New York.</p>')
p.rep("<p class=\"fn-stack\">The program, the AI coach for a year, every workshop I've run, and your launch in front of my readers.</p>",
      '<p class="fn-stack">30 days, four live review calls, Ana AI Coach, three bonuses and the First Sale Guarantee.</p>')
p.sub(OLD_BTN, BTN('Yes, I want my first sale', 'fin'))
p.sub(r'<p class="alt"><span data-btnp>\$850 today</span>, <span data-ctaline>or \$1,500 in full</span>\. Doors close Mon Dec 21\.</p>', '<p class="alt">$850 today, or $1,500 in full. Doors close Thu Dec 24.</p>')
p.sub(MSGS, '')
p.s = p.s.replace('sean@theafterharvest.com', 'anaxcalin@gmail.com')
p.save('fin')
