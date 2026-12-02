// Render the Exit Lab mockups at 2x.
//   NODE_PATH=$HOME/AnaVideo/work/node_modules node tools/offer-art/mock/render.js [01 02 ... jan-01 ... hours]
// Writes out/<id>.png (the board), out/pieces/<id>-<piece>.png and, for browser windows, <id>-<piece>-z.png (each screen or page alone, for Gemini).
// Needs the local server on :8767 (python3 -m http.server 8767 from the repo root).
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const dir = __dirname;
const out = path.join(dir, 'out');
fs.mkdirSync(path.join(out, 'pieces'), { recursive: true });
let ids = process.argv.slice(2);
if (!ids.length) ids = fs.readdirSync(dir).filter((f) => /^(mock-\d\d|jan-\d\d|hours|still|hero)\.html$/.test(f)).map((f) => f.slice(0, -5));
ids = ids.map((id) => (/^\d\d$/.test(id) ? 'mock-' + id : id));
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1800, height: 1000 }, deviceScaleFactor: 2 });
  p.on('pageerror', (e) => console.log('pageerror', e.message));
  for (const id of ids) {
    await p.goto(`http://localhost:8767/tools/offer-art/mock/${id}.html?${Date.now()}`, { waitUntil: 'networkidle' });
    await p.waitForSelector('body[data-ready]', { timeout: 20000 });
    await p.waitForTimeout(250);
    await p.locator('#board').screenshot({ path: path.join(out, `${id}.png`) });
    const pieces = await p.$$eval('.raw .piece', (els) => els.map((e) => e.id));
    for (const pc of pieces) {
      await p.locator('#' + pc).screenshot({ path: path.join(out, 'pieces', `${id}-${pc.replace(/^p-/, '')}.png`), omitBackground: true });
    }
    // G1 close-up pieces: the same window with the page at 150% (browser zoom), menu bar and toolbar unchanged
    const zs = await p.$$eval('.raw .piece', (els) => els.filter((e) => e.classList.contains('mac') && e.querySelector('.sf-page, .ml')).map((e) => e.id));
    if (zs.length) {
      await p.goto(`http://localhost:8767/tools/offer-art/mock/${id}.html?z=1&${Date.now()}`, { waitUntil: 'networkidle' });
      await p.waitForSelector('body[data-ready]', { timeout: 20000 });
      await p.waitForTimeout(250);
      for (const pc of zs) await p.locator('#' + pc).screenshot({ path: path.join(out, 'pieces', `${id}-${pc.replace(/^p-/, '')}-z.png`) });
    }
    console.log(id, pieces.join(' '), zs.length ? '(+ -z: ' + zs.join(' ') + ')' : '');
  }
  await b.close();
})();
