/* the Zoom room on both confirmation pages: copies the link; from 4 hours before a session it moves to the top, from 15
   minutes before it says LIVE; on the VIP page it becomes the Friday room once Day 3 ends. ?now=2026-12-08T17:00:00Z tests it */
(function () {
  var z = document.querySelector('.zj'); if (!z) return;
  var q = new URLSearchParams(location.search).get('now'), off = q ? Date.parse(q) - Date.now() : 0;
  var vip = z.getAttribute('data-vip') === '1', H = 36e5, top = document.querySelector('.cx .cx-prog'), home = z.parentNode, next = z.nextSibling;
  var S = [8, 9, 10].concat(vip ? [11] : []).map(function (d) { return Date.UTC(2026, 11, d, 17, 0) }), E = 1.5 * H;
  var a = z.querySelector('.zj-b'), u = z.querySelector('.zj-u'), h = z.querySelector('h2'), p = z.querySelector('.zj-p'), friday = false;
  function run() {
    var now = Date.now() + off, i = 0; while (i < S.length && now > S[i] + E + H / 2) i++;
    if (i === S.length) { z.hidden = true; return }
    if (S[i] === Date.UTC(2026, 11, 11, 17, 0) && !friday) {
      friday = true; a.href = '/vip-live/'; u.textContent = 'exitplan.howwegrowtoday.com/vip-live';
      h.textContent = 'Your VIP Q&A room'; p.textContent = 'This is a new link, only for VIPs.';
    }
    var soon = now > S[i] - 4 * H, live = now > S[i] - H / 4 && now < S[i] + E;
    z.classList.toggle('is-live', live);
    z.querySelector('.zj-live b').textContent = now < S[i] ? 'STARTING SOON' : 'LIVE NOW';
    if (soon && top && z.nextElementSibling !== top) top.parentNode.insertBefore(z, top);
    else if (!soon && z.parentNode !== home) home.insertBefore(z, next);
  }
  run(); setInterval(run, 20000);
  z.querySelector('.zj-cp').addEventListener('click', function () {
    var b = this, t = 'https://' + u.textContent;
    function ok() { b.textContent = 'Copied'; setTimeout(function () { b.textContent = 'Copy link' }, 1800) }
    if (navigator.clipboard) navigator.clipboard.writeText(t).then(ok, function () { prompt('Copy your link', t) }); else prompt('Copy your link', t);
  });
})();
