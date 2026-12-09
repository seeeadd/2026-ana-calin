// Renders tools/emails/graphics.html to img/email/<id>.jpg (1200 x 630, for email) and <id>@2x.jpg (2400 x 1260, for Substack).
// Run from the repo root: node tools/emails/render.js  (serves the repo on a local route, no network)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../..');
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'application/javascript', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.woff2': 'font/woff2' };
(async () => {
  const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 1300, height: 900 }, deviceScaleFactor: 2 });
  function serve(r) {
    const u = new URL(r.request().url()), f = path.join(ROOT, decodeURIComponent(u.pathname));
    if (!f.startsWith(ROOT) || !fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
    r.fulfill({ status: 200, contentType: TYPES[path.extname(f)] || 'application/octet-stream', body: fs.readFileSync(f) });
  }
  await c.route('https://local.test/**', serve);
  fs.mkdirSync(path.join(ROOT, 'img/email'), { recursive: true });
  for (const [scale, tail] of [[2, '@2x'], [1, '']]) {
    const p = await c.newPage();
    if (scale === 1) { await p.close(); const c1 = await b.newContext({ viewport: { width: 1300, height: 900 }, deviceScaleFactor: 1 }); await c1.route('https://local.test/**', serve); var q = await c1.newPage() } else var q = p;
    await q.goto('https://local.test/tools/emails/graphics.html', { waitUntil: 'networkidle' });
    await q.evaluate(() => document.fonts.ready);
    const only = process.argv.slice(2);
    for (const id of await q.$$eval('section.g', s => s.map(x => x.id))) {
      if (only.length && !only.includes(id)) continue;
      await q.locator('#' + id).screenshot({ path: path.join(ROOT, 'img/email', id + tail + '.jpg'), type: 'jpeg', quality: 86 });
      console.log('img/email/' + id + tail + '.jpg');
    }
  }
  await b.close();
})();
