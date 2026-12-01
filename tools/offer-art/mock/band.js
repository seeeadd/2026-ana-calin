// Band pictures: Ana's sunflower symbol and icons (from mock.js's set), then each enlarged screen is scaled to fill the
// painted screen exactly. body[data-ready] tells render-bands.js to shoot.
(async () => {
  if (/[?&]m=1/.test(location.search)) document.body.classList.add('m'); // the phone-width variant
  const idx = await (await fetch('/index.html')).text();
  const i = idx.indexOf('<symbol id="sf"'), j = idx.indexOf('</symbol>', i);
  const js = await (await fetch('/tools/offer-art/mock/mock.js')).text();
  const icons = js.slice(js.indexOf('var ICONS = `') + 13, js.lastIndexOf('`'));
  const sp = document.createElement('div');
  sp.style.cssText = 'position:absolute;width:0;height:0;overflow:hidden';
  sp.innerHTML = '<svg xmlns="http://www.w3.org/2000/svg">' + idx.slice(i, j + 9) + icons + '</svg>';
  document.body.prepend(sp);
  await document.fonts.ready;
  await Promise.all([...document.images].map((im) => (im.complete ? 0 : new Promise((r) => { im.onload = im.onerror = r; }))));
  if (window.beforeZoom) window.beforeZoom();
  for (const scr of document.querySelectorAll('.pdev .scr')) {
    const z = scr.querySelector('.zoom'); const inner = z.firstElementChild;
    const s = scr.clientWidth / inner.offsetWidth;
    z.style.transform = `scale(${s})`;
    scr.dataset.scale = s.toFixed(3);
  }
  await new Promise((r) => setTimeout(r, 120));
  document.body.dataset.ready = 1;
})();
