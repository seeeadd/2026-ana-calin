// Band and still pictures for /program/ (round 3: real window crops, real iPhone at true ratio, transparent outside).
//   NODE_PATH=$HOME/AnaVideo/work/node_modules node tools/offer-art/mock/render-bands.js [band-01 band-02 band-03 still vault worksheet]
// Each <name> is <name>.html here (still, vault and worksheet are still-img.html, vault-img.html, worksheet-img.html).
// Shoots #band at DPR 2 with a transparent background to img/lab/<name>.webp, and again in ?m=1 mode to <name>-m.webp
// when the page has a phone version (#band[data-m]). PNG copies go to out/bands/ for review. Needs the server on :8767.
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const root = path.resolve(__dirname, '../../..');
const outPng = path.join(__dirname, 'out', 'bands');
fs.mkdirSync(outPng, { recursive: true });
const all = ['band-01', 'band-02', 'band-03', 'still', 'vault', 'worksheet'];
const ids = process.argv.slice(2).length ? process.argv.slice(2) : all;
const file = (id) => (/^band-/.test(id) ? id : id + '-img') + '.html';
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1400, height: 1100 }, deviceScaleFactor: 2 });
  p.on('pageerror', (e) => console.log('pageerror', e.message));
  for (const id of ids) {
    for (const m of [false, true]) {
      await p.goto(`http://localhost:8767/tools/offer-art/mock/${file(id)}?${m ? 'm=1&' : ''}${Date.now()}`, { waitUntil: 'networkidle' });
      await p.waitForSelector('body[data-band-ready]', { timeout: 20000 });
      if (m && !(await p.$('#band[data-m]'))) continue;
      await p.waitForTimeout(150);
      const png = path.join(outPng, `${id}${m ? '-m' : ''}.png`);
      await p.locator('#band').screenshot({ path: png, omitBackground: true });
      const dst = path.join(root, 'img', 'lab', `${id}${m ? '-m' : ''}.webp`);
      const ow = +(await p.$eval('#band', (e) => e.dataset.outW || 0));
      execFileSync('python3', ['-c', `from PIL import Image;im=Image.open('${png}');w=${ow} or im.width;im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS) if w!=im.width else im;im.save('${dst}','WEBP',quality=90,method=6);print(im.size)`], { stdio: 'inherit' });
      console.log(`${id}${m ? '-m' : ''}`);
    }
  }
  await b.close();
})();
