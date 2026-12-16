/* The Exit Lab offer pages (/program long, /join short), v7. Every fact the pages print lives in LAB below.
   The facts are Ana's own (her drafts at howwegrowtoday.com/exit-lab/, chosen by Sean Dec 2, 2026). */
window.LAB = {
  /* Dec 9: back on ThriveCart (Theia). Was: Stripe Payment Links (Sean, Dec 8: the ThriveCart Exit Lab checkout has no working payment processor).
     Back to ThriveCart: CHECKOUT = 'https://creatingowners.thrivecart.com/the-exit-lab/' and empty the two Stripe links. */
  CHECKOUT_FULL: '', // $1,500 in full
  CHECKOUT_PLAN: '', // 2 payments of $850
  CHECKOUT: 'https://creatingowners.thrivecart.com/the-exit-lab/',
  CLOSED_URL: 'https://howwegrowtoday.substack.com/subscribe',     // where the buttons go once doors close
  // New York times, as UTC. Checkout is open from Dec 2 (Sean, Dec 2: "We don't have to wait until December 9");
  // Ana still walks through the offer live on Day 2 (Wed Dec 9, about 12:55 pm); doors close Thu Dec 24 11:59 pm
  OPENS: Date.UTC(2026, 11, 2, 0, 0),
  LIVE: Date.UTC(2026, 11, 9, 17, 55),
  CLOSES: Date.UTC(2026, 11, 25, 4, 59),
  CLOSE_LABEL: 'Thu Dec 24, 11:59 pm New York'
};

(function () {
  var L = window.LAB, d = document, qs = new URLSearchParams(location.search), reg = {};
  try { reg = JSON.parse(sessionStorage.getItem('ana_reg') || localStorage.getItem('ana_reg') || '{}') } catch (e) {}
  var now = qs.get('now') ? Date.parse(qs.get('now')) : Date.now();
  var phase = now < L.OPENS ? 'pre' : now > L.CLOSES ? 'closed' : 'open';
  d.documentElement.dataset.phase = phase;
  var page = d.body.dataset.page || 'offer';

  /* the checkout link: their name and email filled in when we know them, the partner code carried through */
  var plan = (d.querySelector('.tiers button[data-plan][aria-pressed="true"]') || { getAttribute: function () { return 'full' } }).getAttribute('data-plan');
  function checkout(cta, a) {
    var tx = a ? a.textContent : '', pl = /\$850/.test(tx) ? 'plan' : /\$1,500/.test(tx) ? 'full' : plan;   /* a button that names a price opens that price */
    var base = (pl === 'full' ? L.CHECKOUT_FULL : L.CHECKOUT_PLAN) || L.CHECKOUT;
    if (/buy\.stripe\.com/.test(base)) {   /* Stripe Payment Link: its own names for the email and the partner code */
      var q = [], em = (qs.get('email') || reg.email || '').trim(), rf = (qs.get('ref') || reg.ref || '').trim();
      if (em) q.push('prefilled_email=' + encodeURIComponent(em));
      if (rf) q.push('client_reference_id=' + encodeURIComponent(rf.replace(/[^\w-]/g, '_').slice(0, 200)));
      q.push('utm_source=exitplan', 'utm_medium=' + page, 'utm_content=' + encodeURIComponent((cta ? cta + '_' : '') + pl));
      return base + (base.indexOf('?') < 0 ? '?' : '&') + q.join('&');
    }
    var p = [], email = (qs.get('email') || reg.email || '').trim(), first = (qs.get('first') || reg.first || '').trim(), ref = (qs.get('ref') || reg.ref || '').trim();
    if (email) p.push('passthrough[customer_email]=' + encodeURIComponent(email));
    if (first) p.push('passthrough[customer_firstname]=' + encodeURIComponent(first));
    if (ref) p.push('passthrough[partner]=' + encodeURIComponent(ref));
    p.push('passthrough[ep_page]=' + encodeURIComponent(page));   /* which page sent them to checkout (Dec 16): api/thrivecart-webhook.js counts it for /lab-stats/ */
    p.push('utm_source=exitplan', 'utm_medium=' + page);
    if (cta) p.push('utm_content=' + encodeURIComponent(cta));
    return L.CHECKOUT + (L.CHECKOUT.indexOf('?') < 0 ? '?' : '&') + p.join('&');
  }
  var msg = d.createElement('p'); msg.className = 'small'; msg.setAttribute('role', 'status');
  d.querySelectorAll('[data-join]').forEach(function (a) {
    if (phase === 'closed') {
      a.href = L.CLOSED_URL; a.removeAttribute('target');
      var t = a.querySelector('.bt') || a.querySelector(':scope > span:last-child'); if (t) t.textContent = 'Doors are closed. Get on the list';
      return;
    }
    a.href = checkout(a.dataset.cta, a); a.target = '_blank'; a.rel = 'noopener';
    a.addEventListener('click', function (e) {
      if (phase !== 'closed') a.href = checkout(a.dataset.cta, a);   /* the label may have changed with the plan since load */
      if (phase === 'pre') {
        e.preventDefault();
        var m = msg.cloneNode(); m.textContent = 'Checkout opens soon. I walk through it live on Day 2 of The Exit Plan, Wednesday, December 9.';
        var wrap = a.closest('.cta') || a.parentNode; if (!wrap.querySelector('[role=status]')) wrap.appendChild(m);
        return;
      }
      if (window.AnaBusy) { AnaBusy.on(a, 'Opening secure checkout', 'Still loading, one moment'); setTimeout(function () { AnaBusy.off(a) }, 6000) }
      if (window.dataLayer) dataLayer.push({ event: 'begin_checkout', page: page });
    });
  });
  if (phase === 'closed') d.querySelectorAll('[data-open-only]').forEach(function (x) { x.hidden = true });

  /* the deadline in their own time zone, beside New York */
  d.querySelectorAll('[data-local]').forEach(function (el) {
    try {
      var tz = Intl.DateTimeFormat().resolvedOptions().timeZone;
      if (!tz || /New_York|Detroit|Toronto/.test(tz)) { el.hidden = true; return }
      var t = new Date(L.CLOSES).toLocaleString('en-US', { weekday: 'short', month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit', timeZone: tz });
      var city = tz.split('/').pop().replace(/_/g, ' ');
      el.textContent = 'That’s ' + t.replace(' AM', ' am').replace(' PM', ' pm') + ' in ' + city + '.';
    } catch (e) { el.hidden = true }
  });

  /* the floating header and the phone buy bar appear once the hero has scrolled away */
  var fb = d.querySelector('.fb'), mb = d.querySelector('.mbar'), hero = d.querySelector('[data-hero]');
  if (hero && (fb || mb) && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (es) {
      var off = !es[0].isIntersecting;
      if (fb) fb.classList.toggle('on', off);
      if (mb) mb.classList.toggle('on', off);
    }, { rootMargin: '-80px 0px 0px 0px' }).observe(hero);
  }

  /* "which one sounds like you": tabs */
  d.querySelectorAll('[data-tabs]').forEach(function (box) {
    var tabs = box.querySelectorAll('.tab'), panes = box.querySelectorAll('.pane');
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () {
        tabs.forEach(function (x, j) { x.setAttribute('aria-selected', j === i) });
        panes.forEach(function (p, j) { p.hidden = j !== i });
        if (innerWidth < 980) box.querySelector('.ans').scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      });
    });
  });

  /* the Exit Number, small version: income you want ÷ a price = sales a month */
  d.querySelectorAll('[data-calc]').forEach(function (c) {
    var inp = c.querySelector('input'), out = c.querySelector('[data-out]'), per = c.querySelector('[data-per]'), price = 297;
    function run() {
      var goal = parseFloat(String(inp.value).replace(/[^0-9.]/g, '')) || 0, n = Math.ceil(goal / price);
      out.textContent = goal ? n : '0';
      per.textContent = (n === 1 ? 'sale' : 'sales') + ' a month at $' + price.toLocaleString('en-US');
    }
    c.querySelectorAll('.chip').forEach(function (b) {
      b.addEventListener('click', function () {
        c.querySelectorAll('.chip').forEach(function (x) { x.setAttribute('aria-pressed', x === b) });
        price = +b.dataset.p; run();
      });
    });
    inp.addEventListener('input', run); run();
  });
  /* the v6 pieces on the long page: the payment toggle on the receipt, the hours toggle, the three ticks, the scenes
     that play in once they're in view */
  d.querySelectorAll('.tiers button[data-plan]').forEach(function (x) {
    x.addEventListener('click', function () {
      var p = x.getAttribute('data-plan'); plan = p;
      if (phase !== 'closed') setTimeout(function () { d.querySelectorAll('[data-join]').forEach(function (a) { a.href = checkout(a.dataset.cta, a) }) }, 0);
      d.querySelectorAll('.tiers button[data-plan]').forEach(function (y) { y.setAttribute('aria-pressed', y.getAttribute('data-plan') === p) });
      d.querySelectorAll('[data-total]').forEach(function (t) { t.textContent = p === 'full' ? '$1,500.00' : '$850.00' });
      d.querySelectorAll('[data-later]').forEach(function (t) { t.hidden = p === 'full' });
      d.querySelectorAll('[data-full]').forEach(function (t) { t.hidden = p !== 'full' });
    });
  });
  d.querySelectorAll('.eve').forEach(function (ev) {
    ev.querySelectorAll('[data-pick]').forEach(function (bt) {
      bt.addEventListener('click', function () {
        ev.setAttribute('data-p', bt.getAttribute('data-pick'));
        ev.querySelectorAll('[data-pick]').forEach(function (x) { x.setAttribute('aria-pressed', x === bt) });
      });
    });
  });
  d.querySelectorAll('[data-nod]').forEach(function (n) {
    var bs = n.querySelectorAll('.nod-l button');
    bs.forEach(function (b) { b.addEventListener('click', function () {
      b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') !== 'true');
      n.classList.toggle('all', [].every.call(bs, function (y) { return y.getAttribute('aria-pressed') === 'true' }));
    }) });
  });
  var anims = d.querySelectorAll('.v6 [data-anim]');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target) } }) }, { rootMargin: '0px 0px -8% 0px' });
    anims.forEach(function (a) { io.observe(a) });
  } else anims.forEach(function (a) { a.classList.add('in') });
})();
