/* The Exit Plan replays, the VIP Q&A and the VIP kit: what each page shows at this moment (tools/replays/build.py).
   One clock for everything, from assets/replay-settings.js. A day is, in turn:
     pre      before the live session          frame: "goes live at", a countdown
     live     during the session               frame: "live now", the Zoom button
     wait     after it, before the unlock      frame: "unlocks at 2:30 pm", a countdown
     proc     unlocked, no Wistia id yet       frame: "processing, check back" (the settings are checked every minute)
     ready    unlocked with a video            the player, the place kept, "watching with you"
     expired  free pages only, 48 hours on     the upgrade (VIP while it's on sale, then The Exit Lab)
   ?now=2026-12-09T20:00:00Z tests any moment and keeps ticking from it. */
(function () {
  var d = document, B = d.body, R = window.REPLAY;
  if (!R) return;
  var DAY = +B.getAttribute('data-day') || 0, VIP = B.getAttribute('data-kind') === 'vip', KIT = B.classList.contains('rp-kit');
  var off = 0, qn = new URLSearchParams(location.search).get('now');
  if (qn && !isNaN(Date.parse(qn))) off = Date.parse(qn) - Date.now();
  function now() { return Date.now() + off }
  function T(s) { return Date.parse(s) }
  function $(s, r) { return (r || d).querySelector(s) }
  function $$(s, r) { return [].slice.call((r || d).querySelectorAll(s)) }
  var NY = 'America/New_York', TZ = 'America/New_York';
  try { TZ = Intl.DateTimeFormat().resolvedOptions().timeZone || NY } catch (e) {}
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v) } catch (e) { return null } }

  /* ---- times, in the visitor's city first, New York beside it */
  function fmt(ms, tz, withDay) {
    var o = { hour: 'numeric', minute: '2-digit', timeZone: tz };
    if (withDay) { o.weekday = 'short'; o.month = 'short'; o.day = 'numeric' }
    return new Intl.DateTimeFormat('en-US', o).format(ms).replace(/\s?AM/, ' am').replace(/\s?PM/, ' pm').replace(/^(\w{3}),/, '$1').replace(/, (\d+:)/, ', $1');
  }
  function when(ms) {
    var loc = fmt(ms, TZ, true);
    return TZ === NY ? loc + ' New York time' : loc + ' your time (' + fmt(ms, NY, false) + ' New York)';
  }
  function pad(n) { return (n < 10 ? '0' : '') + n }
  function parts(ms) { ms = Math.max(0, ms); return { d: Math.floor(ms / 864e5), h: Math.floor(ms / 36e5) % 24, m: Math.floor(ms / 6e4) % 60, s: Math.floor(ms / 1e3) % 60, H: Math.floor(ms / 36e5) } }
  function short(ms) { var p = parts(ms); return p.d ? p.d + 'd ' + pad(p.h) + 'h ' + pad(p.m) + 'm' : p.H ? p.H + 'h ' + pad(p.m) + 'm ' + pad(p.s) + 's' : p.m + 'm ' + pad(p.s) + 's' }
  function boxes(ms) {
    var p = parts(ms), a = p.d ? [['d', p.d], ['h', p.h], ['m', p.m], ['s', p.s]] : [['h', p.H], ['m', p.m], ['s', p.s]];
    return a.map(function (x) { return '<span><b>' + pad(x[1]) + '</b><small>' + { d: 'days', h: 'hours', m: 'min', s: 'sec' }[x[0]] + '</small></span>' }).join('');
  }

  /* ---- the state of a day */
  var LIVE = (R.liveMinutes || 90) * 6e4, FREE = (R.freeHours || 48) * 36e5;
  function stateOf(n) {
    var D = R.days[n], t = now(), lv = T(D.live), un = T(D.unlock);
    if (t < lv) return 'pre';
    if (t < lv + LIVE) return 'live';
    if (t < un) return 'wait';
    if (!VIP && t >= un + FREE) return 'expired';
    return vid(D) ? 'ready' : 'proc';
  }
  /* VIP pages play their own copy when one is set (`vipWistia`, downloads on in Wistia); free pages the free copy */
  function vid(D) { return (VIP && D.vipWistia) || D.wistia }
  function key(n) { return 'ep-day' + n + '-' }
  function prog(n) {
    var p = +store(key(n) + 'pos') || 0, du = +store(key(n) + 'dur') || 0;
    return { pos: p, dur: du, pct: du ? Math.min(1, p / du) : 0, done: du && p >= du * .97 }
  }

  /* ---- the list of days: the tracker, the "next" card, the kit rows. Done ticked and small, now big, next faded. */
  function label(n, st, pr) {
    var D = R.days[n], t = now();
    return st === 'live' ? 'Live now'
      : st === 'pre' || st === 'wait' ? 'Opens in ' + short(T(D.unlock) - t)
      : st === 'expired' ? 'Ended'
      : st === 'proc' ? 'Processing'
      : pr.done ? 'Rewatch' : pr.pos > 20 ? 'Resume' : 'Watch';
  }
  /* a ticking clock for a locked day (Sean, Dec 5: "timer per each before they get unlocked for intrigue") */
  function clk(ms) {
    var q = parts(ms), h = '<span class="clk">';
    if (q.d) h += '<b>' + q.d + '</b><i>d</i>';
    return h + '<b>' + pad(q.h) + '</b><i>h</i><b>' + pad(q.m) + '</b><i>m</i><b>' + pad(q.s) + '</b><i>s</i></span>';
  }
  function paintList() {
    $$('[data-ep]').forEach(function (a) {
      var n = +a.getAttribute('data-ep'), st = stateOf(n), D = R.days[n], cur = n === DAY && !KIT && (a.classList.contains('ts') || a.classList.contains('here'));
      var lock = st === 'pre' || st === 'wait', pr = prog(n), lb = label(n, st, pr);
      a.classList.toggle('locked', lock && !cur);
      a.classList.toggle('live', st === 'live');
      a.classList.toggle('expired', st === 'expired');
      a.classList.toggle('proc', st === 'proc');
      a.classList.toggle('done', !lock && !!pr.done && !cur);
      if (lock && !cur) a.setAttribute('aria-disabled', 'true'); else a.removeAttribute('aria-disabled');
      var s = a.querySelector('.ts-st');
      if (s) s.textContent = cur || lb === 'Watch' || lb === 'Rewatch' ? '' : lb;
      var k = a.querySelector('.kr-btn'); if (k) { if (lock) k.innerHTML = 'Opens in ' + clk(T(D.unlock) - now()); else k.textContent = lb }
      var w = a.querySelector('[data-watch]');
      if (w && cur && !lock && st !== 'expired' && st !== 'live') w.textContent = pr.pos > 20 && !pr.done ? Math.round(pr.pct * 100) + '% watched' : 'Playing above';
      else if (w && lock && (a.classList.contains('ep') || a.classList.contains('rp-nx'))) w.innerHTML = 'Opens in ' + clk(T(D.unlock) - now());
      else if (w) w.textContent = lock ? 'Unlocks ' + when(T(D.unlock)) : st === 'live' ? 'Live on Zoom right now' : st === 'expired' ? 'Free window ended' : st === 'proc' ? 'Processing, check back soon' : pr.done ? 'Watched' : pr.pos > 20 ? Math.round(pr.pct * 100) + '% watched · ' + Math.max(1, Math.round((pr.dur - pr.pos) / 60)) + ' min left' : 'Ready when you are';
      /* the pill on the current day says what is true now: not "You're watching" before it opens (Sean, Dec 5) */
      var nw = a.querySelector('.ep-now'); if (nw) nw.textContent = lock ? 'Coming up' : st === 'live' ? 'Live now' : st === 'expired' ? 'Ended' : 'You\u2019re watching';
      var bar = a.querySelector('[data-prog]'); if (bar) { bar.style.width = Math.round(pr.pct * 100) + '%'; bar.parentNode.classList.toggle('zero', !pr.pct) }
      if (VIP && n === 4) qaCard(a, w, k, s);
    });
  }

  /* ---- the VIP Q&A link on every VIP page (Thea, Dec 11: "add vip link everywhere on vip replay"): until the call
     ends, the top bar, the Q&A card, "Yours, as a VIP" and "Take it with you" all go straight to the Zoom room
     (/vip-live/ forwards to it); after the call, the same places lead to its recording */
  function qaSt() { var Q = R.days[4], t = now(); return !Q ? 'none' : t < T(Q.live) ? 'pre' : t < T(Q.live) + LIVE ? 'live' : 'after' }
  function qaRec() { var a = $('a[data-ep="4"]'); return a ? a.getAttribute('data-qa-rec') || a.getAttribute('href') : '' }
  function qaCard(a, w, k, s) {
    if (!a.hasAttribute('data-qa-rec')) a.setAttribute('data-qa-rec', a.getAttribute('href'));
    var qs = qaSt();
    if (qs === 'pre' || qs === 'live') {
      a.setAttribute('href', R.links.vipLive); a.target = '_blank'; a.rel = 'noopener';
      a.classList.remove('locked'); a.removeAttribute('aria-disabled');
      if (w) w.innerHTML = qs === 'live' ? 'Live now · join on Zoom' : 'Join on Zoom · starts in ' + clk(T(R.days[4].live) - now());
      if (k) k.textContent = qs === 'live' ? 'Join now' : 'Join on Zoom';
      if (s) s.textContent = qs === 'live' ? 'Live now' : 'Join on Zoom';
    } else if (a.getAttribute('href') !== a.getAttribute('data-qa-rec')) {
      a.setAttribute('href', a.getAttribute('data-qa-rec')); a.removeAttribute('target'); a.removeAttribute('rel');
    }
  }
  var AR = '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    ZM = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 7.5A2.5 2.5 0 0 1 5.5 5h7A2.5 2.5 0 0 1 15 7.5v9a2.5 2.5 0 0 1-2.5 2.5h-7A2.5 2.5 0 0 1 3 16.5Zm13.5 3 4-2.8c.6-.4 1.5 0 1.5.8v7c0 .8-.9 1.2-1.5.8l-4-2.8Z"/></svg>',
    PL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg>',
    qaLast = '', qaBar = null, qaRes = null, qaHd = null;
  function qaLink(el, href, live) { if (el.getAttribute('href') !== href) el.setAttribute('href', href); if (live) { el.target = '_blank'; el.rel = 'noopener' } else { el.removeAttribute('target'); el.removeAttribute('rel') } }
  function qaHTML(el, h) { if (el.innerHTML !== h) el.innerHTML = h }
  function paintQA() {
    if (!VIP || !R.days[4]) return;
    var Q = R.days[4], qs = qaSt(), t = now(), rec = qaRec(), on = qs === 'pre' || qs === 'live', show = on || (DAY !== 4 && !!rec);
    var tz = TZ === NY ? ' New York' : ' your time';
    /* the bar under the ticker */
    if (!qaBar) {
      var at = $('.kit-sea') || $('main.rp-main');
      if (at) {
        qaBar = d.createElement('div'); qaBar.className = 'rp-w rp-qa-w';
        /* Thea, Dec 11: "make the graphic more realistic instead of just an icon, and a timer, more visible": Ana's real
           Zoom frame (img/real/ana-zoom-live.webp) in a small Zoom window, and the countdown in big boxes */
        qaBar.innerHTML = '<a class="rp-qa" data-qa-bar><span class="qa-win" aria-hidden="true"><span class="qa-chrome"><i></i><i></i><i></i><em>VIP Q&amp;A · Zoom</em></span>'
          + '<span class="qa-shot"><img src="../img/real/ana-zoom-live.webp" alt="" width="640" height="400"><span class="qa-pill"></span><span class="qa-tag">Ana Calin</span><span class="qa-play"></span></span></span>'
          + '<span class="qa-t"><small class="qa-k"></small><b></b><small class="qa-when"></small></span>'
          + '<span class="qa-cd" role="timer"><small class="qa-cd-k"></small><span class="qa-bx"><span><b data-qh></b><small>hours</small></span><span><b data-qm></b><small>min</small></span><span><b data-qs></b><small>sec</small></span></span></span>'
          + '<span class="qa-go"><i class="qa-zm"></i><span class="qa-gl"></span>' + AR + '</span></a>';
        at.parentNode.insertBefore(qaBar, at);
      }
    }
    if (qaBar) {
      qaBar.hidden = !show;
      var a = $('a', qaBar), st4 = stateOf(4);
      a.classList.toggle('live', qs === 'live');
      if (show) {
        qaLink(a, on ? R.links.vipLive : rec, on);
        a.setAttribute('data-st', qs === 'after' ? st4 : qs);
        qaHTML($('.qa-k', a), qs === 'pre' ? 'VIP only · live on Zoom' : qs === 'live' ? '<i class="qa-dot"></i>Live now on Zoom' : 'VIP only · yours for life');
        qaHTML($('.qa-t > b', a), qs === 'pre' ? 'Your VIP Q&amp;A with Ana' : qs === 'live' ? 'The VIP Q&amp;A is live now' : 'The VIP Q&amp;A recording');
        qaHTML($('.qa-when', a), qs === 'pre' ? when(T(Q.live))
          : qs === 'live' ? 'Ana is on Zoom until ' + fmt(T(Q.live) + LIVE, TZ, false) + tz + '. Come in, it\u2019s not too late.'
          : st4 === 'ready' ? 'Ready to watch, any time.' : st4 === 'proc' ? 'Processing. It\u2019s ready here soon.' : 'Unlocks ' + when(T(Q.unlock)) + '.');
        qaHTML($('.qa-pill', a), qs === 'live' ? '<i></i>LIVE' : qs === 'pre' ? 'VIP' : 'REC');
        /* the timer: to the start, then to the end while it's live, then to the recording */
        var to = qs === 'pre' ? T(Q.live) : qs === 'live' ? T(Q.live) + LIVE : st4 === 'wait' ? T(Q.unlock) : 0, cd = $('.qa-cd', a);
        cd.hidden = !to;
        if (to) {
          var q = parts(to - t);
          qaHTML($('.qa-cd-k', a), qs === 'pre' ? 'Starts in' : qs === 'live' ? 'Ends in' : 'Unlocks in');
          qaHTML($('[data-qh]', a), pad(q.H)); qaHTML($('[data-qm]', a), pad(q.m)); qaHTML($('[data-qs]', a), pad(q.s));
          cd.setAttribute('aria-label', $('.qa-cd-k', a).textContent + ' ' + q.H + ' hours ' + q.m + ' minutes');
        }
        qaHTML($('.qa-gl', a), qs === 'pre' ? 'Join on Zoom' : qs === 'live' ? 'Join now' : 'Watch');
        qaHTML($('.qa-zm', a), on ? ZM : PL);
      }
    }
    /* the header: Ana's Zoom photo with the Zoom tile, the timer, beside "Your VIP kit" (Thea, Dec 11: "add on header add visual") */
    var hw = $('.rp-hd .rp-w');
    if (hw && !qaHd) {
      qaHd = d.createElement('a'); qaHd.className = 'rp-hqa'; qaHd.setAttribute('data-qa-hd', '');
      qaHd.innerHTML = '<span class="hq-av"><img src="../img/real/ana-zoom-live.webp" alt="" width="640" height="400"><i class="hq-z"></i></span><span class="hq-t"><b></b><small></small></span>';
      hw.insertBefore(qaHd, $('.rp-kitbtn', hw));
    }
    if (qaHd) {
      qaHd.hidden = !show;
      qaHd.setAttribute('data-st', qs === 'after' ? stateOf(4) : qs);
      if (show) {
        qaLink(qaHd, on ? R.links.vipLive : rec, on);
        var hp = parts((qs === 'pre' ? T(Q.live) : T(Q.live) + LIVE) - t);
        qaHTML($('.hq-z', qaHd), on ? ZM : PL);
        qaHTML($('b', qaHd), qs === 'pre' ? 'VIP Q&amp;A on Zoom' : qs === 'live' ? '<i class="qa-dot"></i>Live now' : 'VIP Q&amp;A');
        qaHTML($('small', qaHd), on ? (qs === 'pre' ? 'Starts in ' : 'Join · ends in ') + '<span>' + pad(hp.H) + ':' + pad(hp.m) + ':' + pad(hp.s) + '</span>' : 'Watch the recording');
        qaHd.setAttribute('aria-label', qs === 'pre' ? 'Join the VIP Q&A on Zoom' : qs === 'live' ? 'The VIP Q&A is live: join on Zoom' : 'Watch the VIP Q&A recording');
      }
    }
    /* "Yours, as a VIP" */
    var res = $('.rp-res');
    if (res && !qaRes) {
      qaRes = d.createElement('a'); qaRes.setAttribute('data-qa-res', '');
      qaRes.innerHTML = '<img src="../img/vip/paint/mini-rev.webp" alt="" width="40" height="50" loading="lazy"><span><b></b><small></small></span>' + AR;
      var h3 = $('h3', res); res.insertBefore(qaRes, h3 ? h3.nextSibling : res.firstChild);
    }
    if (qaRes) {
      qaRes.hidden = !show;
      if (show) {
        qaLink(qaRes, on ? R.links.vipLive : rec, on);
        qaHTML($('b', qaRes), qs === 'pre' ? 'VIP Q&amp;A on Zoom' : qs === 'live' ? 'VIP Q&amp;A · live now' : 'VIP Q&amp;A recording');
        qaHTML($('small', qaRes), qs === 'pre' ? fmt(T(Q.live), TZ, true) + tz : qs === 'live' ? 'Join Ana on Zoom' : 'Yours for life');
      }
    }
    /* "Take it with you": rebuilt when the call starts and ends */
    if (qs !== qaLast) { qaLast = qs; buildTake() }
    var tk = $('[data-qa-take] small'); if (tk && qs === 'pre') qaHTML(tk, 'Starts in ' + short(T(Q.live) - t));
  }
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-ep].locked');
    if (!a) return;
    e.preventDefault();
    a.classList.remove('nope'); void a.offsetWidth; a.classList.add('nope');
  });

  /* ---- the frame */
  var frame = $('[data-frame]'), stBox = $('.fr-state'), vidBox = $('[data-vid]'), expBox = $('[data-expired]'), VIDEO = null, mounted = '', lastSt = '';
  function setText(s, v) { var e = $(s); if (e && e.innerHTML !== v) e.innerHTML = v }
  function paintFrame() {
    if (!frame) return;
    var D = R.days[DAY], st = stateOf(DAY), t = now(), btn = $('[data-fs-btn]');
    stBox.setAttribute('data-state', st);
    frame.classList.toggle('st-on', st !== 'ready');
    stBox.hidden = st === 'ready' || st === 'expired';
    expBox.hidden = st !== 'expired';
    btn.hidden = !(st === 'live' || (DAY === 4 && VIP && st === 'pre'));
    var cd = $('[data-fs-cd]'), bar = $('.fs-bar', stBox);
    if (st === 'proc' && !bar) { bar = d.createElement('div'); bar.className = 'fs-bar'; bar.innerHTML = '<i></i>'; stBox.appendChild(bar) }
    if (st !== 'proc' && bar) bar.remove();
    var name = DAY === 4 ? 'The VIP Q&amp;A' : 'Day ' + DAY;
    if (st === 'pre') {
      setText('[data-fs-k]', 'Coming up · ' + (DAY === 4 ? 'VIP Q&amp;A' : 'Day ' + DAY));
      setText('[data-fs-h]', name + ' goes live soon');
      setText('[data-fs-t]', 'Live on Zoom ' + when(T(D.live)) + '. The replay unlocks here right after.');
      cd.innerHTML = boxes(T(D.live) - t);
      if (DAY === 4) btn.href = R.links.vipLive;
    } else if (st === 'live') {
      setText('[data-fs-k]', '● Live now');
      setText('[data-fs-h]', name + ' is live right now');
      setText('[data-fs-t]', 'Come and join us on Zoom. The replay unlocks here at ' + fmt(T(D.unlock), TZ, false) + (TZ === NY ? '' : ' your time') + '.');
      btn.href = DAY === 4 ? R.links.vipLive : R.links.live;
      cd.innerHTML = '';
    } else if (st === 'wait') {
      setText('[data-fs-k]', 'Just finished live');
      setText('[data-fs-h]', 'The replay unlocks at ' + fmt(T(D.unlock), TZ, false));
      setText('[data-fs-t]', when(T(D.unlock)) + '. Keep this page open: it opens by itself.');
      cd.innerHTML = boxes(T(D.unlock) - t);
    } else if (st === 'proc') {
      setText('[data-fs-k]', 'Processing');
      setText('[data-fs-h]', 'Your replay is still processing');
      setText('[data-fs-t]', 'We just uploaded it, and it takes a few minutes to be ready. Check back soon. This page checks again every minute and plays it as soon as it’s in.');
      cd.innerHTML = '';
    } else if (st === 'ready') {
      cd.innerHTML = '';
      if (mounted !== vid(D)) mount(vid(D));
    } else if (st === 'expired') {
      if (VIDEO) try { VIDEO.pause() } catch (e) {}
      var eb = $('[data-exp-btn]'), et = $('[data-exp-t]');
      if (t < T(R.vipClose)) { et.textContent = 'VIP keeps all three recordings for life, plus the VIP Q&A and its recording. $67, once.'; eb.hidden = false; eb.href = R.links.vip; eb.firstChild.nodeValue = 'Keep every recording with VIP' }
      else if (t < T(R.doorsClose)) { et.textContent = 'Every Exit Plan recording comes with The Exit Lab, my 30 days with you from Jan 5. Rewatch any part, any time.'; eb.hidden = false; eb.href = R.links.program; eb.firstChild.nodeValue = 'See The Exit Lab' }
      else { et.textContent = 'Thank you for watching. I hope it helped.'; eb.hidden = true }
    }
    if (st !== lastSt) {
      var tk = $('[data-here]'); if (tk) tk.hidden = st !== 'ready';
      var tb = $('[data-tick]'); if (tb) { tb.hidden = st === 'expired'; buildTick(st) }
      var nt = $('.rp-note'); if (nt) nt.hidden = st !== 'ready';
      var rc = $('[data-rec]'); if (rc) rc.textContent = st === 'pre' ? 'live on Zoom' : st === 'live' ? 'live on Zoom now' : 'recorded live';
      lastSt = st;
    }
  }

  /* ---- Wistia: the player, the place kept, the Exit Lab card at its moment */
  function load(src) { var s = d.createElement('script'); s.src = src; s.async = true; d.head.appendChild(s) }
  function mount(id) {
    mounted = id;
    vidBox.hidden = false;
    vidBox.innerHTML = '<div class="wistia_embed wistia_async_' + id + ' playsinline=true resumable=false playerColor=1A1412 fitStrategy=contain" style="width:100%;height:100%"></div>';
    load('https://fast.wistia.com/embed/medias/' + id + '.jsonp');
    load('https://fast.wistia.com/assets/external/E-v1.js');
    window._wq = window._wq || [];
    var still = R.days[DAY] && R.days[DAY].still;   /* our own thumbnail (Sean, Dec 9), not Wistia's */
    if (still) window._wq.push({ id: id, options: { stillUrl: new URL(still, location.href).href } });
    window._wq.push({ id: id, onReady: function (v) {
      VIDEO = v;
      var k = key(DAY), pos = +store(k + 'pos') || 0, du = v.duration();
      if (du) { store(k + 'dur', du); var dd = $('[data-dur]'); if (dd) { dd.hidden = false; dd.textContent = (du >= 3600 ? Math.floor(du / 3600) + 'h ' : '') + Math.round((du % 3600) / 60) + 'm' } }
      if (pos > 20 && pos < du - 20) { v.time(pos); var sv = $('[data-saved]'); if (sv) { sv.hidden = false; sv.textContent = 'Picking up where you left off.' } }
      var rs = $('[data-restart]'); if (rs) { rs.hidden = false; rs.onclick = function () { v.time(0); v.play() } }
      v.bind('secondchange', function (s) { store(k + 'pos', s); reveal(s) });
      v.bind('end', function () { store(k + 'pos', v.duration()) });
      v.bind('play', function () { if (stateOf(DAY) === 'expired') v.pause() });
    } });
  }
  /* ---- VIP: take it with you, from the settings (each card only once its link is set) */
  function buildTake() {
    var box = $('[data-take]'), D = R.days[DAY]; if (!box || !VIP || !D) return;
    var I = { kit: '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3.5 17.5a1.4 1.4 0 0 0 2 2l5.8-5.8a4 4 0 0 0 5.4-5.4l-2.6 2.6-2-2z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/>',
      ai: '<path d="M12 3l1.8 4.9L18.7 9.7 13.8 11.5 12 16.4 10.2 11.5 5.3 9.7 10.2 7.9z M18.5 15l.8 2.2 2.2.8-2.2.8-.8 2.2-.8-2.2-2.2-.8 2.2-.8z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/>',
      doc: '<path d="M7 3h7l4 4v13a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z M14 3v4h4 M9 12h6 M9 16h6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round" stroke-linecap="round"/>',
      zoom: '<rect x="3" y="6.5" width="12.5" height="11" rx="2.4" fill="none" stroke="currentColor" stroke-width="1.9"/><path d="m15.5 10.6 5-3v8.8l-5-3z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/>',
      play: '<circle cx="12" cy="12" r="8.6" fill="none" stroke="currentColor" stroke-width="1.9"/><path d="m10.2 8.6 5.2 3.4-5.2 3.4z" fill="currentColor"/>' },
      GO = { ext: '<path d="M14 4h6v6 M20 4l-9 9 M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>',
      dl: '<path d="M12 4v11 M7 10l5 5 5-5 M5 20h14" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>',
      go: '<path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>' };
    var C = [], qs = qaSt(), rec = qaRec();
    if (qs === 'pre' || qs === 'live') C.push([R.links.vipLive, 'zoom', qs === 'live' ? 'VIP Q&amp;A · live now' : 'Join the VIP Q&amp;A', qs === 'live' ? 'Join Ana on Zoom' : 'Starts in ' + short(T(R.days[4].live) - now()), 'ext', false, true, 'qa']);
    else if (qs === 'after' && DAY !== 4 && rec) C.push([rec, 'play', 'VIP Q&amp;A recording', 'Yours for life', 'go', false, false, 'qa']);
    if (R.links.vipKit) C.push([R.links.vipKit, 'kit', 'Your VIP kit', 'Worksheets & tools', 'ext', false]);
    if (D.transcript) C.push([D.transcript, 'doc', 'Day ' + DAY + ' transcript', 'Full session', 'dl', true]);
    if (D.slides) C.push([D.slides, 'doc', 'Day ' + DAY + ' slides', /canva/.test(D.slides) ? 'Open in Canva' : 'Download', /canva/.test(D.slides) ? 'ext' : 'dl', !/canva/.test(D.slides)]);
    if (DAY > 3) C = C.filter(function (c) { return c[1] === 'kit' || c[7] === 'qa' || D.transcript === c[0] });
    if (R.links.heysevo) C.push([R.links.heysevo, 'ai', 'HeySevo Pro, free 48h', 'Ana AI Coach included', 'ext', false]);
    $('[data-take-row]', box).innerHTML = C.map(function (c) {
      return '<a class="tk-c' + (c[7] === 'qa' ? ' tk-qa' : '') + '" href="' + c[0] + '"' + (c[7] === 'qa' ? ' data-qa-take' : '') + (c[5] ? ' download' : c[6] || (c[4] === 'ext' && /^http/.test(c[0])) ? ' target="_blank" rel="noopener"' : '') + '>' + (c[7] === 'qa' ? '<span class="tk-ic tk-ana" aria-hidden="true"><img src="../img/real/ana-zoom-live.webp" alt="" width="640" height="400"><i>' + I[c[1]].replace(/^/, '<svg viewBox="0 0 24 24">') + '</svg></i></span>' : '<span class="tk-ic" aria-hidden="true"><svg viewBox="0 0 24 24">' + I[c[1]] + '</svg></span>') + '<span class="tk-b"><b>' + c[2] + '</b><small>' + c[3] + '</small></span><svg class="tk-go" viewBox="0 0 24 24" aria-hidden="true">' + GO[c[4]] + '</svg></a>' }).join('');
    box.hidden = !C.length;
  }
  buildTake();

  /* chapter times: jump the video there (and bring it into view) */
  d.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-seek]'); if (!b || !VIDEO) return;
    VIDEO.time(+b.getAttribute('data-seek')); VIDEO.play(); frame.scrollIntoView({behavior: reduce ? 'auto' : 'smooth', block: 'center'});
  });
  var offer = $('[data-offer][data-reveal]');
  function reveal(s) {
    if (!offer || !offer.hidden) return;
    var at = (R.offerAt || {})[DAY];
    if (store('ep-offer-' + DAY) === '1' || (at && s >= at)) {
      offer.hidden = false; store('ep-offer-' + DAY, '1');
      if (!reduce && s) offer.classList.add('pop');
    }
  }
  reveal(0);

  /* ---- the strip, the fact line, the side cards */
  function paintStrip() {
    var t = now(), D = R.days[DAY];
    if (!VIP && D) {
      var st = stateOf(DAY), end = T(D.unlock) + FREE, el = $('[data-acc]');
      el.classList.toggle('ended', st === 'expired');
      el.textContent = st === 'expired' ? 'Free access ended'
        : st === 'ready' || st === 'proc' ? 'Free replay · ' + short(end - t) + ' left'
        : 'Free for 48 hours after it unlocks';
    }
    var cd = $('[data-cd]');
    if (cd && !VIP && D) {
      var cst = stateOf(DAY), cend = T(D.unlock) + FREE, on = cst === 'ready' || cst === 'proc';
      cd.hidden = !on; $('[data-acc]').hidden = on;
      if (on) {
        var q = parts(cend - t);
        $('[data-cd-h]', cd).textContent = pad(q.H); $('[data-cd-m]', cd).textContent = pad(q.m); $('[data-cd-s]', cd).textContent = pad(q.s);
        $('[data-cd-at]', cd).textContent = 'Ends ' + when(cend);
        cd.classList.toggle('soon', cend - t < 6 * 36e5);
      }
    }
    $$('[data-close-cd]').forEach(function (e) { e.textContent = short(T(R.doorsClose) - t) });
    $$('[data-offer]').forEach(function (e) { if (t >= T(R.doorsClose)) e.hidden = true });
    var vu = $('[data-vipup]');
    $$('[data-tick-vip]').forEach(function (e) { e.textContent = short(T(R.vipClose) - t) });
    if (vu) { var open = t < T(R.vipClose); vu.hidden = !open; if (open) $('[data-vipclose-cd]', vu).textContent = short(T(R.vipClose) - t) }
    $$('[data-qa-live]').forEach(function (e) { e.hidden = t >= T(R.days[4].live) + LIVE });
    var qw = $('[data-qa-when]'); if (qw) qw.textContent = when(T(R.days[4].live));
  }

  /* ---- the kit, on Jay's vault layout (Sean, Dec 5): the feature card shows the one to watch now (resume first, then the
     next ready one, else Day 1), progress counts what is watched, the filters show a slice of the replays */
  function paintSpot() {
    var list = $('[data-kit]'); if (!list) return;
    var pick = 0, ready = 0, done = 0, started = 0;
    [1, 2, 3, 4].forEach(function (n) { var st = stateOf(n), p = prog(n); if (st === 'ready') ready++; if (p.done) done++; if (p.pos > 20) started++; if (st === 'ready' && p.pos > 20 && !p.done && !pick) pick = n });
    if (!pick) [1, 2, 3, 4].some(function (n) { if (stateOf(n) === 'ready' && !prog(n).done) { pick = n; return true } });
    if (!pick) [1, 2, 3, 4].some(function (n) { if (stateOf(n) !== 'ready') { pick = n; return true } });
    if (!pick) pick = 1;
    var card = $('.kv-c[data-ep="' + pick + '"]', list), f = $('[data-feat]'), pr = prog(pick), st = stateOf(pick);
    if (card && f) {
      f.href = card.getAttribute('href');
      $('[data-feat-th]', f).style.backgroundImage = $('.kr-th', card).style.backgroundImage;
      $('[data-feat-b]', f).innerHTML = card.getAttribute('data-b');
      $('[data-feat-d]', f).textContent = card.getAttribute('data-d');
      $('[data-feat-t]', f).textContent = card.getAttribute('data-t');
      $('[data-feat-p]', f).textContent = card.getAttribute('data-p');
      $('[data-feat-k]', f).textContent = pr.pos > 20 && !pr.done ? 'Continue watching' : started ? 'Up next' : 'Start here';
      var lb = label(pick, st, pr);
      $('[data-feat-go]', f).textContent = lb === 'Watch' ? 'Start watching' : lb === 'Resume' ? 'Resume where you left off' : lb;
      f.classList.toggle('locked', st !== 'ready');
      f.style.setProperty('--c', card.style.getPropertyValue('--c'));
    }
    [1, 2, 3, 4].forEach(function (n) {
      var p = prog(n), c = $('.kv-c[data-ep="' + n + '"]', list), sg = $('[data-kv-seg="' + n + '"]');
      if (c) c.setAttribute('data-s', p.done ? 'done' : p.pos > 20 ? 'prog' : 'new');
      if (sg) sg.style.width = Math.round((p.done ? 1 : p.pct) * 100) + '%';
    });
    var dn = $('[data-kv-done]'); if (dn) dn.textContent = done;
    var nt = $('[data-kv-note]'); if (nt) nt.textContent = done === 4 ? 'All four watched. They stay here for life.' : started ? 'Pick up where you left off, any time.' : 'No rush. Start wherever you like.';
    var c = $('[data-kit-count]'); if (c) c.textContent = ready + ' of 4 ready';
  }
  d.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.kv-fl button'); if (!b) return;
    $$('.kv-fl button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false') });
    var g = $('[data-kit]'); if (g) g.setAttribute('data-f', b.getAttribute('data-f'));
  });

  /* ---- "watching with you" (Sean's call, Dec 5, after Jay's pages): a number that drifts inside a range, one name at a time */
  var W = R.watching || {}, n = W.start || 168, ni = 0, line = $('[data-here-line]');
  var says = [' is watching with you', ' just came in', ' pressed play', ' is here too'];
  function paintW() { $$('.wc').forEach(function (e) { e.textContent = n }) }
  function drift() {
    setTimeout(function () {
      n += Math.floor(Math.random() * 9) - 4;
      if (n < W.lo) n = W.lo + Math.floor(Math.random() * 6);
      if (n > W.hi) n = W.hi - Math.floor(Math.random() * 6);
      paintW(); drift();
    }, 2200 + Math.random() * 3200);
  }
  function nameLine() {
    var names = W.names || []; if (!line || !names.length) return;
    line.classList.add('out');
    setTimeout(function () { line.textContent = names[ni % names.length] + says[ni % says.length]; ni++; line.classList.remove('out') }, reduce ? 0 : 500);
  }
  /* the ticker under the header (Sean, Dec 5: "add the ticker too", after Jay's): names and the count run past,
     twice over so the loop is seamless */
  var track = $('[data-tick-track]');
  /* Sean (Dec 5, "where's the ticker?"): it runs from today, not only once the replay is open; the lines fit the moment */
  function buildTick(st) {
    if (!track || !(W.names || []).length) return;
    var DT = { 1: 'Tue Dec 8', 2: 'Wed Dec 9', 3: 'Thu Dec 10', 4: 'Fri Dec 11' }, tn = now(), nx = R.days[DAY + 1];
    var soon = st === 'pre' || st === 'live' || st === 'wait' || st === 'proc';
    var cnt = st === 'pre' ? ' waiting for Day ' + (DAY === 4 ? 'the Q&amp;A' : DAY) : soon ? ' waiting for the replay' : ' watching with you';
    var ss = soon ? [' is here too', ' just came in', ' is waiting too'] : says;
    var bits = [], nm = W.names;
    for (var i = 0; i < nm.length; i++) {
      if (i % 3 === 0) bits.push('<span><b class="wc">' + n + '</b>' + cnt + '</span>');
      bits.push('<span>' + nm[i] + ss[(i + 1) % ss.length] + '</span>');
    }
    /* true lines between them (Winnow): when it is or was live, what opens next, when VIP closes */
    var lv = st === 'pre' ? (DAY === 4 ? 'VIP Q&amp;A' : 'Day ' + DAY) + ' is live on Zoom ' + DT[DAY] + ', 12:00 pm New York'
           : st === 'live' ? 'Live on Zoom right now' : st === 'wait' || st === 'proc' ? 'The replay unlocks here soon' : 'Recorded live on Zoom, ' + DT[DAY];
    bits.splice(2, 0, '<span>' + lv + '</span>');
    if (!soon && nx && DAY < 3 && tn < T(nx.unlock)) bits.splice(5, 0, '<span>Day ' + (DAY + 1) + ' opens ' + DT[DAY + 1] + '</span>');
    if (!VIP && tn < T(R.vipClose)) bits.push('<span>VIP closes in <b data-tick-vip>' + short(T(R.vipClose) - tn) + '</b></span>');
    track.innerHTML = '<div>' + bits.join('') + '</div><div>' + bits.join('') + '</div>';
    paintW();
  }
  if ((W.names || []).length) { paintW(); drift(); nameLine(); setInterval(nameLine, 5200) }

  /* ---- the table, the slides and the highlight arrive as they come into view */
  var seen = $$('.vt, .rp-slides, .rp-keep, .rp-vipup');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target) } }) }, { threshold: .35 });
    seen.forEach(function (e) { io.observe(e) });
  } else seen.forEach(function (e) { e.classList.add('in') });

  /* ---- while a replay is processing, read the settings again each minute, so it plays as soon as its id is in */
  var lastPoll = 0;
  function poll() {
    if (Date.now() - lastPoll < 6e4) return;
    lastPoll = Date.now();
    var s = d.createElement('script'); s.src = '../assets/replay-settings.js?t=' + Date.now();
    s.onload = function () { R = window.REPLAY; s.remove(); tick() };
    d.head.appendChild(s);
  }

  function tick() {
    paintFrame(); paintList(); paintStrip(); paintSpot(); paintQA();
    var wanting = KIT ? [1, 2, 3, 4].some(function (x) { return stateOf(x) === 'proc' }) : (DAY && stateOf(DAY) === 'proc');
    if (wanting) poll();
  }
  lastPoll = Date.now();
  tick(); setInterval(tick, 1000);
  d.addEventListener('visibilitychange', function () { if (!d.hidden) tick() });
})();
