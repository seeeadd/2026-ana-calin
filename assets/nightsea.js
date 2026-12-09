/* The night sea behind the Built For You hero, the band and the order section.
   Sean, Dec 9: the stripes "look like a curtain ... make it look more like a sea".
   A canvas: sky above a horizon just under the moon, wave crests that grow toward the viewer
   (so the water has depth, not stripes), and a moonlight path of glitter under the moon.
   Sean, Dec 9: "put the night sea on the band and order sections too". Those are open water
   (data-nsea="open"): no sky and no second moon, the section's own colour shows through, the moonlight
   path comes down from above at data-mx (0 to 1 across).
   Winnow r4 (Dec 9): the order section's sea fades out over 200px at the top and 160px at the bottom.
   Pauses off screen; one still frame for reduced motion. */
(function () {
  [].forEach.call(document.querySelectorAll('canvas[data-nsea]'), sea);
  function sea(cv) {
  if (!cv.getContext) return;
  var host = cv.parentElement, ctx = cv.getContext('2d');
  var open = cv.getAttribute('data-nsea') === 'open', fx = parseFloat(cv.getAttribute('data-mx')) || 0.8;
  // Winnow r4: open water can fade out at its top and bottom (data-fade, data-fade-b in px), so no hard seams
  var fT = parseFloat(cv.getAttribute('data-fade')) || 0, fB = parseFloat(cv.getAttribute('data-fade-b')) || fT;
  var moonEl = open ? null : host.querySelector('.hero-moon');
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var W = 0, H = 0, hz = 0, mx = 0, crests = [], glit = [], stars = [], raf = 0, on = true, t0 = performance.now();

  function rnd(a, b) { return a + Math.random() * (b - a) }
  function gauss() { var u = 0, v = 0; while (!u) u = Math.random(); while (!v) v = Math.random(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v) }

  function setup() {
    var r = host.getBoundingClientRect(), dpr = Math.min(window.devicePixelRatio || 1, 1.5);
    W = Math.round(r.width); H = Math.round(r.height);
    if (!W || !H) return;
    cv.width = W * dpr; cv.height = H * dpr; cv.style.width = W + 'px'; cv.style.height = H + 'px';
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    var m = moonEl && moonEl.getBoundingClientRect();
    if (m && m.width) { mx = m.left - r.left + m.width / 2; hz = m.bottom - r.top - m.height * 0.22 }
    else { mx = W * fx; hz = open ? -H * 0.25 : 150 }
    mx = Math.min(Math.max(mx, 40), W - 20);
    var sea = H - hz, k = W / 1440, n = Math.min(1100, Math.round(W * sea / 1700));
    crests = []; glit = []; stars = [];
    for (var i = 0; i < n; i++) {
      var d = Math.pow(Math.random(), 1.7);                 // 0 at the horizon, 1 at the bottom
      var s = 0.12 + 0.88 * d;
      crests.push({ x: rnd(0, W), d: d, s: s, L: rnd(8, 34) * s * Math.max(k, 0.55) + 3, v: rnd(3, 9) * s,
        w: rnd(0.5, 1.4), p: rnd(0, 6.28), a: rnd(0.09, 0.22) + 0.16 * s, c: rnd(0.08, 0.2) });
    }
    var g = Math.round(Math.min(700, 220 + sea * 0.5));
    for (i = 0; i < g; i++) {
      var dd = Math.pow(Math.random(), 1.35);
      glit.push({ d: dd, o: gauss() * 0.45, L: rnd(4, 16) * (0.25 + dd) * Math.max(k, 0.6) + 2,
        w: rnd(1.6, 4.2), p: rnd(0, 6.28), a: rnd(0.35, 0.9) });
    }
    if (!open && hz > 50) for (i = 0; i < Math.round(W / 22); i++)
      stars.push({ x: rnd(0, W), y: rnd(4, hz - 14), r: rnd(0.5, 1.3), w: rnd(0.4, 1.4), p: rnd(0, 6.28), a: rnd(0.2, 0.7) });
  }

  function edge(y) { if (!open) return 1; var e = Math.min(y, H - y) / 90; return e >= 1 ? 1 : e < 0 ? 0 : e * e * (3 - 2 * e) }

  function frame(now) {
    var t = (now - t0) / 1000, sea = H - hz;
    if (open) {
      ctx.clearRect(0, 0, W, H);
      var ocw = Math.max(90, W * 0.12), osy = Math.max(1, H * 0.9 / ocw);
      ctx.save(); ctx.translate(mx, 0); ctx.scale(1, osy);
      var oc = ctx.createRadialGradient(0, 0, 0, 0, 0, ocw);
      oc.addColorStop(0, 'rgba(255,230,155,.10)'); oc.addColorStop(0.5, 'rgba(255,224,140,.04)'); oc.addColorStop(1, 'rgba(255,224,140,0)');
      ctx.fillStyle = oc; ctx.fillRect(-ocw, 0, ocw * 2, ocw); ctx.restore();
    } else {
    // sky
    var sky = ctx.createLinearGradient(0, 0, 0, hz);
    sky.addColorStop(0, '#061428'); sky.addColorStop(1, '#14335F');
    ctx.fillStyle = sky; ctx.fillRect(0, 0, W, hz + 1);
    // water: lighter haze at the horizon, deep navy toward the viewer
    var wt = ctx.createLinearGradient(0, hz, 0, H);
    wt.addColorStop(0, '#14335F'); wt.addColorStop(0.18, '#102D57'); wt.addColorStop(1, '#0B2140');
    ctx.fillStyle = wt; ctx.fillRect(0, hz, W, sea);
    // the moon's glow on the water
    var mg = ctx.createRadialGradient(mx, hz, 0, mx, hz, Math.max(W * 0.38, 260));
    mg.addColorStop(0, 'rgba(255,226,140,.16)'); mg.addColorStop(0.5, 'rgba(255,214,110,.05)'); mg.addColorStop(1, 'rgba(255,214,110,0)');
    ctx.fillStyle = mg; ctx.fillRect(0, hz, W, sea);
    // the horizon line, soft
    // Winnow r3: the line must not cut through the headline, so it lives only on the moon's side, and not on phones
    if (W > 640) for (var ri = -3; ri <= 4; ri++) {
      var wgt = Math.max(0, 1 - Math.abs(ri - 0.5) / 4), hg = ctx.createLinearGradient(0, 0, W, 0);
      hg.addColorStop(0, 'rgba(150,195,245,0)'); hg.addColorStop(0.55, 'rgba(150,195,245,0)'); hg.addColorStop(0.78, 'rgba(150,195,245,' + (0.22 * wgt).toFixed(3) + ')'); hg.addColorStop(1, 'rgba(150,195,245,' + (0.22 * wgt).toFixed(3) + ')');
      ctx.fillStyle = hg; ctx.fillRect(0, hz + ri, W, 1);
    }
    // the moon's reflection: a soft column of light down the water
    var cw = Math.max(80, W * 0.11), sy = Math.max(1, sea * 0.75 / cw);
    ctx.save(); ctx.translate(mx, hz); ctx.scale(1, sy);
    var col = ctx.createRadialGradient(0, 0, 0, 0, 0, cw);
    col.addColorStop(0, 'rgba(255,230,155,.16)'); col.addColorStop(0.45, 'rgba(255,224,140,.07)'); col.addColorStop(1, 'rgba(255,224,140,0)');
    ctx.fillStyle = col; ctx.fillRect(-cw, 0, cw * 2, cw); ctx.restore();
    }
    // stars
    for (var i = 0; i < stars.length; i++) {
      var st = stars[i], sa = st.a * (0.55 + 0.45 * Math.sin(t * st.w + st.p));
      ctx.fillStyle = 'rgba(255,248,230,' + sa.toFixed(3) + ')';
      ctx.beginPath(); ctx.arc(st.x, st.y, st.r, 0, 6.283); ctx.fill();
    }
    // wave crests: little arcs, small and dense far away, longer and brighter near
    ctx.lineCap = 'round';
    for (i = 0; i < crests.length; i++) {
      var c = crests[i], y = hz + 3 + c.d * (sea - 3);
      if (y < -10 || y > H + 10) continue;
      var x = ((c.x - t * c.v) % (W + 60) + W + 60) % (W + 60) - 30;
      var f = Math.sin(t * c.w + c.p), a = c.a * (0.25 + 0.75 * f * f) * edge(y);
      var pw = 16 + c.d * W * 0.16, dx = Math.abs(x - mx) / pw, moon = dx < 1.6 ? Math.pow(Math.max(0, 1 - dx / 1.6), 1.5) * (open ? 0.55 : 1) : 0;
      ctx.strokeStyle = moon > 0.05
        ? 'rgba(255,' + Math.round(222 + 20 * moon) + ',' + Math.round(160 + 40 * moon) + ',' + Math.min(0.95, a + moon * 0.55).toFixed(3) + ')'
        : 'rgba(175,208,250,' + a.toFixed(3) + ')';
      ctx.lineWidth = 0.6 + 1.3 * c.s;
      var h2 = c.L / 2, lift = c.L * c.c;
      ctx.beginPath(); ctx.moveTo(x - h2, y); ctx.quadraticCurveTo(x, y - lift, x + h2, y); ctx.stroke();
    }
    // the moonlight path: glitter that flickers fast, widening toward the viewer
    for (i = 0; i < glit.length; i++) {
      var g = glit[i], gy = hz + 2 + g.d * (sea - 2), gw = 16 + g.d * W * 0.16;
      var gx = mx + g.o * gw + Math.sin(t * 0.6 + g.p) * 3;
      if (gy < -10 || gy > H + 10) continue;
      var ff = Math.sin(t * g.w + g.p), ga = g.a * Math.max(0, ff) * (1 - Math.min(1, Math.abs(g.o) / 1.4)) * (1 - g.d * 0.3) * edge(gy) * (open ? 0.5 : 1);
      if (ga < 0.02) continue;
      ctx.strokeStyle = 'rgba(255,240,196,' + ga.toFixed(3) + ')';
      ctx.lineWidth = 0.8 + 1.6 * g.d;
      ctx.beginPath(); ctx.moveTo(gx - g.L / 2, gy); ctx.lineTo(gx + g.L / 2, gy); ctx.stroke();
    }
    fade();
  }

  // erase toward the section's top and bottom edges: the section's own navy shows through, with no line
  function fade() {
    if (!open || !(fT || fB)) return;
    ctx.save(); ctx.globalCompositeOperation = 'destination-out';
    if (fT) { var gt = ctx.createLinearGradient(0, 0, 0, fT); gt.addColorStop(0, 'rgba(0,0,0,1)'); gt.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = gt; ctx.fillRect(0, 0, W, fT) }
    if (fB) { var gb = ctx.createLinearGradient(0, H - fB, 0, H); gb.addColorStop(0, 'rgba(0,0,0,0)'); gb.addColorStop(1, 'rgba(0,0,0,1)'); ctx.fillStyle = gb; ctx.fillRect(0, H - fB, W, fB) }
    ctx.restore();
  }

  function loop(now) { frame(now); raf = on ? requestAnimationFrame(loop) : 0 }
  function start() { if (!still && !raf && on) raf = requestAnimationFrame(loop) }

  setup(); frame(t0 + 4000); start();
  var rt = 0;
  window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { setup(); frame(performance.now()) }, 120) });
  if (window.ResizeObserver) new ResizeObserver(function () { clearTimeout(rt); rt = setTimeout(function () { setup(); frame(performance.now()) }, 120) }).observe(host);
  if ('IntersectionObserver' in window) new IntersectionObserver(function (es) {
    on = es[0].isIntersecting; if (on) start(); else if (raf) { cancelAnimationFrame(raf); raf = 0 }
  }).observe(host);
  }
})();
