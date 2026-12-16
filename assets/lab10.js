/* /exit-lab/ (Dec 16): the time until enrollment closes, the reader's own close time, and the proof viewer.
   The checkout links are set by assets/exitlab.js ([data-join]); the close time is LAB.CLOSES there. */
(function () {
  var d = document, L = window.LAB || {}, CLOSES = L.CLOSES || Date.UTC(2026, 11, 25, 4, 59);
  var qs = new URLSearchParams(location.search);
  var now = function () { return qs.get('now') ? Date.parse(qs.get('now')) + (Date.now() - t0) : Date.now() }, t0 = Date.now();
  var two = function (n) { return (n < 10 ? '0' : '') + n };
  var els = {}; ['d', 'h', 'm'].forEach(function (k) { els[k] = d.querySelectorAll('[data-cd="' + k + '"]') });
  function tick() {
    var left = Math.max(0, CLOSES - now());
    if (!left) { d.querySelectorAll('.xl-cd,.xl-dl').forEach(function (e) { e.hidden = true }); return }
    var m = Math.floor(left / 6e4), v = { d: Math.floor(m / 1440), h: two(Math.floor(m / 60) % 24), m: two(m % 60) };
    ['d', 'h', 'm'].forEach(function (k) { els[k].forEach(function (e) { e.textContent = v[k] }) });
    setTimeout(tick, 1000 * (60 - new Date().getSeconds()) || 1000);
  }
  tick();

  /* "11:59 pm New York" in the reader's own time, when they're not in New York */
  try {
    var tz = Intl.DateTimeFormat().resolvedOptions().timeZone;
    if (tz && tz !== 'America/New_York') {
      var t = new Date(CLOSES).toLocaleString('en-US', { weekday: 'short', month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit', timeZone: tz });
      d.querySelectorAll('[data-local-close]').forEach(function (e) { e.textContent = '(' + t + ' where you are)' });
    }
  } catch (e) {}

  /* proof: tap a screenshot to read it big; Esc, a tap or the button closes it */
  var lb = d.querySelector('.xl-lb'), big = lb && lb.querySelector('img'), back = null;
  function close() { lb.hidden = true; big.removeAttribute('src'); if (back) back.focus() }
  d.querySelectorAll('.pf').forEach(function (b) {
    b.addEventListener('click', function () {
      var im = b.querySelector('img'); back = b;
      big.src = im.currentSrc || im.src; big.alt = im.alt; lb.hidden = false; lb.querySelector('button').focus();
    });
  });
  if (lb) {
    lb.addEventListener('click', close);
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !lb.hidden) close() });
  }
})();
