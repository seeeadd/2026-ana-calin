/* /exit-lab/ v3 (Dec 16): the time until enrollment closes (header plate, hero line, phone bar, the big boxes), the
   reader's own close time, the header slimming and the phone bar (as on /program/), and the proof viewer.
   Checkout links: assets/exitlab.js ([data-join]); the close time is LAB.CLOSES there. */
(function () {
  var d = document, L = window.LAB || {}, CLOSES = L.CLOSES || Date.UTC(2026, 11, 25, 4, 59);
  var qs = new URLSearchParams(location.search), t0 = Date.now();
  var now = function () { return qs.get('now') ? Date.parse(qs.get('now')) + (Date.now() - t0) : Date.now() };
  var pad = function (n) { return (n < 10 ? '0' : '') + n };
  var els = {}; ['d', 'h', 'm', 's'].forEach(function (k) { els[k] = d.querySelectorAll('[data-cd="' + k + '"]') });

  /* ---- the countdown, every second */
  function tick() {
    var t = Math.max(0, CLOSES - now());
    if (!t) { d.querySelectorAll('.lcd,.pb-cd,.xr-cd,.xr-big').forEach(function (e) { e.hidden = true }); return false }
    var v = { d: String(Math.floor(t / 864e5)), h: pad(Math.floor(t / 36e5) % 24), m: pad(Math.floor(t / 6e4) % 60), s: pad(Math.floor(t / 1e3) % 60) };
    Object.keys(v).forEach(function (k) { els[k].forEach(function (e) { if (e.textContent !== v[k]) e.textContent = v[k] }) });
    return true;
  }
  if (tick()) { var iv = setInterval(function () { if (!tick()) clearInterval(iv) }, 1000) }
  if (CLOSES - now() < 864e5) d.querySelectorAll('.lcd').forEach(function (e) { e.classList.add('last') });

  /* ---- "11:59 pm New York" in the reader's own time */
  try {
    var tz = Intl.DateTimeFormat().resolvedOptions().timeZone;
    if (tz && !/New_York|Detroit|Toronto/.test(tz)) {
      var lt = new Date(CLOSES).toLocaleString('en-US', { weekday: 'short', month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit', timeZone: tz }).replace(' AM', ' am').replace(' PM', ' pm');
      d.querySelectorAll('[data-local-close]').forEach(function (e) { e.textContent = e.closest('.hx') ? 'Doors close ' + lt + ' · ' + tz.split('/').pop().replace(/_/g, ' ') : '(' + lt + ' where you are)' });
    }
  } catch (e) {}

  /* ---- the header slims once you scroll; the phone bar comes in after the hero (as on /program/) */
  (function () {
    var fb = d.querySelector('.fb'), on = false, q = false, pbar = d.getElementById('pbar'), hero = d.querySelector('[data-hero]');
    function upd() {
      q = false; var y = scrollY;
      if (fb) { if (!on && y > 160) { on = true; fb.classList.add('min') } else if (on && y < 90) { on = false; fb.classList.remove('min') } }
      if (pbar) pbar.classList.toggle('on', hero ? hero.getBoundingClientRect().bottom < 0 : y > 600);
    }
    addEventListener('scroll', function () { if (!q) { q = true; requestAnimationFrame(upd) } }, { passive: true }); upd();
  })();

  /* ---- proof: tap a screenshot to read it big; Esc, a tap or the button closes it */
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

/* ---- timeline: as you scroll, the line fills with sun and each week lights up when the line reaches it
   (Dec 16, Sean: "where's the scroll animation each where it lights up", as on the reference page) */
(function () {
  var tl = document.querySelector('.xr-tl');
  if (!tl) return;
  tl.classList.add('tl-js');
  var items = [].slice.call(tl.children), q = false;
  function upd() {
    q = false;
    var r = tl.getBoundingClientRect(), mark = innerHeight * 0.6;
    var p = (mark - r.top - 20) / Math.max(1, r.height - 40);
    tl.style.setProperty('--tlp', Math.max(0, Math.min(1, p)).toFixed(4));
    items.forEach(function (li) {
      if (!li.offsetParent) return;
      var lr = li.getBoundingClientRect();
      var dot = innerWidth < 900 ? lr.top + 24 : lr.top + lr.height / 2;
      li.classList.toggle('lit', dot < mark);
    });
  }
  addEventListener('scroll', function () { if (!q) { q = true; requestAnimationFrame(upd) } }, { passive: true });
  addEventListener('resize', upd);
  upd();
})();
/* header: red edge in the last 48 hours before doors close (Dec 24, 11:59 pm New York) */
(function () {
  var CLOSE = Date.parse('2026-12-25T04:59:00Z'), h = document.querySelector('.xr-hx');
  if (!h) return;
  function tick() { var left = CLOSE - Date.now(); h.classList.toggle('xr-urgent', left > 0 && left < 48 * 3600e3) }
  tick(); setInterval(tick, 60e3);
})();
/* phones: the bottom CTA bar shows once the hero button has scrolled away, and steps aside at the final countdown */
(function () {
  var bar = document.getElementById('xr-mbar'), hero = document.querySelector('[data-cta="hero"]'), fin = document.querySelector('.xr-fin');
  if (!bar) return;
  var queued = false;
  function set() {
    queued = false;
    var vh = window.innerHeight || 700, past = !hero || hero.getBoundingClientRect().bottom < 0,
        atFin = fin ? fin.getBoundingClientRect().top < vh * 0.7 : false;
    bar.classList.toggle('on', past && !atFin);
  }
  function q() { if (!queued) { queued = true; requestAnimationFrame(set) } }
  window.addEventListener('scroll', q, { passive: true }); window.addEventListener('resize', q); set();
})();
