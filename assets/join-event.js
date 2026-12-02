/* Ana Calin, /join (the offer short): the header's ticking time and the live event layer (Sean, Dec 2: "make the sales
   page more connected to the 3-day event, with more urgency ... like live selling"; "tiny design details that, when you
   put them together, they would be in your subconscious: 'Oh, this is live. This is not an offer you get every day.'").
   A copy of /program's (assets/lab8.js: the countdown, the event clock), kept in /join's own file so the two pages can't
   break each other. Runs after assets/offer-lab.js (window.OFFER_TIMES: when doors open and close). Styles: the end of
   assets/join-lab.css. ?now=2026-12-09T18:10:00Z tests a moment (and keeps ticking from it).
   Every word below is a fact already on the pages: the dates, the times, the price, the guarantee, the calls, the coach. */
(function () {
  var d = document, html = d.documentElement, reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var TT = window.OFFER_TIMES || {}, qs = new URLSearchParams(location.search), Q = qs.get('now') ? Date.parse(qs.get('now')) : NaN, T0 = Date.now();
  function now() { return isNaN(Q) ? Date.now() : Q + (Date.now() - T0) }
  function q(s) { return d.querySelectorAll(s) }
  function set(s, t) { q(s).forEach(function (e) { if (e.textContent !== t) e.textContent = t }) }
  /* a date, a time or an amount never splits across two lines (the build wraps the page's own; these are the live ones) */
  var MON = '(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*', DAY = '(?:(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*,? )?' + MON + ' \\d{1,2}\\b(?:, \\d{4})?';
  var NW = new RegExp(DAY + '(?: to (?:' + DAY + '|\\d{1,2}\\b))?|\\b\\d{1,2} to \\d{1,2}\\b|\\b\\d{1,2}(?::\\d{2})?\\s?(?:am|pm)\\b(?: New York)?|\\$\\d(?:[\\d,.]*\\d)?(?: today| each)?|Day \\d', 'g');
  function nw(t) { return t.replace(/[&<>]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c] }).replace(NW, function (m) { return '<no-br>' + m + '</no-br>' }) }
  function put(s, t) { var h = nw(t); q(s).forEach(function (e) { if (e.innerHTML !== h) e.innerHTML = h }) }

  /* The Exit Plan: Tue Dec 8 to Thu Dec 10, 12:00 pm New York (17:00 UTC), about 90 minutes a day. Doors open live on
     Day 2 (Wed Dec 9, about 12:55 pm New York) and close Thu Dec 24, 11:59 pm New York. */
  var U = function (m, dd, h, mi) { return Date.UTC(2026, m, dd, h, mi || 0) };
  var D1 = U(11, 8, 17), D2 = U(11, 9, 17), D3 = U(11, 10, 17), LEN = 90 * 6e4;
  var OPEN = TT.OPENS || U(11, 9, 17, 55), LAST = TT.LAST_DAY || U(11, 24, 5), CLOSE = TT.CLOSES || U(11, 25, 4, 59);
  function phaseAt(t) {
    return t < D1 ? ['pre', 0] : t < D1 + LEN ? ['live1', 1] : t < D2 ? ['d1', 1.5] : t < OPEN ? ['live2pre', 2] : t < D2 + LEN ? ['live2', 2]
      : t < D3 ? ['d2', 2.5] : t < D3 + LEN ? ['live3', 3] : t < LAST ? ['post', 3.5] : t < CLOSE ? ['last', 4] : ['closed', 5];
  }
  /* one line per moment: the note's kicker, the ticker's first line, the ticker's label */
  var TX = {
    pre:      ['Doors open live on Day 2 of The Exit Plan, Wed Dec 9.', 'The Exit Plan · free and live · Dec 8 to 10 · 12:00 pm New York', 'Starts Tue Dec 8'],
    live1:    ['Live right now: Day 1. Doors open live on Day 2.', 'Live · Day 1 · Your people', 'Live now · Day 1'],
    d1:       ['Day 1 is done. Doors open live tomorrow, on Day 2.', '12:00 pm New York · doors open live on Day 2', 'Day 2 tomorrow'],
    live2pre: ['Live right now: Day 2. Doors open in a few minutes.', 'Live · Day 2 · What to sell', 'Live now · Day 2'],
    live2:    ['Doors just opened, live on Day 2.', 'Live · Day 2 · Doors are open', 'Live now · Doors open'],
    d2:       ['You heard me make this offer live, on Day 2.', 'As offered live on Day 2 · 12:00 pm New York', 'Day 3 tomorrow'],
    live3:    ['Live right now: Day 3. Bring your questions.', 'Live · Day 3 · From first sale to steady income', 'Live now · Day 3'],
    post:     ['The workshop is over. The Lab isn’t.', 'As offered live on Day 2 · Doors close Thu Dec 24', 'Doors open'],
    last:     ['Last day. Doors close tonight, 11:59\u00a0pm New York.', 'Doors close tonight · 11:59 pm New York', 'Last day'],
    closed:   ['Doors are closed. Thank you for being there.', 'Doors closed · Thu Dec 24', 'Closed']
  };

  /* ---- the tab: a red dot and LIVE while she's live, the time left on the doors */
  var base = d.title;
  function left(ms) { var dd = Math.floor(ms / 864e5), hh = Math.floor(ms / 36e5) % 24, mm = Math.floor(ms / 6e4) % 60; return dd > 0 ? dd + 'd ' + hh + 'h' : hh > 0 ? hh + 'h ' + mm + 'm' : mm + 'm' }
  function tab(t, ph, live) {
    var s = ph === 'closed' ? 'Doors closed · ' + base
      : (live ? '● LIVE · ' : '') + (ph === 'last' ? 'Last day · ' + left(CLOSE - t) + ' left · ' : t < OPEN ? 'Doors open in ' + left(OPEN - t) + ' · ' : 'Doors close in ' + left(CLOSE - t) + ' · ') + base;
    if (d.title !== s) d.title = s;
  }
  /* the favicon gets a small red dot while she's live */
  var icons = [].map.call(q('link[rel~=icon]'), function (l) { return [l, l.href] }), dotUrl = '';
  function favicon(live) {
    if (!live) { icons.forEach(function (x) { if (x[0].href !== x[1]) x[0].href = x[1] }); return }
    function put() { icons.forEach(function (x) { x[0].href = dotUrl }) }
    if (dotUrl) return put();
    try {
      var c = d.createElement('canvas'), im = new Image(); c.width = c.height = 64;
      im.onload = function () { var x = c.getContext('2d'); x.drawImage(im, 0, 0, 64, 64); x.fillStyle = '#E3242B'; x.beginPath(); x.arc(50, 14, 12, 0, 7); x.fill(); x.strokeStyle = '#fff'; x.lineWidth = 3; x.stroke(); dotUrl = c.toDataURL(); put() };
      im.src = '../img/fav/favicon-192.png';
    } catch (e) {}
  }
  /* the closing time in their own city, under the name (New York needs no translation) */
  var tz = ''; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || '' } catch (e) {}
  var city = tz ? tz.split('/').pop().replace(/_/g, ' ') : '';
  function wk(ms, z) { return new Date(ms).toLocaleString('en-US', { weekday: 'short', hour: 'numeric', minute: '2-digit', timeZone: z }).replace(' AM', ' am').replace(' PM', ' pm') }
  var AWAY = !!tz && wk(CLOSE, tz) !== wk(CLOSE, 'America/New_York');   /* the visitor's clock differs from New York's */
  function local(t) { return new Date(t).toLocaleString('en-US', { weekday: 'short', month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit', timeZone: tz }).replace(' AM', ' am').replace(' PM', ' pm') }

  /* ---- the event clock: everything that follows the real schedule, redrawn only when the moment changes */
  var cur = '';
  function render() {
    var t = now(), p = phaseAt(t), ph = p[0], k = p[1], live = /^live/.test(ph), day = ph === 'live1' ? 1 : ph === 'live3' ? 3 : 2, T = TX[ph];
    tab(t, ph, live);
    if (ph === cur) return; cur = ph;
    html.dataset.ev = ph; html.classList.toggle('ev-live', live);
    q('[data-ev-kick]').forEach(function (e) { var h = '<span>' + nw(T[0]) + '</span>'; if (e.innerHTML !== h) e.innerHTML = h });   /* one span: the kicker is a flex row, so loose pieces became columns (Winnow 5) */ put('[data-ev-tkline]', live ? '' : T[1]); set('[data-ev-tkk]', T[2]);
    /* the header: the red pill only while she's live; the thin line fills through the three days */
    q('[data-ev-air]').forEach(function (e) { e.hidden = !live });
    put('[data-ev-airtxt]', 'Live now · Day ' + day);
    q('[data-ev-fill]').forEach(function (e) { e.style.width = (Math.max(0, Math.min(3, k - .5)) / 3 * 100).toFixed(1) + '%' });
    q('[data-ev-shut]').forEach(function (e) { e.hidden = ph !== 'closed' });
    q('.lcd,.pb-cd').forEach(function (e) { e.hidden = ph === 'closed' });
    /* the phone bar's small line */
    q('[data-pb-note]').forEach(function (e) {
      e.classList.toggle('ev-pblive', live || ph === 'last');
      e.innerHTML = live ? '<span>Live now · <no-br>Day ' + day + '</no-br></span>'
        : ph === 'last' ? '<span>Last day</span><span class="pb-x"> · doors close tonight</span>'
        : ph === 'closed' ? '<span>Doors closed <no-br>Thu Dec 24</no-br></span>'
        : '<span>The Exit Lab</span><span class="pb-x"> · with Ana Calin</span>';
    });
    /* the order card's stamp: when the doors opened, live (or will, or closed) */
    var st = t < OPEN ? ['Doors open live · Wed Dec 9', ', about 12:55 pm New York'] : ph === 'closed' ? ['Doors closed · Thu Dec 24', ', 11:59 pm New York'] : ['Doors opened live · Wed Dec 9', ', 12:55 pm New York'];
    q('[data-ev-stamp]').forEach(function (e) { e.firstChild.innerHTML = nw(st[0]); e.lastChild.innerHTML = nw(st[1]); e.classList.toggle('shut', ph === 'closed'); e.classList.toggle('soon', t < OPEN) });
    /* the brand line: no price once doors are closed */
    q('[data-ev-price]').forEach(function (e) { if (ph === 'closed') e.innerHTML = nw('doors closed Thu Dec 24') });
    /* the note's byline: before the offer is made live it is a note for the workshop, not after it */
    put('[data-ev-by]', t < OPEN ? 'A note from Ana, for The Exit Plan' : 'A note from Ana, after the workshop');
    /* once doors close, the lines that said "doors close" say they closed */
    q('[data-closed]').forEach(function (e) { if (!e.dataset.open) e.dataset.open = e.innerHTML; var h = ph === 'closed' ? nw(e.dataset.closed) : e.dataset.open; if (e.innerHTML !== h) { e.innerHTML = h; localize(e) } });
    closeline(t, ph, live, day);
    q('[data-ev-kick]').forEach(localize);
    /* the time, labelled for what it counts down to */
    set('[data-cd-label]', t < OPEN ? 'Doors open in' : 'Doors close in');
    q('.lcd[role=timer]').forEach(function (e) { e.setAttribute('aria-label', t < OPEN ? 'Time until doors open' : 'Time until doors close') });
    if (tz && !/New_York|Detroit|Toronto/.test(tz)) put('[data-local-close]', ph === 'closed' ? 'with Ana Calin · Jan 5 to Feb 1' : t < OPEN ? 'Doors open ' + local(OPEN) + ' in ' + city : 'Doors close ' + local(CLOSE) + ' in ' + city);
    favicon(live);
  }

  /* ---- the line under the closing button follows the event (it ticks with the clock below) */
  function closeline(t, ph, live, day) {
    var s = ph === 'closed' ? '' : live ? 'Live now · Day ' + day + ' of The Exit Plan'
      : t < OPEN ? 'Doors open live on Day 2, Wed Dec 9'
      : ph === 'last' ? 'Last day · doors close tonight, 11:59 pm New York'
      : 'Doors close in ' + left(CLOSE - t) + ' · Thu Dec 24, 11:59 pm New York';
    q('[data-ev-closeline]').forEach(function (e) { if (e.dataset.s === s) return; e.dataset.s = s; e.innerHTML = s ? '<span>' + nw(s) + '</span>' : ''; localize(e) });   /* one span: the line is a flex row */
  }

  /* ---- every New York time also in the visitor's own city (/program's walker, Winnow J8): "11:59 pm New York
     (Fri 12:59 pm in Manila)". Not in the header, the time, the stamp or the ticker, which already speak for themselves. */
  var NYT = { '11:59 pm': CLOSE, '12:55 pm': OPEN, '12:00 pm': D1 }, TIME = /(\d{1,2}:\d\d)[ \u00a0]([ap]m) New York/gi;
  function localize(root) {
    if (!AWAY || !root) return;
    var walk = d.createTreeWalker(root, NodeFilter.SHOW_TEXT, { acceptNode: function (n) {
      var p = n.parentElement; TIME.lastIndex = 0;
      return p && !p.closest('script,style,title,svg,.hx,.lcd,[data-local-close],.ev-stamp,[data-ev-stamp],.ev-tick,.loc') && TIME.test(n.nodeValue) ? 1 : 2 } }), nodes = [];
    while (walk.nextNode()) nodes.push(walk.currentNode);
    nodes.forEach(function (n) {
      var m, hits = []; TIME.lastIndex = 0;
      while ((m = TIME.exec(n.nodeValue))) hits.push([m.index + m[0].length, (m[1] + ' ' + m[2]).toLowerCase()]);
      for (var i = hits.length - 1; i >= 0; i--) {
        var ms = NYT[hits[i][1]]; if (!ms) continue;
        var loc = wk(ms, tz); if (hits[i][1] === '12:00 pm') loc = loc.replace(/^\w+ /, '') + ' each day';
        var span = d.createElement('span'); span.className = 'loc'; span.innerHTML = ' (<no-br>' + loc + '</no-br> in ' + city + ')';
        var host = n.parentElement, isLoc = function (x) { return x && x.nodeType === 1 && x.classList.contains('loc') };
        if (host.tagName === 'NO-BR' && hits.length === 1 && host.textContent === n.nodeValue) { if (!isLoc(host.nextSibling)) host.parentNode.insertBefore(span, host.nextSibling) }
        else if (!(hits[i][0] === n.nodeValue.length && isLoc(n.nextSibling))) { var rest = n.splitText(hits[i][0]); rest.parentNode.insertBefore(span, rest) }
      }
    });
  }

  /* ---- the time until doors open (before Day 2) or close (Thu Dec 24, 11:59 pm New York), ticking */
  var els = {};
  ['d', 'h', 'm', 's'].forEach(function (k) { els[k] = q('[data-cd="' + k + '"]') });
  function pad(n) { return (n < 10 ? '0' : '') + n }
  function tick() {
    render();
    var t = now(); if (t >= CLOSE) return;
    var ms = Math.max(0, (t < OPEN ? OPEN : CLOSE) - t), v = { d: String(Math.floor(ms / 864e5)), h: pad(Math.floor(ms / 36e5) % 24), m: pad(Math.floor(ms / 6e4) % 60), s: pad(Math.floor(ms / 1e3) % 60) };
    Object.keys(v).forEach(function (k) { els[k].forEach(function (e) { if (e.textContent !== v[k]) { e.textContent = v[k]; if (!reduce) { e.classList.remove('flip'); void e.offsetWidth; e.classList.add('flip') } } }) });
    var lastDay = t >= OPEN && ms < 864e5;   /* the last 24 hours: the plate turns red */
    q('.lcd,.pb-cd').forEach(function (e) { e.classList.toggle('last', lastDay) });
    set('[data-pb-cd]', ms >= 864e5 ? v.d + 'd ' + v.h + 'h' : (+v.h) + 'h ' + v.m + 'm');
    var p = phaseAt(t); closeline(t, p[0], /^live/.test(p[0]), p[0] === 'live1' ? 1 : p[0] === 'live3' ? 3 : 2);
  }
  tick(); setInterval(tick, 1000);
  localize(d.body);

  /* ---- the header slims once you scroll */
  var hx = d.getElementById('hx'), slim = false, queued = false;
  function upd() {
    queued = false; var y = scrollY;
    if (!slim && y > 160) { slim = true; hx.classList.add('min') } else if (slim && y < 90) { slim = false; hx.classList.remove('min') }
  }
  if (hx) { addEventListener('scroll', function () { if (!queued) { queued = true; requestAnimationFrame(upd) } }, { passive: true }); upd() }

  /* ---- her signature writes itself the first time it's well in view (/program's pen, assets/lab8.js): the mask's strokes
     draw in order, a wet nib leads, the ink dries from wet to its colour */
  if (!reduce && 'IntersectionObserver' in window) q('svg.sig').forEach(function (svg) {
    var ps = [].slice.call(svg.querySelectorAll('.sp')), nib = svg.querySelector('.nib'), lens = ps.map(function (p) { return p.getTotalLength() });
    if (!ps.length) return;
    ps.forEach(function (p, i) { p.style.strokeDasharray = (lens[i] + 2) + ' ' + (lens[i] + 2); p.style.strokeDashoffset = lens[i] + 2 });
    svg.classList.add('wet');
    var T = 1150, tot = lens.reduce(function (a, b) { return a + b }, 0), segs = [], t = 0;
    lens.forEach(function (l, i) { var du = Math.max(45, T * l / tot); segs.push({ i: i, s: t, d: du }); t += du + (l < 40 ? 8 : 28) }); var end = t;
    function ease(x) { return x < .5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2 }
    function frame(t0) { return function (n) { var e = n - t0;
      segs.forEach(function (g) { var k = Math.min(1, Math.max(0, (e - g.s) / g.d)), l = lens[g.i], v = ease(k); ps[g.i].style.strokeDashoffset = (l + 2) * (1 - v);
        if (nib && k > 0 && k < 1) { var pt = ps[g.i].getPointAtLength(l * v); nib.setAttribute('cx', pt.x); nib.setAttribute('cy', pt.y); nib.setAttribute('opacity', '1') } });
      if (e < end) requestAnimationFrame(frame(t0)); else { if (nib) nib.setAttribute('opacity', '0'); setTimeout(function () { svg.classList.remove('wet') }, 150) } } }
    var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { io.disconnect(); setTimeout(function () { requestAnimationFrame(function (n) { frame(n)(n) }) }, 250) } }, { threshold: .6 });
    io.observe(svg);
  });

  /* ---- the example screens: no word under 12 px on a laptop or 11 px on a phone. The scenes scale with their frame, so
     a few small labels (times, captions) are lifted to the floor; everything else keeps its size. */
  function floor() {
    var min = innerWidth <= 760 ? 11 : 12;
    q('.wr-s .u-sc,.coach-s .u-sc').forEach(function (sc) {
      sc.querySelectorAll('[data-fl]').forEach(function (e) { e.style.fontSize = ''; e.removeAttribute('data-fl') });
      sc.querySelectorAll('*').forEach(function (e) {
        if (e.closest('svg')) return;
        var own = e.hasAttribute('data-type') || e.hasAttribute('data-count');
        for (var n = e.firstChild; n && !own; n = n.nextSibling) if (n.nodeType === 3 && n.nodeValue.trim()) own = true;
        if (!own) return;
        var fs = parseFloat(getComputedStyle(e).fontSize);
        if (fs && fs < min + .4) { e.style.fontSize = (min + .4) + 'px'; e.setAttribute('data-fl', '') }   /* a hair over the floor: some frames sit at a 0.98 scale */
      });
    });
  }
  var ft = 0; floor(); addEventListener('resize', function () { clearTimeout(ft); ft = setTimeout(floor, 150) });
  if (d.fonts) d.fonts.ready.then(floor);

  /* ---- the ticker stops under the pointer (CSS); a tap stops it too, for a thumb */
  q('.ev-tick').forEach(function (e) { e.addEventListener('click', function () { e.classList.toggle('paused') }) });
})();
