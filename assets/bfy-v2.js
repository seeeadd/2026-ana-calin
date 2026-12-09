/* /built-for-you/ v2: the order card's list prints in, line by line, the first time the card is on screen
   (Winnow r4: "the order card prints its lines in on view"). Kept apart from assets/bfy.js, which carries the
   checkout wiring. Without this script, or with reduced motion, the list simply shows. */
(function(){
  var card = document.querySelector('.order');
  if (!card || !('IntersectionObserver' in window)) return;
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  card.classList.add('pr');
  var io = new IntersectionObserver(function(es){
    if (es[0].isIntersecting) { card.classList.add('in'); io.disconnect() }
  }, {threshold: .25});
  io.observe(card);
})();
