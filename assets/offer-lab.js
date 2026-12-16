/* Ana Calin, /join: the offer short (v6 design) with Ana's Exit Lab offer (Dec 2). A copy of assets/offer.js, so the
   old pages that load offer.js stay as they were. Settings: assets/lab-settings.js. Checkout: ThriveCart.
   Dec 2: every Join button carries data-cta (utm_content = button_plan); the header, the phone bars and the live event
   layer are in assets/join-event.js. */
(function(){
  var C = window.OFFER || {};
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var qs = new URLSearchParams(location.search), reg = {};
  try { reg = JSON.parse(sessionStorage.getItem('ana_reg') || localStorage.getItem('ana_reg') || '{}') } catch (e) {}
  var email = (qs.get('email') || reg.email || '').trim();
  var ref = (qs.get('ref') || reg.ref || '').trim();

  /* the dates (all New York; November and December are UTC-5) */
  var T = {
    OPENS:    Date.UTC(2026, 11, 2, 0, 0),    // checkout open from Dec 2 (Sean: "We don't have to wait until December 9")
    D1:       Date.UTC(2026, 11, 8, 17, 0),   // Tue Dec 8, 12:00 pm, The Exit Plan starts (the phase tiles only)
    LIVE:     Date.UTC(2026, 11, 9, 17, 55),  // Wed Dec 9, about 12:55 pm: she walks through the offer live on Day 2
    THU_ENDS: Date.UTC(2026, 11, 11, 4, 59),  // Thu Dec 10, 11:59 pm, the workshop's last day (the phase tiles only)
    WED_ENDS: Date.UTC(2026, 11, 10, 4, 59),  // Wed Dec 9, 11:59 pm (the phase tiles only)
    LAST_DAY: Date.UTC(2026, 11, 24, 5, 0),   // Thu Dec 24, 12:00 am (the phase tiles only)
    CLOSES:   Date.UTC(2026, 11, 25, 4, 59)   // Thu Dec 24, 11:59 pm. Buttons go to the subscribe page after that minute.
  };
  window.OFFER_TIMES = T;   // the live event layer (assets/join-event.js) reads the same two times
  var Q = qs.get('now') ? Date.parse(qs.get('now')) : NaN, T0 = Date.now();
  function clock(){ return isNaN(Q) ? Date.now() : Q + (Date.now() - T0) }   // ?now=2026-12-10T12:00:00Z tests a moment (and keeps ticking from it)
  function phaseAt(t){ return t >= T.CLOSES ? 'closed' : t < T.OPENS ? 'soon' : 'open' }
  var now = clock();

  /* settings into the page */
  var NAME = C.PROGRAM || 'The Exit Lab';
  document.querySelectorAll('[data-prog]').forEach(function(e){ e.textContent = NAME });
  document.querySelectorAll('[data-progu]').forEach(function(e){ e.textContent = NAME.toUpperCase() });
  if (!C.LIVE_CALLS) document.querySelectorAll('[data-calls]').forEach(function(e){ e.remove() });
  else document.querySelectorAll('[data-calls-text]').forEach(function(e){ e.textContent = C.LIVE_CALLS });
  document.querySelectorAll('[data-renum]').forEach(function(list){
    var n = 0; list.querySelectorAll('[data-n]').forEach(function(e){ e.textContent = ('0' + (++n)).slice(-2) });
  });
  if (C.HOURS) document.querySelectorAll('[data-hours]').forEach(function(e){ e.textContent = 'for ' + C.HOURS + ', on the evenings you have' });
  if (C.SAFETY_TEXT) {
    document.body.classList.add('has-safety');
    document.querySelectorAll('[data-safety-title]').forEach(function(e){ e.textContent = C.SAFETY_TITLE || 'My promise' });
    document.querySelectorAll('[data-safety-text]').forEach(function(e){ e.textContent = C.SAFETY_TEXT });
    document.querySelectorAll('[data-safety-line]').forEach(function(e){ e.textContent = C.SAFETY_LINE || C.SAFETY_TITLE || 'My promise' });
  }
  if (C.SKIP_TEXT) document.querySelectorAll('[data-skip]').forEach(function(e){ e.textContent = C.SKIP_TEXT; var r = e.closest('[data-skip-row]'); if (r) r.hidden = false });
  if (C.METHOD) document.querySelectorAll('[data-method]').forEach(function(e){ e.textContent = C.METHOD });
  if (C.BACKUP_PAY_URL) document.querySelectorAll('[data-bkp]').forEach(function(e){
    e.hidden = false; e.querySelector('[data-bkp-link]').href = C.BACKUP_PAY_URL;
    if (C.BACKUP_PAY_TEXT) e.querySelector('[data-bkp-text]').textContent = C.BACKUP_PAY_TEXT;
  });
  if (C.PAY2_DATE) document.querySelectorAll('[data-pay2]').forEach(function(e){ e.textContent = 'on ' + C.PAY2_DATE });
  /* the long page's answers only Ana can give: each line, question or block stays hidden until its setting is filled in */
  document.querySelectorAll('[data-opt]').forEach(function(e){
    var v = C[e.getAttribute('data-opt')]; if (!v) return;
    e.hidden = false; e.querySelectorAll('[data-opt-text]').forEach(function(t){ t.textContent = v });
  });
  if (C.SENTENCE) document.querySelectorAll('[data-sentence]').forEach(function(e){ e.textContent = C.SENTENCE });
  if (C.HOURS) document.querySelectorAll('[data-hours-px]').forEach(function(e){ e.textContent = 'One a day (' + C.HOURS + '). A missed day costs nothing; the next task waits.' });
  if (C.RESULTS && C.RESULTS.length) document.querySelectorAll('[data-results]').forEach(function(box){
    var g = box.querySelector('.hg-rg'), el = function(t, c, txt){ var x = document.createElement(t); if (c) x.className = c; if (txt) x.textContent = txt; return x };
    C.RESULTS.forEach(function(r){
      var f = el('figure', 'hg-r'); f.appendChild(el('b', '', r.result));
      if (r.quote) f.appendChild(el('blockquote', '', r.quote));
      var cap = el('figcaption');
      if (r.photo) { var im = el('img'); im.src = r.photo; im.alt = ''; cap.appendChild(im) }
      var who = el('span'); who.appendChild(el('strong', '', r.name)); if (r.where) who.appendChild(document.createTextNode(r.where));
      cap.appendChild(who); f.appendChild(cap); g.appendChild(f);
    });
    box.hidden = false;
  });

  /* where we are in the week */
  var b = document.body, phase = phaseAt(now);
  b.classList.add('is-' + phase);

  var MSG = {
    soon:   'Doors open Wed Dec 9, live on Day 2',
    open:   'Doors close Thu Dec 24 · 11:59 pm New York',
    closed: 'Doors are closed. Thank you.'
  };
  /* the four phase tiles: by the clock, today's in colour, the ones before it struck through, the ones after it greyed */
  var cur = now < T.D1 ? 1 : now < T.THU_ENDS ? 2 : now < T.CLOSES ? 3 : 4;
  document.querySelectorAll('[data-ph]').forEach(function(e){
    var n = +e.getAttribute('data-ph');
    e.classList.add(n === cur ? 'now' : n < cur ? 'past' : 'next');
  });

  /* (the old sticky pill's date tiles are gone: the header's ticking time is in assets/join-event.js) */
  document.querySelectorAll('[data-barmsg]').forEach(function(e){ e.textContent = MSG[phase] });

  /* two payments or pay in full: every order box and button on the page moves together. Opens on the payment plan (SOP 3C). */
  var plan = 'plan';
  function setPlan(p){
    plan = p;
    document.querySelectorAll('.tg button,.tiers button').forEach(function(x){ x.setAttribute('aria-pressed', x.getAttribute('data-plan') === p ? 'true' : 'false') });
    document.querySelectorAll('[data-total]').forEach(function(e){ e.textContent = p === 'full' ? '$1,500.00' : '$850.00' });
    document.querySelectorAll('[data-later]').forEach(function(e){ e.hidden = p === 'full' });
    document.querySelectorAll('[data-full]').forEach(function(e){ e.hidden = p !== 'full' });
    document.querySelectorAll('[data-btnp]').forEach(function(e){ e.textContent = p === 'full' ? '$1,500 today' : '$850 today' });
    if (typeof hrefs === 'function') hrefs();
    document.querySelectorAll('.rl-h > b').forEach(function(e){ e.textContent = p === 'full' ? '$1,500' : '2 × $850' });   /* the title-row price follows the plan (Winnow) */
    document.querySelectorAll('[data-planline]').forEach(function(e){ if (!b.classList.contains('is-closed')) e.textContent = p === 'full' ? '$1,500, or 2 payments of $850' : '2 payments of $850, or $1,500' });
    document.querySelectorAll('[data-ctaline]').forEach(function(e){ e.textContent = p === 'full' ? 'or 2 payments of $850' : 'or $1,500 in full' });
    hrefs();
  }
  document.querySelectorAll('.tg button,.tiers button').forEach(function(x){ x.addEventListener('click', function(){ setPlan(x.getAttribute('data-plan')) }) });
  setPlan(b.getAttribute('data-plan0') || 'plan');   /* /join v9 opens on pay in full (Sean, Dec 5); older pages on the payment plan */

  /* checkout: email prefilled, the partner ref (30% commission), which page */
  var toast = document.createElement('div'); toast.className = 'demo'; toast.setAttribute('role', 'status'); b.appendChild(toast);
  var toastT = 0;
  function say(t){ toast.textContent = t; toast.classList.add('on'); clearTimeout(toastT); toastT = setTimeout(function(){ toast.classList.remove('on') }, 2600) }
  function track(n){ try { (window.dataLayer = window.dataLayer || []).push({event: n}); if (window.fbq) fbq('track', 'InitiateCheckout', {value: plan === 'full' ? 1500 : 850, currency: 'USD'}) } catch (e) {} }
  var first = (qs.get('first') || reg.first || '').trim();
  /* utm_content: the button (data-cta: header, order, mbar, close), then the plan picked on the page (plan or full) */
  function checkoutUrl(a){
    var tx = a.textContent, pl = a.getAttribute('data-setplan') || (/\$850/.test(tx) ? 'plan' : /\$1,500/.test(tx) ? 'full' : plan), u = (pl === 'full' ? C.CHECKOUT_FULL : C.CHECKOUT_PLAN) || C.CHECKOUT, p = [], cta = a.getAttribute('data-cta');
    if (/buy\.stripe\.com/.test(u)) {   /* Stripe Payment Link: its own names for the email and the partner code */
      if (email) p.push('prefilled_email=' + encodeURIComponent(email));
      if (ref) p.push('client_reference_id=' + encodeURIComponent(ref.replace(/[^\w-]/g, '_').slice(0, 200)));
      p.push('utm_source=exitplan', 'utm_medium=' + (window.OFFER_PAGE || 'join'), 'utm_content=' + encodeURIComponent((cta ? cta + '_' : '') + pl));
      return u + (u.indexOf('?') < 0 ? '?' : '&') + p.join('&');
    }
    if (email) p.push('passthrough[customer_email]=' + encodeURIComponent(email));
    if (first) p.push('passthrough[customer_firstname]=' + encodeURIComponent(first));
    if (ref) p.push('passthrough[partner]=' + encodeURIComponent(ref.replace(/[^\w-]/g, '_').slice(0, 200)));
    p.push('passthrough[ep_page]=' + encodeURIComponent(window.OFFER_PAGE || 'join'));   /* which page sent them to checkout (Dec 16): api/thrivecart-webhook.js counts it for /lab-stats/ */
    p.push('utm_source=exitplan', 'utm_medium=' + (window.OFFER_PAGE || 'join'), 'utm_content=' + encodeURIComponent((cta ? cta + '_' : '') + (a.getAttribute('data-setplan') || plan)));
    return u + (u.indexOf('?') < 0 ? '?' : '&') + p.join('&');
  }
  /* once doors are open each button carries its real checkout link (hover shows it, a new tab works) */
  function hrefs(){
    if (!C.CHECKOUT || phaseAt(clock()) !== 'open') return;
    document.querySelectorAll('[data-join]').forEach(function(a){ a.href = checkoutUrl(a) });
  }
  function shut(a){
    a.href = C.CLOSED_URL;
    var t = a.querySelector('.cta-tx,.bt,:scope > span:last-child'); if (t) t.textContent = a.getAttribute('data-closed-text') || 'Doors are closed. Get on the list';
  }
  document.querySelectorAll('[data-join]').forEach(function(a){
    if (phase === 'closed') { shut(a); return }
    a.addEventListener('click', function(e){
      var ph = phaseAt(clock());                     /* the moment of the click: the doors may have opened (or closed) while the page was open */
      if (ph === 'closed') { shut(a); return }       // the subscribe page, by the link itself
      e.preventDefault();
      if (ph === 'soon') { say('Checkout opens soon.'); return }   // the buttons stay live; before checkout opens they say so
      if (a.getAttribute('data-setplan')) setPlan(a.getAttribute('data-setplan'));   /* /join: pay in full first, the plan second (Sean, Dec 6) */
      track('offer_checkout_' + plan);
      if (!C.CHECKOUT) { say('Checkout link not set yet.'); return }
      a.classList.add('is-going');
      location.href = checkoutUrl(a);
    });
  });
  hrefs();
  /* the page left open across a door: the classes follow (the price box, the notes), the links too */
  setInterval(function(){
    var p = phaseAt(clock()); if (p === phase) return;
    b.classList.remove('is-' + phase); b.classList.add('is-' + p); phase = p;
    if (p === 'closed') document.querySelectorAll('[data-join]').forEach(shut); else hrefs();
  }, 2000);
  /* the bar's button goes to the nearest order box */
  document.querySelectorAll('[data-toorder]').forEach(function(a){
    a.addEventListener('click', function(e){
      e.preventDefault();
      var o = [].filter.call(document.querySelectorAll('.ob'), function(x){ return x.offsetParent })[0];
      if (o) o.scrollIntoView({behavior: reduce ? 'auto' : 'smooth', block: 'center'});
    });
  });
  /* links between the pages keep the ref and email */
  document.querySelectorAll('a[data-keep]').forEach(function(a){
    var p = []; if (ref) p.push('ref=' + encodeURIComponent(ref)); if (email) p.push('email=' + encodeURIComponent(email));
    if (p.length) a.href = a.getAttribute('href') + '?' + p.join('&');
  });

  /* the offer video (long page): click to play; Ana's photo until it's set */
  document.querySelectorAll('.iph').forEach(function(ph){
    var v = ph.querySelector('video'), s = ph.querySelector('.scr');
    if (!C.VIDEO_SRC) return;
    ph.classList.add('has-v');
    s.addEventListener('click', function(){ if (!v.src) v.src = C.VIDEO_SRC; if (v.paused) { v.play(); ph.classList.add('on') } else v.pause() });
  });

  /* the contents rail (long page): the section you're reading is lit */
  var toc = document.querySelectorAll('.toc a');
  if (toc.length && 'IntersectionObserver' in window) {
    var secs = [].map.call(toc, function(a){ return document.querySelector(a.getAttribute('href')) });
    var spy = function(){
      var y = innerHeight * .35, cur = 0;
      secs.forEach(function(s, i){ if (s && s.getBoundingClientRect().top < y) cur = i });
      toc.forEach(function(a, i){ a.classList.toggle('on', i === cur) });
    };
    addEventListener('scroll', spy, {passive: true}); spy();
  }

  /* the phone ticket (#jbar): comes up once the order card has gone by, steps aside while an order box is on screen and
     from the signed close (its own button) to the end */
  var firstOb = document.querySelector('.ob'), sign = document.querySelector('.sign'), seen = [], past = false, end = false;
  function mb(){ b.classList.toggle('mb-on', past && !end && !seen.length) }
  if (firstOb && document.getElementById('jbar') && 'IntersectionObserver' in window) {
    new IntersectionObserver(function(es){ past = !es[0].isIntersecting && es[0].boundingClientRect.top < 0; mb() }).observe(firstOb);
    var oio = new IntersectionObserver(function(es){
      es.forEach(function(e){ var i = seen.indexOf(e.target); if (e.isIntersecting && i < 0) seen.push(e.target); if (!e.isIntersecting && i >= 0) seen.splice(i, 1) });
      mb();
    });
    document.querySelectorAll('.ob').forEach(function(o){ oio.observe(o) });
    if (sign) new IntersectionObserver(function(es){ end = es[0].isIntersecting || es[0].boundingClientRect.top < 0; mb() }).observe(sign);
  }

  /* the full build: the row in the middle of the screen lights up */
  var bms = document.querySelectorAll('.bm-item');
  if (bms.length) {
    var lit = function(){
      var mid = innerHeight * .5, best = null, bd = 1e9;
      bms.forEach(function(li){ if (!li.offsetParent) return; var r = li.getBoundingClientRect(), d = Math.abs(r.top + r.height / 2 - mid); if (d < bd) { bd = d; best = li } });
      bms.forEach(function(li){ li.classList.toggle('is-active', li === best && bd < innerHeight * .45) });
    };
    addEventListener('scroll', lit, {passive: true}); lit();
  }
  /* the long page's road map: stops light up as you reach them, and the line fills to the last one lit */
  var stops = document.querySelectorAll('.rm-stop'), fill = document.querySelector('.rm-fill');
  if (stops.length) {
    var road = function(){
      var lim = innerHeight * .62, last = null;
      stops.forEach(function(st){ var on = st.getBoundingClientRect().top < lim; st.classList.toggle('lit', on); if (on) last = st });
      if (fill) { var rm = fill.parentNode.getBoundingClientRect(); fill.style.height = last ? (last.getBoundingClientRect().top - rm.top + 42) + 'px' : '0px' }
    };
    addEventListener('scroll', road, {passive: true}); road();
  }
  /* the long page's January: on a laptop or bigger the month is pinned and moves sideways as you scroll; the
     frame in the middle is lit, and the calendar under it fills to the end of that stretch. Stacked on a phone. */
  var dec = document.querySelector('[data-dec]');
  if (dec) {
    var dtrack = dec.querySelector('.dec-track'), frs = [].slice.call(dec.querySelectorAll('.fr')), cells = dec.querySelectorAll('[data-day]'), dlab = dec.querySelector('[data-daylab]');
    var mq = matchMedia('(min-width: 1101px) and (min-height: 620px)'), pin = false, span = 0, lastI = -1;
    var LAB = ['Mon Jan 4', 'Jan 4 to 10', 'Jan 11 to 17', 'Jan 18 to 24', 'Jan 25 to Feb 3, launch'];
    var light = function(i){
      if (i === lastI) return; lastI = i;
      frs.forEach(function(f, k){ f.classList.toggle('on', k === i) });
      var a = +frs[i].getAttribute('data-from'), z = +frs[i].getAttribute('data-to');
      cells.forEach(function(c){ var d = +c.getAttribute('data-day'); c.classList.toggle('done', d <= z); c.classList.toggle('cur', d >= a && d <= z) });
      if (dlab) dlab.textContent = LAB[i] || '';
    };
    var move = function(){
      if (!pin) return;
      var r = dec.getBoundingClientRect(), p = Math.min(1, Math.max(0, -r.top / Math.max(1, r.height - innerHeight)));
      dtrack.style.transform = 'translate3d(' + (-p * span).toFixed(1) + 'px,0,0)';
      light(Math.round(p * (frs.length - 1)));
    };
    var size = function(){
      pin = mq.matches && !reduce;
      dec.classList.toggle('is-pin', pin);
      if (!pin) { dec.style.height = ''; dtrack.style.transform = ''; frs.forEach(function(f){ f.classList.add('on') }); lastI = -1; return }
      span = dtrack.scrollWidth - innerWidth;
      dec.style.height = (span + innerHeight * 1.15) + 'px';
      lastI = -1; move();
    };
    size(); addEventListener('resize', size); addEventListener('scroll', move, {passive: true});
    /* on a phone the month is a swipe: the dots under it follow the frame in view */
    var ddots = dec.querySelectorAll('.dec-dots i');
    dtrack.addEventListener('scroll', function(){
      if (pin || !frs.length) return;
      var k = Math.round(dtrack.scrollLeft / (frs[0].getBoundingClientRect().width + 14));
      ddots.forEach(function(d, j){ d.classList.toggle('on', j === k) });
    }, {passive: true});
    if (document.fonts) document.fonts.ready.then(size);
  }
  /* the long page's last day: the doors-close month on a wall calendar (data-month, 12 = December), the days already gone
     in New York crossed off, today marked, the closing day (class rd) circled (placed by script so the ring sits on the
     real cell at every width) */
  document.querySelectorAll('[data-nov]').forEach(function(cal){
    var f = new Intl.DateTimeFormat('en-US', {timeZone: 'America/New_York', year: 'numeric', month: 'numeric', day: 'numeric'}).formatToParts(new Date(now));
    var g = {}; f.forEach(function(x){ g[x.type] = +x.value });
    var M = +(cal.getAttribute('data-month') || 11);
    var today = g.year > 2026 || (g.year === 2026 && g.month > M) ? 32 : (g.year === 2026 && g.month === M ? g.day : 0);
    cal.querySelectorAll('[data-n]').forEach(function(c){ var n = +c.getAttribute('data-n'); c.classList.toggle('x', n < today); c.classList.toggle('today', n === today) });
    var place = function(){
      var box = cal.getBoundingClientRect(), d30 = cal.querySelector('.rd') || cal.querySelector('[data-n="30"]'), ring = cal.querySelector('.nov-ring');
      if (!d30 || !ring) return;
      var r = d30.getBoundingClientRect(), g = ring.getBoundingClientRect();   // an svg has no offsetWidth
      ring.style.left = (r.left - box.left + r.width / 2 - g.width / 2) + 'px'; ring.style.top = (r.top - box.top + r.height / 2 - g.height / 2) + 'px';
    };
    place(); addEventListener('resize', place); if (document.fonts) document.fonts.ready.then(place);
  });
  /* the long page's crossroads: three statements to tick; when all three are ticked, the button below nods */
  document.querySelectorAll('[data-nod]').forEach(function(n){
    var bs = n.querySelectorAll('.nod-l button');
    bs.forEach(function(x){ x.addEventListener('click', function(){
      x.setAttribute('aria-pressed', x.getAttribute('aria-pressed') === 'true' ? 'false' : 'true');
      n.classList.toggle('all', [].every.call(bs, function(y){ return y.getAttribute('aria-pressed') === 'true' }));
    }) });
  });
  /* the long page's calendar: where you're starting from changes the day shown */
  document.querySelectorAll('.eve').forEach(function(ev){
    ev.querySelectorAll('[data-pick]').forEach(function(bt){
      bt.addEventListener('click', function(){
        ev.setAttribute('data-p', bt.getAttribute('data-pick'));
        ev.querySelectorAll('[data-pick]').forEach(function(x){ x.setAttribute('aria-pressed', x === bt ? 'true' : 'false') });
      });
    });
  });
  /* the buy button's glow follows the pointer */
  document.querySelectorAll('.cta-buy,.is-buy').forEach(function(c){
    c.addEventListener('pointermove', function(e){ var r = c.getBoundingClientRect(); c.style.setProperty('--mx', (e.clientX - r.left) + 'px'); c.style.setProperty('--my', (e.clientY - r.top) + 'px') });
  });

  /* reveal */
  var els = document.querySelectorAll('[data-r]');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target) } }) }, {rootMargin: '0px 0px -8% 0px'});
    els.forEach(function(e){ io.observe(e) });
  } else els.forEach(function(e){ e.classList.add('in') });
})();
