/* /program v9 (Dec 5): "See all" opens the rest of the readers' screenshots (Winnow Dec 5, part 12) */
(function (d) {
  var b = d.querySelector('[data-pf-all]');
  if (!b) return;
  b.addEventListener('click', function () {
    var s = b.closest('.x-proof'), open = !s.classList.contains('all');
    s.classList.toggle('all', open);
    b.setAttribute('aria-expanded', open);
    b.textContent = open ? 'Show fewer' : 'See all 11 screenshots';
    if (!open) s.scrollIntoView({ block: 'start' });
  });
})(document);
/* the hero strip: the next stop carries the marker (Winnow round 2, 3) */
(function (d) {
  var tl = d.querySelector('[data-ev-tl]');
  if (!tl) return;
  function mark() {
    var lis = [].slice.call(tl.querySelectorAll('li'));
    lis.forEach(function (li) { li.classList.remove('nx') });
    if (lis.some(function (li) { return li.classList.contains('now') })) return;
    var n = lis.filter(function (li) { return !li.classList.contains('past') })[0];
    if (n) n.classList.add('nx');
  }
  mark(); setInterval(mark, 60000);
})(document);
/* January list and the pay-in-full default (Sean, Dec 5) */
(function (d) {

  /* January: the "All 30 days" list, open on desktop, behind one button on phones (Sean Dec 5: no sideways scroll; Winnow) */
  var ja = d.querySelector('[data-jn-all]'), jt = d.querySelector('[data-jn-tg]');
  if (ja && jt) jt.addEventListener('click', function () {
    var o = ja.classList.toggle('open');
    jt.setAttribute('aria-expanded', o); jt.textContent = o ? 'Hide the 30 days' : 'See all 30 days';
  });

  /* pay in full is the first option and chosen on load (Sean, Dec 5); the click keeps every button line in step */
  var pf = d.querySelector('.tiers button[data-plan="full"]');
  function bq(full) { d.querySelectorAll('.bq').forEach(function (e) { if (e.textContent.indexOf('$') > -1) e.textContent = full ? '$1,500 today' : '$850 today' }) }   /* the header and phone-bar buttons follow the receipt */
  d.querySelectorAll('.tiers button[data-plan]').forEach(function (x) { x.addEventListener('click', function () { bq(x.getAttribute('data-plan') === 'full') }) });
  if (pf) {
    pf.click();
    d.querySelectorAll('[data-btnp]').forEach(function (e) { e.textContent = '$1,500 today' });
    d.querySelectorAll('[data-ctaline]').forEach(function (e) { e.textContent = 'or 2 payments of $850' });
    d.querySelectorAll('[data-payline]').forEach(function (e) { e.textContent = '$1,500 today, in one payment.' });
  }
})(document);
/* the FAQ folds: each question opens its answer (Sean Dec 5: "more compact looking not just spacing"). v9 only; with no
   script every answer simply shows. */
(function (d) {
  var dl = d.querySelector('.faq .qa8');
  if (!dl) return;
  dl.classList.add('fold');
  [].forEach.call(dl.querySelectorAll('div'), function (row, i) {
    var dt = row.querySelector('dt'), dd = row.querySelector('dd');
    if (!dt || !dd) return;
    var b = d.createElement('button');
    b.type = 'button'; b.className = 'qa-b'; b.id = 'qa' + i; b.setAttribute('aria-expanded', 'false'); b.setAttribute('aria-controls', 'qd' + i);
    b.innerHTML = dt.innerHTML + '<i aria-hidden="true"></i>';
    dt.innerHTML = ''; dt.appendChild(b);
    dd.id = 'qd' + i; dd.hidden = true;
    b.addEventListener('click', function () { var o = b.getAttribute('aria-expanded') !== 'true'; b.setAttribute('aria-expanded', o); dd.hidden = !o; });
  });
})(document);
/* January on a laptop: the ground follows the slide in the middle, one of Ana's colours per slide (Sean Dec 5:
   "you can make the background different for each") */
(function (d) {
  var dec = d.querySelector('section[data-dec]');
  if (!dec) return;
  var frs = [].slice.call(dec.querySelectorAll('.fr'));
  function set() { var i = frs.findIndex(function (f) { return f.classList.contains('on') }); if (dec.classList.contains('is-pin') && i > -1) dec.setAttribute('data-wk', i); else dec.removeAttribute('data-wk') }
  var mo = new MutationObserver(set);
  frs.forEach(function (f) { mo.observe(f, { attributes: true, attributeFilter: ['class'] }) });
  mo.observe(dec, { attributes: true, attributeFilter: ['class'] });
  set();
})(document);
