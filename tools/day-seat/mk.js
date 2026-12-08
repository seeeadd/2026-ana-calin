const { chromium } = require('playwright');
const D = [
 {n:1, pill:'LIVE TODAY', h:'Day 1', t:'starts at<br>12 pm New York', s:'Find your first readers and give them a reason to choose you.'},
 {n:2, pill:'LIVE TODAY', h:'Day 2', t:'starts at<br>12 pm New York', s:'Choose a product worth building a business around.'},
 {n:3, pill:'LIVE TODAY', h:'Day 3', t:'starts at<br>12 pm New York', s:'From your first sale to steady income.'},
];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 600, height: 400 }, deviceScaleFactor: 1 });
  await p.goto('file://' + __dirname + '/ov.html'); await p.evaluate(() => document.fonts.ready);
  for (const d of D) {
    await p.evaluate(d => { pill.textContent = d.pill; h.innerHTML = d.h; t.innerHTML = d.t; s.textContent = d.s; sl.textContent = 'on Zoom · free'; }, d);
    await p.waitForTimeout(200);
    await p.screenshot({ path: __dirname + '/ov' + d.n + '.png', omitBackground: true });
  }
  await b.close();
})();
