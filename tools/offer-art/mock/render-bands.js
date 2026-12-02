// Band pictures for "Everything inside" bands 01 to 03.
//   NODE_PATH=$HOME/AnaVideo/work/node_modules node tools/offer-art/mock/render-bands.js [01 02 03]
// Writes img/lab/band-0N.webp (1600 x 1000) and img/lab/band-0N-m.webp (a tight portrait crop of the screen for phones, set per band in data-m),
// plus PNG copies in out/bands/ for review. Needs the local server on :8767.
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const root = path.resolve(__dirname, '../../..');
const outPng = path.join(__dirname, 'out', 'bands');
fs.mkdirSync(outPng, { recursive: true });
let ids = process.argv.slice(2);
if (!ids.length) ids = ['01', '02', '03'];
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 1 });
  p.on('pageerror', (e) => console.log('pageerror', e.message));
  for (const id of ids) {
    await p.goto(`http://localhost:8767/tools/offer-art/mock/band-${id}.html?${Date.now()}`, { waitUntil: 'networkidle' });
    await p.waitForSelector('body[data-band-ready]', { timeout: 20000 });
    await p.waitForTimeout(200);
    const full = path.join(outPng, `band-${id}.png`);
    await p.locator('#band').screenshot({ path: full });
    await p.goto(`http://localhost:8767/tools/offer-art/mock/band-${id}.html?m=1&${Date.now()}`, { waitUntil: 'networkidle' });
    await p.waitForSelector('body[data-band-ready]', { timeout: 20000 });
    await p.waitForTimeout(200);
    const crop = await p.evaluate(() => { const c = document.querySelector('#band').dataset.m.split(',').map(Number); return { x: c[0], y: c[1], width: c[2] || 800, height: c[3] || 1000 }; });
    const mob = path.join(outPng, `band-${id}-m.png`);
    await p.screenshot({ path: mob, clip: crop });
    const scale = await p.$eval('.pdev .scr', (s) => s.dataset.scale);
    for (const [src, dst] of [[full, `band-${id}.webp`], [mob, `band-${id}-m.webp`]]) {
      execFileSync('python3', ['-c', `from PIL import Image;Image.open('${src}').convert('RGB').save('${path.join(root, 'img', 'lab', dst)}','WEBP',quality=88,method=6)`]);
    }
    console.log(`band-${id}`, 'zoom', scale);
  }
  await b.close();
})();
