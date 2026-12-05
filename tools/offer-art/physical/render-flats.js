// Render the printed faces in flats.html at 2x into attach/ (Gemini inputs, GEMINI-PHYSICAL-dec5.md).
//   node tools/offer-art/physical/render-flats.js            (needs the site on http://localhost:8767, or set BASE)
const { chromium } = require('playwright');
const path = require('path');
const BASE = process.env.BASE || 'http://localhost:8767';
const out = path.join(__dirname, 'attach');
const map = { pad1: '01-a-day-pad-top.png', pad2: '01-b-day-pad-next.png', print: '02-b-printed-offer-marked.png',
  tabs: '04-a-folder-tabs.png', front: '04-b-folder-front.png', lid: '04-c-box-lid-stamp.png', seal: '07-b-wax-seal-mark.png' };
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 2000, height: 1400 }, deviceScaleFactor: 2 });
  if (process.env.ROUTE) await require(process.env.ROUTE)(ctx);
  const p = await ctx.newPage();
  await p.goto(BASE + '/tools/offer-art/physical/flats.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  for (const [id, f] of Object.entries(map)) {
    await p.locator('#' + id).screenshot({ path: path.join(out, f) });
    console.log(f);
  }
  await b.close();
})();
