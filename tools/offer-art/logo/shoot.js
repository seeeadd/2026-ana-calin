// options.png: the logo comparison sheet at 2x.  NODE_PATH=$HOME/AnaVideo/work/node_modules node tools/offer-art/logo/shoot.js
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 2 });
  await p.goto('http://localhost:8767/tools/offer-art/logo/options.html?' + Date.now(), { waitUntil: 'networkidle' });
  await p.waitForSelector('body[data-ready]');
  await p.waitForTimeout(200);
  await p.locator('#sheet').screenshot({ path: __dirname + '/options.png' });
  await b.close();
})();
