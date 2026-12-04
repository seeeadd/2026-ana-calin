const { chromium } = require('playwright');
const S = process.argv[3] || '/tmp/today-frames/';  // frames folder; then: python3 mkgif.py <frames> out.gif still.png 24
require('fs').mkdirSync(S, { recursive: true });
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 600, height: 400 }, deviceScaleFactor: 2 });
  const only = process.argv[2] === 'all' ? undefined : process.argv[2];
  for (let f = 0; f < 111; f++) {
    if (only !== undefined && f !== +only) continue;
    await p.goto('http://localhost:8767/tools/day-promo/today.html?f=' + f, { waitUntil: 'networkidle' });
    await p.waitForSelector('body[data-ready]');
    await p.screenshot({ path: S + 'f' + String(f).padStart(3, '0') + '.png' });
  }
  await b.close();
})();
