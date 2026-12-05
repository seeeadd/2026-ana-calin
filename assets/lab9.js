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
