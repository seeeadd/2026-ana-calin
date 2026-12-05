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
