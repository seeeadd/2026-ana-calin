/* Short silent loops (Ana's tiles, the Offer Flow recording): load only when near the screen, play while on screen,
   pause when they leave. Hardened for iPhone (Dec 16): muted and inline are set as properties before play (iOS only
   autoplays a muted, inline video), and if the phone refuses autoplay (Low Power Mode), the first tap anywhere
   starts the loops that are on screen. They play under reduced motion too, like the GIFs they stand in for. */
(function(){
  var vs=[].slice.call(document.querySelectorAll('video.ofv[data-src]'));if(!vs.length)return;
  var blocked=false,onScreen=[];
  function prep(v){v.muted=true;v.defaultMuted=true;v.setAttribute('muted','');v.playsInline=true;v.setAttribute('playsinline','');v.setAttribute('webkit-playsinline','');v.loop=true}
  function load(v){if(!v.getAttribute('src')){prep(v);v.src=v.getAttribute('data-src');try{v.load()}catch(e){}}}
  function play(v){load(v);prep(v);var p;try{p=v.play()}catch(e){blocked=true;return}if(p&&p.catch)p.catch(function(){blocked=true;arm()})}
  var armed=false;function arm(){if(armed)return;armed=true;
    function go(){d.removeEventListener('touchend',go,true);d.removeEventListener('click',go,true);armed=false;
      onScreen.forEach(function(v){var p=v.play();if(p&&p.catch)p.catch(function(){})})}
    var d=document;d.addEventListener('touchend',go,true);d.addEventListener('click',go,true)}
  if(!('IntersectionObserver' in window)){vs.forEach(play);onScreen=vs;return}
  var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target,i=onScreen.indexOf(v);
    if(e.isIntersecting){if(i<0)onScreen.push(v);play(v)}else{if(i>=0)onScreen.splice(i,1);if(!v.paused)v.pause()}})},{rootMargin:'200px 0px',threshold:0});
  vs.forEach(function(v){io.observe(v)});
  document.addEventListener('visibilitychange',function(){if(!document.hidden)onScreen.forEach(function(v){if(v.paused)play(v)})});
})();
