/* /built-for-you/ : Ana's call (Sean, Dec 9).
   "make it like a call from ana ... design on page (not on video) around the video"
   "ill have the video autoplay silent here"
   "dont have to make the call ui that solid just make it very light just for the feel not literal"
   "not rather read it. they just have to scroll to see the rest of the page not redirect"
   - The card stays hidden until a video is set in assets/bfy-settings.js: CALL_MP4, a direct mp4 (for Wistia: the mp4
     asset URL from fast.wistia.com/embed/medias/<id>.json). Local preview only: ?callsrc=local plays the edit from
     tools/film/videos/bfy-call/out/ (never committed).
   - Her still shows at once (never an empty frame). While the card is on screen she plays silently, looping, with her
     burned captions; the chip's timer runs. "Tap for sound" (or a tap on her) starts her from the top with sound.
     When she finishes: her still, "Call ended", and the Yes button. Reduced motion: no silent autoplay, the still and
     the pill only. No ring sound, no vibration, no end button, no jump. */
(function(){
  var S = window.BFY || {}, card = document.querySelector('[data-call]');
  if (!card) return;
  var src = S.CALL_MP4 || '';
  var m = location.search.match(/[?&]callsrc=([^&]+)/);
  if (m && m[1] === 'local') src = '../tools/film/videos/bfy-call/out/bfy-call-720.mp4';
  if (!src) return;

  var $ = function(s){ return card.querySelector(s) }, $$ = function(s){ return Array.prototype.slice.call(card.querySelectorAll(s)) };
  var scr = $('[data-call-scr]'), t = $('[data-call-t]');
  var calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var v = document.createElement('video');
  v.className = 'ring-v'; v.muted = true; v.loop = true; v.preload = 'metadata';
  v.setAttribute('muted', ''); v.setAttribute('playsinline', ''); v.setAttribute('webkit-playsinline', '');
  /* Sean, Dec 9: 'video still not playing' (sound, no picture). The video no longer waits invisible for a 'playing' signal:
     it is always shown, with her still as its own poster, so there is no fade-in for a browser to miss. */
  var still = card.querySelector('.ring-still'); if (still) v.poster = still.currentSrc || still.src;
  v.src = src; v.setAttribute('aria-label', 'Ana’s call, with captions');
  /* Wistia first; if it ever fails to load, the copy on this site takes over (S.CALL_MP4_FALLBACK). */
  var fb = S.CALL_MP4_FALLBACK;
  v.addEventListener('error', function(){ if (fb && v.getAttribute('src') !== fb) { v.src = fb; v.load(); quiet() } });
  scr.insertBefore(v, scr.firstChild);
  card.hidden = false;
  document.documentElement.classList.add('has-call');

  var mmss = function(x){ x = Math.max(0, Math.floor(x || 0)); return ('0' + Math.floor(x / 60)).slice(-2) + ':' + ('0' + x % 60).slice(-2) };
  var len = function(){ var d = v.duration; d = isFinite(d) && d ? Math.round(d) : 0; return d ? Math.floor(d / 60) + ':' + ('0' + d % 60).slice(-2) : '1:47' };
  v.addEventListener('loadedmetadata', function(){ $$('[data-call-len]').forEach(function(el){ el.textContent = len() }) });
  /* Sean, Dec 9: "cant see [it] but can hear sound". Her picture shows whenever the video is really moving, whatever an
     earlier play() promise said. */
  v.addEventListener('timeupdate', function(){ t.textContent = mmss(v.currentTime); if (!v.paused) card.classList.add('playing') });
  v.addEventListener('playing', function(){ card.classList.add('playing') });

  var loud = false, seen = false;
  function state(s){
    card.setAttribute('data-state', s);
    $$('[data-call-pre]').forEach(function(el){ el.hidden = s === 'sound' || s === 'ended' });
    $$('[data-call-on]').forEach(function(el){ el.hidden = s !== 'sound' });
    $$('[data-call-end]').forEach(function(el){ el.hidden = s !== 'ended' });
  }
  function quiet(){ /* silent, looping, only while on screen */
    if (loud || calm) return;
    var p = v.play(); if (p && p.catch) p.catch(function(){ if (v.paused) card.classList.remove('playing') });
  }
  function sound(){
    loud = true; v.loop = false;
    try { v.currentTime = 0; v.muted = false; v.volume = 1 } catch (e) {}
    var p = v.play(); if (p && p.catch) p.catch(function(){ loud = false; v.muted = true; v.loop = true; state('quiet') });
    state('sound');
  }
  $$('[data-call-answer]').forEach(function(b){ b.addEventListener('click', function(){
    if (!loud) return sound();
    if (v.paused) { var p = v.play(); if (p && p.catch) p.catch(function(){}) } else v.pause();
  }) });
  v.addEventListener('ended', function(){
    loud = false; card.classList.remove('playing'); state('ended');
    try { if (document.fullscreenElement) document.exitFullscreen() } catch (e) {}
  });
  var full = $('[data-call-full]');
  if (full) full.addEventListener('click', function(){
    try { if (v.requestFullscreen) { var r = v.requestFullscreen(); if (r && r.catch) r.catch(function(){}); return } } catch (e) {}
    try { if (v.webkitEnterFullscreen) v.webkitEnterFullscreen() } catch (e) {}
  });
  /* after "Call ended", the pill and a tap on her start the call again */
  scr.addEventListener('click', function(e){ if (card.getAttribute('data-state') === 'ended' && !e.target.closest('[data-call-answer]')) sound() });

  state('quiet');
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function(es){
      seen = es[0].isIntersecting;
      if (loud) return;
      if (seen && card.getAttribute('data-state') === 'quiet') quiet(); else if (!seen) v.pause();
    }, {threshold: .35}).observe(card);
  } else quiet();
})();
