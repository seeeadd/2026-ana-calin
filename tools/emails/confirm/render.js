// Renders tools/emails/confirm/headers.html to tools/emails/confirm/<id>.png at 2x (1200 x 640; shown at 600 x 320 in the email).
// Run from the repo root: node tools/emails/confirm/render.js [id ...]  (serves the repo on a local route, no network)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../..');
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'application/javascript', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.woff2': 'font/woff2' };
(async () => {
  const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 700, height: 800 }, deviceScaleFactor: 2 });
  await c.route('https://local.test/**', r => {
    const u = new URL(r.request().url()), f = path.join(ROOT, decodeURIComponent(u.pathname));
    if (!f.startsWith(ROOT) || !fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
    r.fulfill({ status: 200, contentType: TYPES[path.extname(f)] || 'application/octet-stream', body: fs.readFileSync(f) });
  });
  const q = await c.newPage();
  await q.goto('https://local.test/tools/emails/confirm/headers.html', { waitUntil: 'networkidle' });
  await q.evaluate(() => document.fonts.ready);
  const only = process.argv.slice(2);
  for (const id of await q.$$eval('section.h', s => s.map(x => x.id))) {
    if (only.length && !only.includes(id)) continue;
    const out = path.join(__dirname, id + '.png');
    await q.locator('#' + id).screenshot({ path: out, type: 'png' });
    console.log(path.relative(ROOT, out), Math.round(fs.statSync(out).size / 1024) + 'KB');
  }
  await b.close();
})();
