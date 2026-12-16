/* /built-for-you/ : applies assets/bfy-settings.js to the page (price, places, checkout mode, the No-thanks path, the phone bar). */
(function(){
  var S = window.BFY || {};
  var q = location.search || '';
  var $$ = function(s){ return Array.prototype.slice.call(document.querySelectorAll(s)) };
  var decline = (S.DECLINE_URL || '/welcome/') + q;

  /* Full: nobody sees an offer they can't take. */
  var left = typeof S.PLACES_LEFT === 'number' ? S.PLACES_LEFT : 10, total = S.PLACES_TOTAL || 10;
  if (left <= 0) { location.replace(decline); return; }

  var placesText = left >= total ? 'Only ' + total + ' spots' : 'Only ' + left + ' of ' + total + ' spots left';
  $$('[data-places]').forEach(function(el){ el.textContent = placesText });
  if (S.PRICE) $$('[data-price]').forEach(function(el){ el.textContent = S.PRICE });
  $$('[data-no]').forEach(function(a){ a.href = decline });

  var yes = $$('[data-yes]');
  /* ThriveCart sends a buyer here with its order in the link (tco / tc_flow / order). Without one, its panel only says
     "This link does not contain an order", so anyone else (a preview, a shared link) sees our own button instead. */
  var tcOrder = /[?&](tco|tc_flow|order)=[^&]+/.test(q);
  var tpl = document.getElementById('tc-embed'), embed = S.THRIVECART_EMBED || (tpl ? tpl.innerHTML : '');
  var oneClick = S.MODE === 'thrivecart' && embed && tcOrder;

  if (oneClick) {
    /* ThriveCart's accept/decline block goes in the order card, once. Every other Yes button scrolls to it. */
    var slot = document.getElementById('tc-slot'), box = document.createElement('div');
    box.innerHTML = embed;
    Array.prototype.slice.call(box.childNodes).forEach(function(n){
      if (n.nodeName === 'SCRIPT') { var s = document.createElement('script'); for (var i = 0; i < n.attributes.length; i++) s.setAttribute(n.attributes[i].name, n.attributes[i].value); s.text = n.text; slot.appendChild(s) }
      else slot.appendChild(n);
    });
    slot.hidden = false;
    $$('[data-tccue]').forEach(function(el){ el.hidden = false });
    /* Sean, Dec 9: ThriveCart's box has its own decline, so ours under the card hides (one No thanks there, the real one). */
    $$('.no-c').forEach(function(el){ el.hidden = true });
    /* The light behind ThriveCart's box: measured, never styled on the box itself. */
    var card = slot.closest('.order-top');
    if (card) {
      card.classList.add('tc-on');
      var place = function(){ var c = card.getBoundingClientRect(), r = slot.getBoundingClientRect();
        card.style.setProperty('--tcx', (r.left - c.left) + 'px'); card.style.setProperty('--tcw', r.width + 'px');
        card.style.setProperty('--tcy', (r.top - c.top) + 'px'); card.style.setProperty('--tch', r.height + 'px') };
      place(); window.addEventListener('resize', place); window.addEventListener('load', place);
      if ('ResizeObserver' in window) new ResizeObserver(place).observe(slot); else setInterval(place, 1000);
    }
    var own = document.querySelector('.order-top > [data-yes]'); if (own) own.hidden = true;
    $$('[data-onenote]').forEach(function(el){ el.hidden = false });
    $$('[data-linknote]').forEach(function(el){ el.hidden = true });
    /* Our "No thanks" links press ThriveCart's own decline when its block has one, so the funnel moves on the way it expects. */
    $$('[data-no]').forEach(function(a){ a.addEventListener('click', function(e){
      var d = Array.prototype.slice.call(slot.querySelectorAll('a,button')).filter(function(b){ return /\b(no|decline|skip)\b/i.test(b.textContent) })[0];
      if (d) { e.preventDefault(); d.click() }
    }) });
    var fp = document.querySelector('[data-faqpay]');
    if (fp) fp.textContent = 'One payment of ' + (S.PRICE || '$3,000') + ', on the card you just used, so there’s nothing to type. Your Lab seat is already paid and doesn’t change.';
  }

  var link = !oneClick && S.CHECKOUT ? S.CHECKOUT : '';
  if (link) {
    /* Carry the buyer's email (from ?email= or Stripe's prefilled_email) so they don't type it twice. Stripe Payment
       Links read prefilled_email; ThriveCart reads passthrough[customer_email]. */
    var m = q.match(/[?&](?:prefilled_)?email=([^&]+)/);
    if (m) {
      var key = /buy\.stripe\.com/.test(link) ? 'prefilled_email' : /thrivecart/.test(link) ? 'passthrough[customer_email]' : 'email';
      if (link.indexOf(key + '=') < 0) link += (link.indexOf('?') < 0 ? '?' : '&') + key + '=' + m[1];
    }
  }
  yes.forEach(function(a){
    if (link) { a.href = link; return; }
    a.href = '#order';
    a.removeAttribute('data-busy'); a.removeAttribute('data-busy2');   // a scroll is instant: no spinner
  });

  /* Gentle scroll to the order card (respecting reduced motion). */
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.addEventListener('click', function(e){
    var a = e.target.closest && e.target.closest('a[href="#order"],a[href="#top"]');
    if (!a) return;
    var t = document.getElementById(a.getAttribute('href').slice(1)); if (!t) return;
    /* One-click: land on ThriveCart's own Yes button (the only one that charges), not the middle of the long order section. */
    var slot = document.getElementById('tc-slot');
    var own = document.querySelector('.order-top > [data-yes]');
    if (a.getAttribute('href') === '#order') t = (slot && !slot.hidden) ? slot : (own && !own.hidden ? own : t);
    e.preventDefault();
    var card = slot && slot.closest('.order-top');
    if (t === slot && card) { card.classList.remove('tc-hi'); void card.offsetWidth; setTimeout(function(){ card.classList.add('tc-hi') }, still ? 0 : 450) }
    t.scrollIntoView({behavior: still ? 'auto' : 'smooth', block: a.getAttribute('href') === '#order' ? 'center' : 'start'});
  });

  /* Phone bar: shows once the whole receipt card has scrolled away, hides while the order card is on screen. */
  var bar = document.getElementById('mbar'), heroBtn = document.querySelector('.rc'), order = document.querySelector('.order');
  if (bar && heroBtn && order && 'IntersectionObserver' in window) {
    var heroOut = false, orderIn = false;
    var set = function(){ bar.classList.toggle('on', heroOut && !orderIn) };
    new IntersectionObserver(function(es){ heroOut = !es[0].isIntersecting && es[0].boundingClientRect.top < 0; set() }).observe(heroBtn);
    new IntersectionObserver(function(es){ orderIn = es[0].isIntersecting; set() }, {threshold: .15}).observe(order);
  }

  /* The call's month ticks February to July while the band is on screen. */
  var mo = document.querySelector('[data-month]');
  if (mo && !still && 'IntersectionObserver' in window) {
    var months = ['Feb','Mar','Apr','May','Jun','Jul'], mi = 0, tick = 0;
    new IntersectionObserver(function(es){
      if (es[0].isIntersecting && !tick) tick = setInterval(function(){ mi = (mi + 1) % months.length; mo.textContent = months[mi] }, 1400);
      else if (!es[0].isIntersecting && tick) { clearInterval(tick); tick = 0 }
    }).observe(mo);
  }

  /* Reveal on scroll (light). */
  if ('IntersectionObserver' in window && !still) {
    var io = new IntersectionObserver(function(es){ es.forEach(function(x){ if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target) } }) }, {rootMargin: '0px 0px -8% 0px'});
    $$('.rv').forEach(function(el){ io.observe(el) });
  } else $$('.rv').forEach(function(el){ el.classList.add('in') });
})();
