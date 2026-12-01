// Renders share-lab.html to img/lab/share-lab.jpg (1200 x 630). NODE_PATH=$HOME/AnaVideo/work/node_modules node tools/offer-art/share/shoot-share.js
const { chromium } = require('playwright'), path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.goto('http://localhost:8767/tools/offer-art/share/share-lab.html', { waitUntil: 'networkidle' }); await p.waitForTimeout(500);
  await p.screenshot({ path: path.join(__dirname, '../../../img/lab/share-lab.jpg'), type: 'jpeg', quality: 88 });
  await b.close();
})();
