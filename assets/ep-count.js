/* The Exit Lab page counter (Thea, Dec 10), on /join/ and /program/: one "view" when the page opens, one "click" when
   someone heads to the checkout (a [data-join] button while the doors are open). No cookies, nothing saved in the
   browser, no names or emails: only the page, the event, the button and where they came from (utm_source, or the
   site they came from). Sent to /api/ep-hit/, which counts it (see api/ep-hit.js). Read the numbers at /lab-stats/. */
(function () {
  if (navigator.webdriver) return;
  var page = location.pathname.replace(/\/?$/, '/'), q = new URLSearchParams(location.search);
  var src = q.get('utm_source') || '';
  if (!src && document.referrer) try { var h = new URL(document.referrer).hostname.replace(/^www\./, ''); if (h !== location.hostname) src = h } catch (e) {}
  var med = q.get('utm_medium') || '';
  function send(ev, cta) {
    var body = JSON.stringify({ e: ev, p: page, s: src.slice(0, 60), m: med.slice(0, 40), c: cta || '' });
    try { if (navigator.sendBeacon && navigator.sendBeacon('/api/ep-hit/', new Blob([body], { type: 'text/plain' }))) return } catch (e) {}
    try { fetch('/api/ep-hit/', { method: 'POST', body: body, keepalive: true, headers: { 'Content-Type': 'text/plain' } }) } catch (e) {}
  }
  function view() { send('view') }
  if (document.prerendering) document.addEventListener('prerenderingchange', view, { once: true }); else view();
  var last = 0;
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest && e.target.closest('[data-join]');
    if (!a || !/thrivecart\.com|buy\.stripe\.com/.test(a.href || '')) return;   // only a real checkout link (doors open)
    var now = Date.now(); if (now - last < 1500) return; last = now;
    send('click', a.getAttribute('data-cta') || '');
  }, true);
})();
