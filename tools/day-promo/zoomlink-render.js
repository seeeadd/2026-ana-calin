// Renders zoomlink.html to zoom-link.png (1200x540, transparent): node zoomlink-render.js (server on :8767 from the repo root)
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 600, height: 270 }, deviceScaleFactor: 2 });
  await p.goto('http://localhost:8767/tools/day-promo/zoomlink.html', { waitUntil: 'networkidle' });
  await p.waitForSelector('body[data-ready]');
  await p.screenshot({ path: process.env.HOME + '/AnaVideo/2026-ana-calin/tools/day-promo/zoom-link.png', omitBackground: true });
  await b.close();
})();
