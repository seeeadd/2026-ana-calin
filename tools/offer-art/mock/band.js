// Band pictures: load after mock.js (sprite, icons, OS chrome). Once mock.js is ready, place any measured strokes
// (window.beforeZoom), scale each enlarged screen to fill the painted screen exactly, then set body[data-band-ready].
(async () => {
  if (/[?&]m=1/.test(location.search)) document.body.classList.add('m'); // the phone-width variant
  while (!document.body.dataset.ready) await new Promise((r) => setTimeout(r, 30));
  if (window.beforeZoom) window.beforeZoom();
  for (const scr of document.querySelectorAll('.pdev .scr')) {
    const z = scr.querySelector('.zoom'); const inner = z.firstElementChild;
    const s = scr.clientWidth / inner.offsetWidth;
    z.style.transform = `scale(${s})`;
    scr.dataset.scale = s.toFixed(3);
  }
  await new Promise((r) => setTimeout(r, 120));
  document.body.dataset.bandReady = 1;
})();
