// Renders the 30 frames of btn-zoom.html at 2x into a folder: node btn-render.js <frames dir>
const { chromium } = require('playwright');
const S = (process.argv[2] || '/tmp/btn-frames') + '/';
require('fs').mkdirSync(S, { recursive: true });
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 540, height: 100 }, deviceScaleFactor: 2 });
  for (let f = 0; f < 30; f++) {
    await p.goto('http://localhost:8767/tools/day-promo/btn-zoom.html?f=' + f, { waitUntil: 'networkidle' });
    await p.waitForSelector('body[data-ready]');
    await p.screenshot({ path: S + 'b' + String(f).padStart(3, '0') + '.png', omitBackground: true });
  }
  await b.close();
})();
