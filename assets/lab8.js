/* The Exit Lab offer long (/program), v8. Runs after assets/exitlab.js (window.LAB: checkout, the dates, the phases).
   The header's time and slimming come from the registration page's own script; the month moving sideways and the
   December calendar from the v6 page (assets/offer.js); the rest is this page's. Reduced motion: everything final. */
(function () {
  var d = document, L = window.LAB || {}, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var qs = new URLSearchParams(location.search), now = function () { return qs.get('now') ? Date.parse(qs.get('now')) + (Date.now() - T0) : Date.now() }, T0 = Date.now();
  var phase = d.documentElement.dataset.phase || 'open';

  /* ---- the time until doors open (before Day 2) or close (Thu Dec 24, 11:59 pm New York), in every time zone */
  (function () {
    var target = phase === 'pre' ? L.OPENS : L.CLOSES, els = {};
    d.querySelectorAll('[data-cd-label]').forEach(function (e) { e.textContent = phase === 'pre' ? 'Doors open in' : phase === 'closed' ? 'Doors are closed' : 'Doors close in' });
    if (phase === 'closed') { d.querySelectorAll('.lcd,.fb-cd,.pb-cd').forEach(function (e) { e.hidden = true }); d.querySelectorAll('[data-local-close],.lab-pbar .pb-d').forEach(function (e) { e.textContent = 'Doors closed Thu Dec 24' }); return }
    ['d', 'h', 'm', 's'].forEach(function (k) { els[k] = d.querySelectorAll('[data-cd="' + k + '"]') });
    function pad(n) { return (n < 10 ? '0' : '') + n }
    function tick() {
      var t = Math.max(0, target - now()), v = { d: String(Math.floor(t / 864e5)), h: pad(Math.floor(t / 36e5) % 24), m: pad(Math.floor(t / 6e4) % 60), s: pad(Math.floor(t / 1e3) % 60) };
      Object.keys(v).forEach(function (k) { els[k].forEach(function (e) { if (e.textContent !== v[k]) { e.textContent = v[k]; if (e.tagName === 'B' && !reduce) { e.classList.remove('flip'); void e.offsetWidth; e.classList.add('flip') } } }) });
    }
    tick(); setInterval(tick, 1000);
    /* the last day: the whole plate turns red */
    if (phase === 'open' && target - now() < 864e5) d.querySelectorAll('.lcd').forEach(function (e) { e.classList.add('last') });
    /* the closing time in their own city, under the name */
    var lc = d.querySelector('[data-local-close]');
    try {
      var tz = Intl.DateTimeFormat().resolvedOptions().timeZone;
      if (lc && phase === 'pre') lc.textContent = 'Doors open live on Day 2 · Wed Dec 9';
      else if (lc && tz && !/New_York|Detroit|Toronto/.test(tz)) {
        var t = new Date(L.CLOSES).toLocaleString('en-US', { weekday: 'short', month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit', timeZone: tz }).replace(' AM', ' am').replace(' PM', ' pm');
        lc.textContent = 'Doors close ' + t + ' · ' + tz.split('/').pop().replace(/_/g, ' ');
      }
    } catch (e) {}
  })();

  /* ---- the header slims once you scroll; the phone bars come in after the hero */
  (function () {
    var fb = d.querySelector('.fb'), on = false, q = false, pbar = d.getElementById('pbar'), hero = d.querySelector('[data-hero]'), fin = d.getElementById('finalBtn') || d.querySelector('.fin .btn');
    function upd() {
      q = false; var y = scrollY;
      if (fb) { if (!on && y > 160) { on = true; fb.classList.add('min') } else if (on && y < 90) { on = false; fb.classList.remove('min') } }
      var past = hero ? hero.getBoundingClientRect().bottom < 0 : y > 600;
      if (pbar) pbar.classList.toggle('on', past);
    }
    addEventListener('scroll', function () { if (!q) { q = true; requestAnimationFrame(upd) } }, { passive: true }); upd();
  })();

  /* ---- the three steps in the header: set by what the visitor is reading (the road's lit stop, the January frame in
     the middle), never by something just peeking in */
  var lts = d.querySelectorAll('.lt li'), stepNow = 0;
  function setStep(n) {
    if (n === stepNow) return; stepNow = n;
    lts.forEach(function (li) { var k = +li.dataset.lt; li.classList.toggle('now', k === n); li.classList.toggle('done', k < n) });
  }

  /* ---- reveal on scroll (the registration page's: CSS hides only once this runs) */
  (function () {
    var rs = d.querySelectorAll('[data-r]');
    if (!('IntersectionObserver' in window) || reduce) { rs.forEach(function (x) { x.classList.add('in') }); return }
    d.documentElement.classList.add('anim-on');
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting && (e.intersectionRatio >= .2 || e.intersectionRect.height >= Math.min(180, innerHeight * .22))) { e.target.classList.add('in'); io.unobserve(e.target) } }) }, { threshold: [0, .02, .05, .1, .2], rootMargin: '0px 0px -60px 0px' });   /* a block taller than the screen counts as seen once a good slice is in view (Winnow 5: the FAQ stayed blank) */
    rs.forEach(function (x) { io.observe(x) });
    setTimeout(function () { rs.forEach(function (x) { if (x.getBoundingClientRect().top < innerHeight * .5) x.classList.add('in') }) }, 1500);
  })();

  /* ---- "Which one sounds like you?": their message goes out, Ana types, her answer comes back */
  (function () {
    var box = d.querySelector('.x-dm'); if (!box) return;
    var A = [
      ['You’re missing the order, not an idea.', 'What people already ask you for is usually what they’ll pay for. You’ve heard it for years and filed it under “being helpful”. Week 2, What to Sell, turns it into one offer with a price, a page and a checkout, by January 18.', 'Fixed in Week 2: one offer, priced to fit your Exit Number.'],
      ['You need ten real people, not an audience.', 'I started with 12 subscribers. Jill made $1,500 in a month from under 400 subscribers after building her money map. Week 1, Your People, picks your reader and your topic. By day 7 you’ve invited 10 real people, in your own words.', 'Fixed in Week 1: 10 real people by day 7.'],
      ['Useful with nothing to buy is a hobby with a mailing list.', 'The gap is rarely the writing. Amaya had an 8,000-reader newsletter that made a few hundred dollars in a year. Then she did more in three days toward real revenue than in the previous 13 months. Weeks 2 and 3 give your readers something to buy, and a sales email that asks them to buy it.', 'Fixed in Weeks 2 and 3: an offer, and the email that sells it.'],
      ['Then it’s for you.', 'One task a day, 30 to 60 minutes, unlocked each morning. Every task comes with a worksheet, and Ana AI Coach gives you feedback the same day. You don’t need a free weekend. You need the next small step, and someone checking it.', 'Built for the hour before work, or after the kids are asleep.'],
      ['Good. You don’t need to be.', 'I’ve made $1.4M without a single sales call. You sell in writing, to people who already trust you. If you can write a good email to a friend, you can do this. Week 3, Sell It in Writing: your sales email, subject lines, objections and launch emails, reviewed live by me.', 'Fixed in Week 3: you sell by email. No calls.'],
      ['Most courses hand you videos and leave you alone.', 'This one has a date, a task every day, four live review calls, feedback every day, and real people seeing your offer in January. And it comes with the First Sale Guarantee, so you’re not the only one taking the risk.', 'A date, a daily task, live reviews and a guarantee.']
    ];
    var bs = box.querySelectorAll('[data-q]'), th = box.querySelector('.dm-th'), me = box.querySelector('[data-me]'), h = box.querySelector('[data-h]'), p = box.querySelector('[data-p]'), fx = box.querySelector('[data-fix]'), ty = box.querySelector('[data-typing]'), bar = box.querySelector('.im-bar'), timer = 0, tt = 0;
    function show(i, quick) {
      bs.forEach(function (b) { b.setAttribute('aria-pressed', +b.dataset.q === i) });
      var chip = box.querySelector('.im-sg[data-q="' + i + '"]') || bs[i];
      if (chip.parentNode && chip.parentNode.scrollTo) chip.parentNode.scrollTo({ left: chip.offsetLeft - 10, behavior: reduce ? 'auto' : 'smooth' });
      var msg = chip.textContent;
      h.textContent = A[i][0]; p.textContent = ' ' + A[i][1]; fx.textContent = A[i][2];
      clearTimeout(timer); clearInterval(tt);
      if (quick || reduce) { me.textContent = msg; ty.textContent = ''; bar.classList.remove('on'); th.className = 'dm-th im-th s3'; return }
      th.className = 'dm-th im-th s0'; bar.classList.add('on'); ty.textContent = '';
      var n = 0; tt = setInterval(function () {               /* the suggestion types itself into the field */
        n += 3; ty.textContent = msg.slice(0, n);
        if (n >= msg.length) { clearInterval(tt);
          timer = setTimeout(function () {                        /* sent */
            me.textContent = msg; ty.textContent = ''; bar.classList.remove('on'); th.className = 'dm-th im-th s1';
            timer = setTimeout(function () { th.className = 'dm-th im-th s2';   /* Ana is typing */
              timer = setTimeout(function () { th.className = 'dm-th im-th s3'; th.scrollTop = th.scrollHeight }, 1200); th.scrollTop = th.scrollHeight }, 600); th.scrollTop = th.scrollHeight }, 350) }
      }, 28);
    }
    bs.forEach(function (b) { b.addEventListener('click', function () { show(+b.dataset.q) }) });
    show(0, true);
    if ('IntersectionObserver' in window && !reduce) {
      th.className = 'dm-th im-th s0';
      var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { io.disconnect(); show(0) } }, { threshold: .5 }); io.observe(th);
    }
  })();

  d.querySelectorAll('.wl-row,.wl-col').forEach(function (r) { r.addEventListener('click', function () { r.classList.toggle('paused') }) });

  /* ---- the road: it draws itself as you scroll; each stop (its picture on the road and its card) lights when the
     line reaches it */
  (function () {
    var map = d.querySelector('[data-road]'); if (!map) return;
    var ink = map.querySelector('.rd-ink'), end = map.querySelector('.rd-end'), boat = map.querySelector('.rd2-boat'), len = ink.getTotalLength(), at = { 1: .232, 2: .557, 3: .865 };
    ink.style.strokeDasharray = len + ' ' + len;
    function upd() {
      var r = map.getBoundingClientRect(), p = reduce ? 1 : Math.min(1, Math.max(0, (innerHeight * .8 - r.top) / (r.height * .9)));
      ink.style.strokeDashoffset = len * (1 - p);
      if (boat) { var pt = ink.getPointAtLength(len * Math.min(.985, p)), pt2 = ink.getPointAtLength(Math.min(len, len * p + 6));
        boat.style.left = (pt.x / 16) + '%'; boat.style.top = (pt.y / 6.2) + '%'; boat.style.transform = 'translate(-50%,-78%) scaleX(' + (pt2.x >= pt.x ? 1 : -1) + ')' }
      var last = 0;
      map.querySelectorAll('[data-stop]').forEach(function (s) { var on = p >= at[s.dataset.stop]; s.classList.toggle('lit', on); if (on) last = Math.max(last, +s.dataset.stop) });
      var rr = map.getBoundingClientRect(); if (rr.top < innerHeight * .6 && rr.bottom > innerHeight * .3) setStep(last || 1);
      if (end) end.classList.toggle('lit', p >= .96);
    }
    addEventListener('scroll', function () { requestAnimationFrame(upd) }, { passive: true }); addEventListener('resize', upd); upd();
  })();

  /* ---- January, moving sideways (v6): on a laptop the month is pinned and the frame in the middle is lit, the
     calendar under it fills to the end of that stretch; on a phone it's a swipe with dots */
  (function () {
    var dec = d.querySelector('section[data-dec]'); if (!dec) return;
    var track = dec.querySelector('.dec-track'), frs = [].slice.call(dec.querySelectorAll('.fr')), cells = dec.querySelectorAll('[data-day]'), lab = dec.querySelector('[data-daylab]');
    var mq = matchMedia('(min-width: 1101px) and (min-height: 620px)'), pin = false, span = 0, last = -1;
    var LABS = ['Tue Jan 5', 'Jan 5 to 11', 'Jan 12 to 18', 'Jan 19 to 25', 'Jan 26 to Feb 1'];
    function light(i) {
      if (i === last) return; last = i;
      frs.forEach(function (f, k) { f.classList.toggle('on', k === i) });
      var a = +frs[i].dataset.from, z = +frs[i].dataset.to;
      cells.forEach(function (c) { var n = +c.dataset.day; c.classList.toggle('done', n <= z); c.classList.toggle('cur', n >= a && n <= z) });
      if (lab) lab.textContent = LABS[i] || '';
      setStep(i === 0 ? 1 : i === 4 ? 4 : i);
    }
    var cx = [];                                   /* where each frame's centre sits on the track */
    function measure() { var tr = track.getBoundingClientRect(); cx = frs.map(function (f) { var r = f.getBoundingClientRect(); return r.left - tr.left + r.width / 2 }) }
    function move() {
      if (!pin || !cx.length) return;
      var r = dec.getBoundingClientRect(), p = Math.min(1, Math.max(0, -r.top / Math.max(1, r.height - innerHeight)));
      var f = p * (frs.length - 1), i0 = Math.floor(f), i1 = Math.min(frs.length - 1, i0 + 1), t = f - i0;
      var s = Math.min(1, Math.max(0, (t - .3) / .4)); s = s * s * (3 - 2 * s);   /* each week rests in the middle, then glides */
      var x = (cx[i0] + (cx[i1] - cx[i0]) * s) - innerWidth / 2;
      track.style.transform = 'translate3d(' + (-x).toFixed(1) + 'px,0,0)';
      light(s > .5 ? i1 : i0);
    }
    function size() {
      pin = mq.matches && !reduce; dec.classList.toggle('is-pin', pin);
      if (!pin) { dec.style.height = ''; track.style.transform = ''; frs.forEach(function (f) { f.classList.add('on') }); last = -1; return }
      track.style.transform = ''; measure();
      dec.style.height = (frs.length * innerHeight * .9 + innerHeight) + 'px'; last = -1; move();
    }
    size(); addEventListener('resize', size); addEventListener('scroll', move, { passive: true });
    var dots = dec.querySelectorAll('.dec-dots i');
    track.addEventListener('scroll', function () {
      if (pin || !frs.length) return;
      var k = Math.round(track.scrollLeft / (frs[0].getBoundingClientRect().width + 14));
      dots.forEach(function (x, j) { x.classList.toggle('on', j === k) });
      setStep(k === 0 ? 1 : k === 4 ? 4 : k);
    }, { passive: true });
    if (d.fonts) d.fonts.ready.then(size);
  })();

  /* ---- the December calendar (v6): the days gone in New York crossed off, today marked, the 24th circled */
  d.querySelectorAll('[data-nov]').forEach(function (cal) {
    var g = {}; new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', year: 'numeric', month: 'numeric', day: 'numeric' }).formatToParts(new Date(now())).forEach(function (x) { g[x.type] = +x.value });
    var M = +(cal.dataset.month || 12), today = g.year > 2026 || (g.year === 2026 && g.month > M) ? 32 : (g.year === 2026 && g.month === M ? g.day : 0);
    cal.querySelectorAll('[data-n]').forEach(function (c) { var n = +c.dataset.n; c.classList.toggle('x', n < today); c.classList.toggle('today', n === today) });
    function place() {
      var box = cal.getBoundingClientRect(), rd = cal.querySelector('.rd'), ring = cal.querySelector('.nov-ring'); if (!rd || !ring) return;
      var r = rd.getBoundingClientRect(), q = ring.getBoundingClientRect();
      ring.style.left = (r.left - box.left + r.width / 2 - q.width / 2) + 'px'; ring.style.top = (r.top - box.top + r.height / 2 - q.height / 2) + 'px';
    }
    place(); addEventListener('resize', place); if (d.fonts) d.fonts.ready.then(place);
  });

  /* ---- Why listen to me: the index cards deal in one by one and the numbers count up */
  (function () {
    var box = d.querySelector('[data-why]'); if (!box) return;
    function go() {
      box.classList.add('in');
      box.querySelectorAll('b[data-to]').forEach(function (b, k) {
        var to = parseFloat(b.dataset.to), dec = +(b.dataset.decimals || 0), pre = b.dataset.pre || '', suf = b.dataset.suf || '', t0 = 0;
        if (reduce || !to) return;
        function fmt(v) { return pre + (dec ? v.toFixed(dec) : Math.round(v).toLocaleString('en-US')) + suf }
        b.textContent = fmt(0);
        setTimeout(function () { requestAnimationFrame(function f(n) { if (!t0) t0 = n; var e = Math.min(1, (n - t0) / 1300), v = to * (1 - Math.pow(1 - e, 3)); b.textContent = fmt(v); if (e < 1) requestAnimationFrame(f); else b.textContent = fmt(to) }) }, 250 + k * 180);
      });
    }
    if (reduce || !('IntersectionObserver' in window)) { box.classList.add('in'); return }
    var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { io.disconnect(); go() } }, { threshold: .35 }); io.observe(box);
  })();

  /* ---- the hours calendar: a small painted object beside every event, and the red "now" line creeping down */
  (function () {
    var ICONS = [[/dinner|lunch/i, 'dk-dish', 'k-meal'], [/exit lab/i, 'dk-sunflower', 'k-lab'], [/coach/i, 'mini-wa', 'k-coach'], [/client call/i, 'coffee', 'k-work'], [/client/i, 'planner', 'k-work'], [/email/i, 'env', 'k-mail'], [/school/i, 'sticky', 'k-life'], [/list|question/i, 'notes5', 'k-task']];
    d.querySelectorAll('.v6 .eve .cv-e').forEach(function (e) {
      var b = e.querySelector('b'); if (!b || e.querySelector('.cv-ic')) return;
      for (var k = 0; k < ICONS.length; k++) if (ICONS[k][0].test(b.textContent)) {
        var im = d.createElement('img'); im.className = 'cv-ic'; im.alt = ''; im.loading = 'lazy';
        im.src = ICONS[k][1].indexOf('../') === 0 ? '../img/' + ICONS[k][1].slice(3) + '.png' : '../img/vip/paint/' + ICONS[k][1] + '.webp';
        e.insertBefore(im, e.firstChild); e.classList.add('has-ic', ICONS[k][2]); break;
      }
      if (matchMedia('(max-width:760px)').matches && e.offsetHeight < 60) { e.classList.add('ic-sm'); var c = e.querySelector('.cv-ic'); if (c) c.remove(); e.classList.remove('has-ic') }

    });
  })();

  /* ---- word for word: tap a screenshot to read it big */
  d.querySelectorAll('.pf').forEach(function (b) { b.addEventListener('click', function () {   /* a close button, focus inside, focus back after (Winnow B10) */
    var z = d.createElement('div'); z.className = 'pf-zoom'; z.setAttribute('role', 'dialog'); z.setAttribute('aria-modal', 'true'); z.setAttribute('aria-label', b.querySelector('img').alt);
    z.innerHTML = '<button type="button" class="pf-x" aria-label="Close">×</button><img alt="">';
    var im = z.querySelector('img'); im.src = b.querySelector('img').src; im.alt = b.querySelector('img').alt;
    function close() { z.remove(); d.removeEventListener('keydown', k); b.focus() }
    function k(e) { if (e.key === 'Escape') close(); if (e.key === 'Tab') { e.preventDefault(); z.querySelector('.pf-x').focus() } }
    z.addEventListener('click', close); d.addEventListener('keydown', k);
    d.body.appendChild(z); z.querySelector('.pf-x').focus();
  }) });

  /* ---- the math: the sales it takes, as SOLD tags you can count */
  (function () {
    var out = d.querySelector('.x-math [data-out]'), tags = d.querySelector('[data-tags]'); if (!out || !tags) return;
    function draw() { var n = parseInt(out.textContent, 10) || 0, k = Math.min(n, 40), h = '';
      for (var i = 0; i < k; i++) h += '<i style="--i:' + i + '"></i>';
      tags.innerHTML = h + (n > 40 ? '<b>+' + (n - 40) + '</b>' : '') }
    new MutationObserver(draw).observe(out, { childList: true, characterData: true, subtree: true }); draw();
  })();

  /* ---- her signature writes itself (the registration page's pen) */
  d.querySelectorAll('.hwg-cap svg.sig').forEach(function (svg) {   /* every signature on the page (the letter, the guarantee, the promise note) */
    if (reduce || !('IntersectionObserver' in window)) return;
    var ps = [].slice.call(svg.querySelectorAll('.sp')), nib = svg.querySelector('.nib'), lens = ps.map(function (p) { return p.getTotalLength() });
    ps.forEach(function (p, i) { p.style.strokeDasharray = (lens[i] + 2) + ' ' + (lens[i] + 2); p.style.strokeDashoffset = lens[i] + 2 });
    svg.classList.add('wet');
    var T = 1150, tot = lens.reduce(function (a, b) { return a + b }, 0), segs = [], t = 0;
    lens.forEach(function (l, i) { var du = Math.max(45, T * l / tot); segs.push({ i: i, s: t, d: du }); t += du + (l < 40 ? 8 : 28) }); var end = t;
    function ease(x) { return x < .5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2 }
    function frame(t0) { return function (n) { var e = n - t0;
      segs.forEach(function (g) { var k = Math.min(1, Math.max(0, (e - g.s) / g.d)), l = lens[g.i], v = ease(k); ps[g.i].style.strokeDashoffset = (l + 2) * (1 - v);
        if (nib && k > 0 && k < 1) { var pt = ps[g.i].getPointAtLength(l * v); nib.setAttribute('cx', pt.x); nib.setAttribute('cy', pt.y); nib.setAttribute('opacity', '1') } });
      if (e < end) requestAnimationFrame(frame(t0)); else { if (nib) nib.setAttribute('opacity', '0'); setTimeout(function () { svg.classList.remove('wet') }, 150) } } }
    var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { io.disconnect(); setTimeout(function () { requestAnimationFrame(function (n) { frame(n)(n) }) }, 250) } }, { threshold: .6 }); io.observe(svg);
  });

  /* ---- the event clock (Sean, Dec 2: "this is an event sales page, rooted in the live event"): one state per moment
     of The Exit Plan's real schedule (Dec 8 to 10, 12:00 pm New York, about 90 minutes; doors open live on Day 2 at
     about 12:55 pm; close Thu Dec 24, 11:59 pm New York). Every word and stamp below follows the real time. */
  (function () {
    var U = function (m, dd, h, mi) { return Date.UTC(2026, m, dd, h, mi || 0) };
    var D1 = U(11, 8, 17), D2 = U(11, 9, 17), D3 = U(11, 10, 17), LEN = 90 * 6e4, OPEN = L.OPENS || U(11, 2, 0), LIVEO = L.LIVE || U(11, 9, 17, 55), LAST = U(11, 24, 5), CLOSE = L.CLOSES || U(11, 25, 4, 59);
    var t = now(), ph, k;
    if (t < D1) { ph = 'pre'; k = 0 }
    else if (t < D1 + LEN) { ph = 'live1'; k = 1 }
    else if (t < D2) { ph = 'd1'; k = 1.5 }
    else if (t < LIVEO) { ph = 'live2pre'; k = 2 }
    else if (t < D2 + LEN) { ph = 'live2'; k = 2 }
    else if (t < D3) { ph = 'd2'; k = 2.5 }
    else if (t < D3 + LEN) { ph = 'live3'; k = 3 }
    else if (t < LAST) { ph = 'post'; k = 3.5 }
    else if (t < CLOSE) { ph = 'last'; k = 4 }
    else { ph = 'closed'; k = 4.6 }
    var live = /^live/.test(ph), day = ph.charAt(4) || (ph.charAt(1) === '1' ? '1' : '');
    d.documentElement.dataset.ev = ph; if (live) d.documentElement.classList.add('ev-live');
    var T = {
      pre:      ['Doors are open. I walk you through it live on Day 2, Wed Dec 9.', 'The Exit Plan · free and live · Dec 8 to 10 · 12:00 pm New York', 'Starts Tue Dec 8'],
      live1:    ['Live right now: Day 1. The doors are already open.', 'Day 1 · Your people', 'Live now · Day 1'],
      d1:       ['Day 1 is done. Tomorrow, on Day 2, I walk you through the Lab.', 'Tomorrow · Day 2 · 12:00 pm New York · the Lab, live', 'Day 2 tomorrow'],
      live2pre: ['Live right now: Day 2. The Lab, in a few minutes.', 'Day 2 · What to sell', 'Live now · Day 2'],
      live2:    ['Live right now: Day 2. I’m walking you through the Lab.', 'Day 2 · The Lab, live', 'Live now · Day 2'],
      d2:       ['You heard me make this offer live, on Day 2.', 'As offered live on Day 2 · Day 3 tomorrow, 12:00 pm New York', 'Day 3 tomorrow'],
      live3:    ['Live right now: Day 3. Bring your questions.', 'Day 3 · From first sale to steady income', 'Live now · Day 3'],
      post:     ['The workshop is over. The Lab isn’t.', 'As offered live on Day 2 · Doors close Thu Dec 24', 'Doors open'],
      last:     ['Last day. Doors close tonight, 11:59 pm New York.', 'Last day · Doors close tonight · 11:59 pm New York', 'Last day'],
      closed:   ['Doors are closed. Thank you for being there.', 'The Exit Plan · Dec 8 to 10, 2026', 'Closed']
    }[ph];
    d.querySelectorAll('[data-ev-kick]').forEach(function (e) { e.textContent = T[0] });
    var CHY = { pre: 'Free and live · Dec 8 to 10', d1: 'Day 2 tomorrow · the Lab, live', d2: 'Day 3 tomorrow', post: 'Doors close Thu Dec 24', last: 'Doors close tonight', closed: 'The Exit Plan · Dec 8 to 10' };
    d.querySelectorAll('[data-ev-chytxt]').forEach(function (e) { e.textContent = CHY[ph] || T[1] });
    d.querySelectorAll('[data-ev-tkk]').forEach(function (e) { e.textContent = T[2] });
    d.querySelectorAll('[data-ev-tkline]').forEach(function (e) { e.textContent = T[1] });
    d.querySelectorAll('.ev-chy-l').forEach(function (e) { e.textContent = live ? 'LIVE' : ph === 'last' ? 'LAST DAY' : ph === 'closed' ? 'ENDED' : (ph === 'pre' || ph === 'd1') ? 'COMING UP' : 'DOORS OPEN' });
    var still = live ? 'Live now · The Exit Plan · Day ' + (ph === 'live1' ? 1 : ph === 'live3' ? 3 : 2) : 'Ana Calin · How We Grow';   /* the kicker and caption already say when; the still just says who */
    var cap = /^(pre|live1|d1|live2pre)$/.test(ph) ? 'Watch me walk through the Lab live on Day 2. The recording goes up here the night of Wed Dec 9.' : ph === 'live2' ? 'I’m walking through the Lab live, right now.' : ph === 'closed' ? 'Ana Calin, How We Grow.' : 'Ana Calin, How We Grow. I walked through the Lab live on Day 2.';
    d.querySelectorAll('[data-ev-still]').forEach(function (e) { e.textContent = still });
    if (now() < OPEN) d.querySelectorAll('.hx .bq').forEach(function (e) { e.textContent = 'opens soon' });   /* before checkout opens the header button doesn't sell (Winnow 6) */
    d.querySelectorAll('[data-ev-wtitle]').forEach(function (e) { e.textContent = live ? 'The Exit Plan · Day ' + (ph === 'live1' ? 1 : ph === 'live3' ? 3 : 2) + ' · Live' : 'The Exit Plan · Live workshop' });
    d.querySelectorAll('[data-ev-badge]').forEach(function (e) { e.lastChild.nodeValue = live ? 'Live · Day ' + (ph === 'live1' ? 1 : ph === 'live3' ? 3 : 2) : ph === 'pre' ? 'Coming up · Dec 8' : ph === 'd1' ? 'Next · Day 2 tomorrow' : ph === 'd2' ? 'Next · Day 3 tomorrow' : 'Ended · Dec 8 to 10' });
    d.querySelectorAll('[data-ev-cap]').forEach(function (e) { e.textContent = cap });
    if (ph === 'closed') d.querySelectorAll('.ev-tk-t').forEach(function (e) {   /* closed reads as closed: no price, no doors-close line */
      var f = ['Doors closed Thu Dec 24', 'The Exit Plan · Dec 8 to 10, 2026', 'Thank you for being there', 'Get on the list at How We Grow'];
      e.innerHTML = f.concat(f).map(function (x, i) { return '<span' + (i >= f.length ? ' aria-hidden="true"' : '') + '>' + x + '</span>' }).join('') });
    var air = d.querySelector('[data-ev-air]');
    if (air && live) { air.hidden = false; air.querySelector('[data-ev-airtxt]').textContent = 'Live now · Day ' + (ph === 'live1' ? 1 : ph === 'live3' ? 3 : 2) }
    if (live) d.querySelectorAll('.lab-pbar .pb-t small').forEach(function (e) { e.textContent = '● Live now · Day ' + (ph === 'live1' ? 1 : ph === 'live3' ? 3 : 2); e.classList.add('ev-pblive') });
    if (ph === 'last') d.querySelectorAll('.lab-pbar .pb-t small').forEach(function (e) { e.textContent = 'Last day · doors close tonight'; e.classList.add('ev-pblive') });
    d.querySelectorAll('[data-ev-stamp]').forEach(function (e) { e.textContent = t < LIVEO ? 'Doors are open now · live on Day 2, Wed Dec 9' : 'Offered live · Wed Dec 9, 12:55 pm New York' });
    var fill = d.querySelector('[data-ev-fill]'); if (fill) fill.style.width = (Math.max(0, Math.min(4, k - 1)) / 4 * 100) + '%';
    /* the timeline: days gone crossed off, today marked, a marker where we are */
    var tl = d.querySelector('[data-ev-tl]');
    if (tl) {
      var lis = tl.querySelectorAll('li');
      lis.forEach(function (li) { var n = +li.dataset.k; li.classList.toggle('past', n < k); li.classList.toggle('now', Math.abs(n - k) < .01) });
      var you = tl.querySelector('.ev-you'), place = function () {
        var a = lis[Math.max(0, Math.min(lis.length - 1, Math.floor(k) - 1))], bb = lis[Math.max(0, Math.min(lis.length - 1, Math.ceil(k) - 1))];
        var ra = a.getBoundingClientRect(), rb = bb.getBoundingClientRect(), rt = tl.getBoundingClientRect(), f = k - Math.floor(k);
        var x = k < 1 ? ra.left - rt.left - 8 : (ra.left + ra.width / 2) + ((rb.left + rb.width / 2) - (ra.left + ra.width / 2)) * f - rt.left;
        you.style.left = Math.max(you.offsetWidth / 2 + 4, x) + 'px';
      };
      place(); addEventListener('resize', place); if (d.fonts) d.fonts.ready.then(place);
      /* phones: the strip scrolls so today sits in the middle */
      var cur = tl.querySelector('li.now') || lis[Math.max(0, Math.min(lis.length - 1, Math.round(k) - 1))];
      if (cur && tl.scrollWidth > tl.clientWidth) tl.scrollLeft = cur.offsetLeft - (tl.clientWidth - cur.offsetWidth) / 2;
    }
    /* New York's clock, ticking in the hero's caption */
    var ny = d.querySelectorAll('[data-ev-nyclock]');
    function clock() { var s = new Date(now()).toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit', timeZone: 'America/New_York' }).replace(' AM', ' am').replace(' PM', ' pm'); ny.forEach(function (e) { e.textContent = s + ' New York' }) }
    if (ny.length) { clock(); setInterval(clock, 15000) }
    /* the tab: a red dot while live, the time left on the doors */
    var base = d.title;
    function tab() { if (ph === 'closed') { d.title = base; return } if (now() < OPEN) { d.title = (live ? '● LIVE · ' : '') + 'Opens soon · ' + base; return } var ms = CLOSE - now(), dd = Math.floor(ms / 864e5), hh = Math.floor(ms / 36e5) % 24;
      d.title = (live ? '● LIVE · ' : '') + (ph === 'last' ? 'Last day · ' : dd > 0 ? 'Doors close in ' + dd + 'd · ' : 'Doors close in ' + hh + 'h · ') + base }
    tab(); setInterval(tab, 60000);
    if (live) {   /* the favicon gets a small red dot while she's live */
      try { var c = d.createElement('canvas'); c.width = c.height = 64; var x = c.getContext('2d'), im = new Image();
        im.onload = function () { x.drawImage(im, 0, 0, 64, 64); x.fillStyle = '#E3242B'; x.beginPath(); x.arc(50, 14, 12, 0, 7); x.fill(); x.strokeStyle = '#fff'; x.lineWidth = 3; x.stroke();
          d.querySelectorAll('link[rel~=icon]').forEach(function (l) { l.href = c.toDataURL() }) };
        im.src = '../img/lab/brand/favicon-192.png' } catch (e) {}
    }
  })();

  /* ---- pay in full: every button line follows the receipt's choice (Winnow B8) */
  d.querySelectorAll('.tiers button[data-plan]').forEach(function (x) {
    x.addEventListener('click', function () {
      var full = x.getAttribute('data-plan') === 'full';
      d.querySelectorAll('[data-btnp]').forEach(function (e) { e.textContent = full ? '$1,500 today' : '$850 today' });
      d.querySelectorAll('[data-ctaline]').forEach(function (e) { e.textContent = full ? 'or 2 payments of $850' : 'or $1,500 in full' });
      d.querySelectorAll('[data-payline]').forEach(function (e) { e.textContent = full ? '$1,500 today, in one payment.' : '$1,500, or 2 payments of $850.' });
    });
  });

  /* ---- the math: digits only while typing, commas when you leave the field (Winnow 3) */
  var goal = d.getElementById('goal');
  if (goal) {
    goal.addEventListener('input', function () { var v = goal.value.replace(/[^0-9]/g, '').slice(0, 7); if (v !== goal.value.replace(/,/g, '')) { goal.value = v; goal.dispatchEvent(new Event('input')) } });
    goal.addEventListener('blur', function () { var n = parseInt(goal.value.replace(/[^0-9]/g, ''), 10); goal.value = n ? n.toLocaleString('en-US') : '' });
    goal.addEventListener('focus', function () { goal.value = goal.value.replace(/,/g, '') });
  }

  /* ---- every New York time also in the visitor's own city (Winnow J8): "11:59 pm New York (Fri 12:59 pm in Manila)" */
  try {
    var tz = Intl.DateTimeFormat().resolvedOptions().timeZone, city = tz ? tz.split('/').pop().replace(/_/g, ' ') : '';
    var fmt = function (ms, z) { return new Date(ms).toLocaleString('en-US', { weekday: 'short', hour: 'numeric', minute: '2-digit', timeZone: z }).replace(' AM', ' am').replace(' PM', ' pm') };
    var NYT = { '11:59 pm New York': L.CLOSES || Date.UTC(2026, 11, 25, 4, 59), '12:55 pm New York': L.OPENS || Date.UTC(2026, 11, 9, 17, 55), '12:00 pm New York': Date.UTC(2026, 11, 8, 17, 0) };
    if (tz && fmt(NYT['11:59 pm New York'], tz) !== fmt(NYT['11:59 pm New York'], 'America/New_York')) {
      var walk = d.createTreeWalker(d.body, NodeFilter.SHOW_TEXT, { acceptNode: function (n) { var p = n.parentElement; return p && !p.closest('script,style,[data-local-close],.lcd,.hx,title,.ev-stamp,[data-ev-stamp]') && /\d:\d\d [ap]m New York/i.test(n.nodeValue) ? 1 : 2 } }), nodes = [];
      while (walk.nextNode()) nodes.push(walk.currentNode);
      nodes.forEach(function (n) {
        n.nodeValue = n.nodeValue.replace(/(\d{1,2}:\d\d [ap]m) New York/gi, function (m, t) {
          var ms = NYT[t.toLowerCase() + ' New York']; if (!ms) return m;
          var loc = fmt(ms, tz); if (t.toLowerCase() === '12:00 pm') loc = loc.replace(/^\w+ /, '') + ' each day';
          return m + ' (' + loc + ' in ' + city + ')';
        });
      });
    }
  } catch (e) {}

  /* ---- doors close: the pencil circle draws itself on the 24th when the calendar is seen; the phone ticket steps aside
     while the closing button is on screen (Winnow 27) */
  var nov = d.querySelector('.fin .nov'), finBtn = d.querySelector('.fin .btn'), mbar = d.querySelector('.mbar');
  if ('IntersectionObserver' in window) {
    if (nov) new IntersectionObserver(function (es, o) { if (es[0].isIntersecting) { nov.classList.add('nov-seen'); o.disconnect() } }, { threshold: .5 }).observe(nov);
    if (finBtn && mbar) new IntersectionObserver(function (es) { mbar.classList.toggle('fin-on', es[0].isIntersecting) }).observe(finBtn);
  } else if (nov) nov.classList.add('nov-seen');
})();
