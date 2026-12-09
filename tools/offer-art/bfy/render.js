// Render the Built For You Gemini inputs in flats.html at 2x into attach/ (GEMINI-BFY-dec9.md).
//   BASE=http://localhost:8765 node tools/offer-art/bfy/render.js     (needs the site served from the repo root)
const { chromium } = require('playwright');
const path = require('path');
const BASE = process.env.BASE || 'http://localhost:8765';
const out = path.join(__dirname, 'attach');
const map = { sales: 'a-sales-page.png', checkout: 'b-checkout.png', thanks: 'c-thank-you.png', emails: 'd-sales-emails.png',
  lid: 'e-kit-lid.png', tabs: 'f-kit-tabs.png', cal: 'g-six-months.png', note: 'h-sticky-note.png' };
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 2000, height: 1400 }, deviceScaleFactor: 2 })).newPage();
  await p.goto(BASE + '/tools/offer-art/bfy/flats.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  for (const [id, f] of Object.entries(map)) { await p.locator('#' + id).screenshot({ path: path.join(out, f), omitBackground: id === 'tabs' }); console.log(f); }
  await b.close();
})();
