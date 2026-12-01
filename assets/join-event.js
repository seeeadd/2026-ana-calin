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
    d1:       ['Day 1 is done. Doors open live tomorrow, on Day 2.', 'Tomorrow · Day 2 · 12:00 pm New York · doors open live', 'Day 2 tomorrow'],
    live2pre: ['Live right now: Day 2. Doors open in a few minutes.', 'Live · Day 2 · What to sell', 'Live now · Day 2'],
    live2:    ['Doors just opened, live on Day 2.', 'Live · Day 2 · Doors are open', 'Live now · Doors open'],
    d2:       ['You heard me make this offer live, on Day 2.', 'As offered live on Day 2 · Day 3 tomorrow, 12:00 pm New York', 'Day 3 tomorrow'],
    live3:    ['Live right now: Day 3. Bring your questions.', 'Live · Day 3 · From first sale to steady income', 'Live now · Day 3'],
    post:     ['The workshop is over. The Lab isn’t.', 'As offered live on Day 2 · Doors close Thu Dec 24', 'Doors open'],
    last:     ['Last day. Doors close tonight, 11:59\u00a0pm New York.', 'Last day · Doors close tonight · 11:59 pm New York', 'Last day'],
    closed:   ['Doors are closed. Thank you for being there.', 'Doors closed Thu Dec 24, 11:59 pm New York. Thank you for being there.', 'Closed']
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
  function local(t) { return new Date(t).toLocaleString('en-US', { weekday: 'short', month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit', timeZone: tz }).replace(' AM', ' am').replace(' PM', ' pm') }

  /* ---- the event clock: everything that follows the real schedule, redrawn only when the moment changes */
  var cur = '';
  function render() {
    var t = now(), p = phaseAt(t), ph = p[0], k = p[1], live = /^live/.test(ph), day = ph === 'live1' ? 1 : ph === 'live3' ? 3 : 2, T = TX[ph];
    tab(t, ph, live);
    if (ph === cur) return; cur = ph;
    html.dataset.ev = ph; html.classList.toggle('ev-live', live);
    set('[data-ev-kick]', T[0]); set('[data-ev-tkline]', T[1]); set('[data-ev-tkk]', T[2]);
    /* the header: the red pill only while she's live; the thin line fills through the three days */
    q('[data-ev-air]').forEach(function (e) { e.hidden = !live });
    set('[data-ev-airtxt]', 'Live now · Day ' + day);
    q('[data-ev-fill]').forEach(function (e) { e.style.width = (Math.max(0, Math.min(3, k - .5)) / 3 * 100).toFixed(1) + '%' });
    q('[data-ev-shut]').forEach(function (e) { e.hidden = ph !== 'closed' });
    q('.lcd,.pb-cd').forEach(function (e) { e.hidden = ph === 'closed' });
    /* the phone bar's small line */
    q('[data-pb-note]').forEach(function (e) {
      e.classList.toggle('ev-pblive', live || ph === 'last');
      e.innerHTML = live ? '<span>Live now · Day ' + day + '</span>'
        : ph === 'last' ? '<span>Last day</span><span class="pb-x"> · doors close tonight</span>'
        : ph === 'closed' ? '<span>Doors closed Thu Dec 24</span>'
        : '<span>The Exit Lab</span><span class="pb-x"> · with Ana Calin</span>';
    });
    /* the order card's stamp: when the doors opened, live (or will, or closed) */
    var st = t < OPEN ? ['Doors open live · Wed Dec 9', ', about 12:55 pm New York'] : ph === 'closed' ? ['Doors closed · Thu Dec 24', ', 11:59 pm New York'] : ['Doors opened live · Wed Dec 9', ', 12:55 pm New York'];
    q('[data-ev-stamp]').forEach(function (e) { e.firstChild.textContent = st[0]; e.lastChild.textContent = st[1]; e.classList.toggle('shut', ph === 'closed') });
    /* the brand line: no price once doors are closed */
    q('[data-ev-price]').forEach(function (e) { if (!e.dataset.v) e.dataset.v = e.textContent; e.textContent = ph === 'closed' ? 'doors closed Thu Dec 24' : e.dataset.v });
    /* the time, labelled for what it counts down to */
    set('[data-cd-label]', t < OPEN ? 'Doors open in' : 'Doors close in');
    q('.lcd[role=timer]').forEach(function (e) { e.setAttribute('aria-label', t < OPEN ? 'Time until doors open' : 'Time until doors close') });
    if (tz && !/New_York|Detroit|Toronto/.test(tz)) set('[data-local-close]', ph === 'closed' ? 'with Ana Calin · Jan 5 to Feb 1' : t < OPEN ? 'Doors open ' + local(OPEN) + ', your time' : 'Doors close ' + local(CLOSE) + ', your time');
    favicon(live);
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
  }
  tick(); setInterval(tick, 1000);

  /* ---- the header slims once you scroll */
  var hx = d.getElementById('hx'), slim = false, queued = false;
  function upd() {
    queued = false; var y = scrollY;
    if (!slim && y > 160) { slim = true; hx.classList.add('min') } else if (slim && y < 90) { slim = false; hx.classList.remove('min') }
  }
  if (hx) { addEventListener('scroll', function () { if (!queued) { queued = true; requestAnimationFrame(upd) } }, { passive: true }); upd() }

  /* ---- the ticker stops under the pointer (CSS); a tap stops it too, for a thumb */
  q('.ev-tick').forEach(function (e) { e.addEventListener('click', function () { e.classList.toggle('paused') }) });
})();
