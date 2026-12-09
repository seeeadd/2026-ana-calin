// node tools/notes-soon/render.js  -> share-kit/notes/day{1,2,3}-in-{1-hour,15-min}.png (1080 x 1080)
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
const ROOT = path.resolve(__dirname, '../..'); const OUT = path.join(ROOT, 'share-kit/notes'); fs.mkdirSync(OUT, { recursive: true });
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1080 }, deviceScaleFactor: 1 });
  for (const d of [1, 2, 3]) for (const [t, n] of [['60', '1-hour'], ['15', '15-min']]) {
    await p.goto('file://' + __dirname + '/card.html?d=' + d + '&t=' + t); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    const f = path.join(OUT, 'day' + d + '-in-' + n + '.png'); await p.locator('#c').screenshot({ path: f }); console.log(path.relative(ROOT, f));
  }
  await b.close();
})();
