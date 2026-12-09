/* /built-for-you/ : Ana's call (Sean, Dec 9: "make it like a call from ana ... design on page (not on video) around the
   video"). Winnow's concept #1 in tools/offer-art/bfy/PLAN_ANA_CALL_VIDEO.md §3.
   - The card stays hidden until a video is set in assets/bfy-settings.js:
       CALL_MP4     a direct mp4 (for Wistia: the mp4 asset URL from fast.wistia.com/embed/medias/<id>.json), or
       CALL_WISTIA  a Wistia media id. This needs assets/wistia-vsl.js v12 first (a still on every width, the phone frame
                    on desktop, onEnd on every width, time() and stop()); until then a Wistia id alone keeps the card hidden.
     Local preview only: ?callsrc=local plays the edit from tools/film/videos/bfy-call/out/ (never committed).
   - Her still shows at once (never an empty frame). Answer, or a tap on her face, starts her from the top with sound.
   - No "read instead" link or jump (Sean, Dec 9): under her, a quiet cue says the rest is below; people just scroll.
     When she finishes: her still again, "Call ended", and Yes.
   - No ring sound and no vibration, ever. The ring is a soft pulse on Answer, three beats then a rest, only while in
     view and only without reduced motion. "recorded for you" always shows. */
(function(){
  var S = window.BFY || {}, card = document.querySelector('[data-call]');
  if (!card) return;
  var src = S.CALL_MP4 || '';
  var m = location.search.match(/[?&]callsrc=([^&]+)/);
  if (m && m[1] === 'local') src = '../tools/film/videos/bfy-call/out/bfy-call-720.mp4';
  if (!src) return;

  var $ = function(s){ return card.querySelector(s) }, $$ = function(s){ return Array.prototype.slice.call(card.querySelectorAll(s)) };
  var scr = $('[data-call-scr]'), st = $('[data-call-st]'), pre = $('[data-call-pre]'), on = $('[data-call-on]'), end = $('[data-call-end]');
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var v = document.createElement('video');
  v.className = 'ring-v'; v.setAttribute('playsinline', ''); v.setAttribute('webkit-playsinline', ''); v.preload = 'metadata';
  v.src = src; v.setAttribute('aria-label', 'Ana’s call');
  scr.insertBefore(v, scr.firstChild);
  card.hidden = false;
  document.documentElement.classList.add('has-call');

  var mmss = function(t){ t = Math.max(0, Math.round(t || 0)); return Math.floor(t / 60) + ':' + ('0' + t % 60).slice(-2) };
  var len = function(){ return isFinite(v.duration) && v.duration ? mmss(v.duration) : ($('[data-call-len]').textContent || '') };
  v.addEventListener('loadedmetadata', function(){ $$('[data-call-len]').forEach(function(el){ el.textContent = len() }) });

  var started = false;
  function show(state){
    card.setAttribute('data-state', state);
    pre.hidden = state !== 'ring'; on.hidden = state !== 'on' && state !== 'paused'; end.hidden = state !== 'ended';
  }
  function answer(){
    started = true; card.classList.remove('ringing');
    try { v.muted = false; v.volume = 1; if (v.ended || v.currentTime > .3) v.currentTime = 0 } catch (e) {}
    var p = v.play(); if (p && p.catch) p.catch(function(){ started = false; show('ring'); st.textContent = 'is calling about your launch' });
    show('on'); st.textContent = 'On the call with Ana · 0:00';
  }
  v.addEventListener('playing', function(){ card.classList.add('playing'); show('on') });
  v.addEventListener('timeupdate', function(){ if (!v.paused) st.textContent = 'On the call with Ana · ' + mmss(v.currentTime) });
  v.addEventListener('pause', function(){ if (!v.ended && started) { show('paused'); st.textContent = 'Paused · ' + mmss(v.currentTime) + ' · tap her to carry on' } });
  v.addEventListener('ended', function(){
    card.classList.remove('playing'); show('ended'); st.textContent = 'Call ended · ' + len();
    try { if (document.fullscreenElement) document.exitFullscreen() } catch (e) {}
  });

  $$('[data-call-answer]').forEach(function(b){ b.addEventListener('click', function(){
    if (card.getAttribute('data-state') === 'on') { v.pause(); return }
    if (card.getAttribute('data-state') === 'paused') { var p = v.play(); if (p && p.catch) p.catch(function(){}); return }
    answer();
  }) });
  var full = $('[data-call-full]');
  if (full) full.addEventListener('click', function(){
    try { if (v.requestFullscreen) { var r = v.requestFullscreen(); if (r && r.catch) r.catch(function(){}); return } } catch (e) {}
    try { if (v.webkitEnterFullscreen) v.webkitEnterFullscreen() } catch (e) {}
  });

  show('ring');
  /* the ring: a soft pulse on Answer while the card is on screen, never once she's answered */
  if (!still && 'IntersectionObserver' in window) {
    new IntersectionObserver(function(es){ card.classList.toggle('ringing', es[0].isIntersecting && !started) }, {threshold: .35}).observe(card);
  }
})();
