/* The Exit Lab page counter (Thea, Dec 10), on /join/, /program/ and /exit-lab/ (Dec 16) (and the replay pages, views only): one "view" when
   the page opens, one "click" when someone heads to the checkout (a [data-join] button while the doors are open). No
   cookies, nothing saved in the browser, no names or emails: only the page, the event, the button and where they came
   from (utm_source, or the site they came from). Sent to /api/ep-hit/, which counts it (see api/ep-hit.js). Read the
   numbers at /lab-stats/.
   Dec 10, later: on the Exit Lab pages it also notes which sections came into view and how many seconds each sat in the
   middle of the screen while the person was scrolling or tapping (nothing after 45 seconds idle), sent as one "read"
   when the page is hidden, left or sent to checkout. A click also says which section the button is in and which price
   option was showing. utm_content (or utm_campaign) of the incoming link is sent as the tag, to tell emails apart. */
(function () {
  if (navigator.webdriver) return;
  var page = location.pathname.replace(/\/?$/, '/');
  if (!/^\/(join|program|exit-lab|replays(\/day-[123])?|replay-[123]-free)\/$/.test(page)) return;   // the pages counted (api/ep-hit.js)
  var q = new URLSearchParams(location.search);
  var src = q.get('utm_source') || '';
  if (!src && document.referrer) try { var h = new URL(document.referrer).hostname.replace(/^www\./, ''); if (h !== location.hostname) src = h } catch (e) {}
  var med = q.get('utm_medium') || '', tag = q.get('utm_content') || q.get('utm_campaign') || '';
  var lab = page === '/join/' || page === '/program/' || page === '/exit-lab/';
  function send(o) {
    o.p = page; o.s = src.slice(0, 60); o.m = med.slice(0, 40); o.g = tag.slice(0, 60);
    var body = JSON.stringify(o);
    try { if (navigator.sendBeacon && navigator.sendBeacon('/api/ep-hit/', new Blob([body], { type: 'text/plain' }))) return } catch (e) {}
    try { fetch('/api/ep-hit/', { method: 'POST', body: body, keepalive: true, headers: { 'Content-Type': 'text/plain' } }) } catch (e) {}
  }
  function view() { send({ e: 'view' }) }
  if (document.prerendering) document.addEventListener('prerenderingchange', view, { once: true }); else view();
  if (!lab) return;

  /* the sections: top-level <section>s, named by id, else their first class ("inside", "inside-2" for a repeat) */
  var secs = [].slice.call(document.querySelectorAll('section')).filter(function (s) { return !(s.parentElement && s.parentElement.closest('section')) });
  var used = {};
  secs.forEach(function (s) {
    var n = String(s.id || (s.getAttribute('class') || '').trim().split(/\s+/)[0] || 'section').toLowerCase().replace(/[^a-z0-9-]/g, '').slice(0, 20) || 'section';
    used[n] = (used[n] || 0) + 1; s.setAttribute('data-ep', used[n] > 1 ? n + '-' + used[n] : n);
  });
  var seen = {}, fresh = [], secsIn = {}, active = Date.now();
  function poke() { active = Date.now() }
  ['scroll', 'touchstart', 'mousemove', 'keydown', 'wheel'].forEach(function (e) { addEventListener(e, poke, { passive: true }) });
  function look() {   /* marks what has come into view; answers the section across the middle of the screen */
    var h = innerHeight, cur = '';
    secs.forEach(function (s) {
      var r = s.getBoundingClientRect(), n = s.getAttribute('data-ep');
      if (r.height < 2) return;
      if (!seen[n] && ((r.top < h * 0.6 && r.bottom > h * 0.1) || (r.top >= 0 && r.bottom <= h))) { seen[n] = 1; fresh.push(n) }
      if (r.top <= h / 2 && r.bottom > h / 2) cur = n;
    });
    return cur;
  }
  var tick = 0;
  addEventListener('scroll', function () { if (!tick) tick = setTimeout(function () { tick = 0; look() }, 200) }, { passive: true });
  setTimeout(look, 600);
  setInterval(function () {
    if (document.visibilityState !== 'visible' || Date.now() - active > 45000) return;
    var c = look(); if (c) secsIn[c] = (secsIn[c] || 0) + 1;
  }, 1000);
  function flush() {
    look();
    if (!fresh.length && !Object.keys(secsIn).length) return;
    send({ e: 'read', r: fresh, t: secsIn }); fresh = []; secsIn = {};
  }
  document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'hidden') flush() });
  addEventListener('pagehide', flush);

  var last = 0;
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest && e.target.closest('[data-join]');
    if (!a || !/thrivecart\.com|buy\.stripe\.com/.test(a.href || '')) return;   // only a real checkout link (doors open)
    var now = Date.now(); if (now - last < 1500) return; last = now;
    var tx = a.textContent || '', pl = a.getAttribute('data-setplan') || (/\$850/.test(tx) ? 'plan' : /\$1,500/.test(tx) ? 'full' : '');
    if (!pl) { var on = document.querySelector('.tg button[aria-pressed="true"],.tiers button[aria-pressed="true"]'); pl = on ? on.getAttribute('data-plan') || '' : '' }
    var box = a.closest('section'); while (box && box.parentElement && box.parentElement.closest('section')) box = box.parentElement.closest('section');
    send({ e: 'click', c: a.getAttribute('data-cta') || '', in: box ? box.getAttribute('data-ep') || '' : '', pl: pl });
    flush();
  }, true);
})();
