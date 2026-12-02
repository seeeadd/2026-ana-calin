// Band and still pictures: load after mock.js (sprite, icons, OS chrome, embedded pieces). ?m=1 is the phone file.
// When mock.js is ready, place any measured strokes (window.beforeZoom), then set body[data-band-ready].
if (/[?&]m=1/.test(location.search)) document.body.classList.add('m');
(async () => {
  while (!document.body.dataset.ready) await new Promise((r) => setTimeout(r, 30));
  if (window.beforeZoom) window.beforeZoom();
  await new Promise((r) => setTimeout(r, 150));
  document.body.dataset.bandReady = 1;
})();
