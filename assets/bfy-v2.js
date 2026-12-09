/* /built-for-you/ v2 and v3: things that move once, the first time they're on screen (Winnow r4 and r5).
   The order card's list prints in line by line; the call sheet fills lane by lane (You, the team, what arrives) and the
   Approve tick draws; the six month tiles fill February to July. Kept apart from assets/bfy.js, which carries the
   checkout wiring. Without this script, or with reduced motion, everything simply shows. */
(function(){
  if (!('IntersectionObserver' in window)) return;
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  function once(el, threshold){
    if (!el) return;
    el.classList.add('pr');
    var io = new IntersectionObserver(function(es){
      if (es[0].isIntersecting) { el.classList.add('in'); io.disconnect() }
    }, {threshold: threshold});
    io.observe(el);
  }
  once(document.querySelector('.order'), .25);
  once(document.querySelector('.sheet'), .15);
  once(document.querySelector('.mo'), .6);
  once(document.querySelector('.roll'), .12);
  once(document.querySelector('.wall'), .2);
})();
