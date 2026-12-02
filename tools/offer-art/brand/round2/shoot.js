// The Exit Lab brand, round 2 renders. Run after round2/build.py, with the local server on :8767.
//   NODE_PATH=$HOME/AnaVideo/work/node_modules node tools/offer-art/brand/round2/shoot.js [--only=icons,use,refs,board]
// The real pages are only changed inside this browser (the mark swapped in for the screenshot); no file is touched.
const { chromium } = require('playwright');
const BASE = 'http://localhost:8767';
const R2 = '/tools/offer-art/brand/round2';
const only = ((process.argv.find((a) => a.startsWith('--only=')) || '--only=icons,use,refs,board').slice(7)).split(',');
const CUTS = ['primary', 'v2', 'v1', 'v3', 'v4'];
const out = (k, n) => `${__dirname}/${k}/${n}`;

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 });

  if (only.includes('icons')) {
    const p = await b.newPage({ viewport: { width: 600, height: 600 }, deviceScaleFactor: 1 });
    for (const px of [16, 32, 64]) {
      const src = px === 16 ? 'favicon-small.svg' : 'favicon.svg';
      await p.setContent(`<html><body style="margin:0;background:transparent"><img id="i" src="${BASE}${R2}/primary/${src}?${Date.now()}" width="${px}" height="${px}" style="display:block"></body></html>`);
      await p.waitForTimeout(150);
      await p.locator('#i').screenshot({ path: out('primary', `favicon-${px}.png`), omitBackground: true });
    }
    for (const k of ['primary', 'v1', 'v2']) {
      await p.setContent(`<html><body style="margin:0"><img id="i" src="${BASE}${R2}/${k}/avatar.svg?${Date.now()}" width="400" height="400" style="display:block"></body></html>`);
      await p.waitForTimeout(200);
      await p.locator('#i').screenshot({ path: out(k, 'avatar-400.png') });
    }
    await p.close();
    console.log('icons');
  }

  if (only.includes('use')) {
    for (const k of CUTS) {
      const p = await ctx.newPage();
      await p.goto(`${BASE}/program/`, { waitUntil: 'networkidle' });
      await p.evaluate(({ k, R2 }) => {
        const id = document.querySelector('.hx-id');
        const img = id.querySelector('img');
        const t = Date.now();
        img.src = `${R2}/${k}/header-mark.svg?${t}`;
        img.style.cssText = 'width:auto!important;height:34px!important';
        id.querySelector('b').innerHTML = `<img src="${R2}/primary/header-word.svg?${t}" style="height:auto!important;width:auto!important;display:block;margin:-3px 0 3px">`;
      }, { k, R2 });
      await p.waitForTimeout(1400);
      const bar = await p.locator('.hx-bar').boundingBox();
      if (k === 'primary') await p.screenshot({ path: out(k, 'use-header.png'), clip: { x: bar.x - 16, y: 0, width: bar.width + 32, height: bar.y + bar.height + 16 } });
      await p.screenshot({ path: out(k, 'use-header-crop.png'), clip: { x: bar.x - 6, y: Math.max(0, bar.y - 6), width: 380, height: bar.height + 9 } });
      if (k === 'primary') {
        await p.addStyleTag({ content: 'header.fb,.hx,.pbar,.lab-pbar{display:none!important}' });
        await p.evaluate(({ R2 }) => {
          document.querySelector('#order .rc-paper h3').innerHTML = `<img src="${R2}/primary/lockup-horizontal.svg?${Date.now()}" style="height:58px;width:auto;display:block;margin:6px 0 2px">`;
        }, { R2 });
        const rc = p.locator('#order .rc-paper');
        await rc.scrollIntoViewIfNeeded();
        await p.waitForTimeout(1200);
        await p.evaluate(() => { const e = document.querySelector('#order .rc-paper'); window.scrollTo(0, e.getBoundingClientRect().top + window.scrollY - 60); });
        await p.waitForTimeout(1200);
        const r = await rc.boundingBox();
        await p.screenshot({ path: out(k, 'use-order.png'), clip: { x: r.x - 30, y: r.y - 30, width: r.width + 60, height: 430 } });
      }
      await p.close();

      const s = await ctx.newPage();
      await s.goto(`${BASE}${R2}/use-stamp-${k}.html?${Date.now()}`, { waitUntil: 'networkidle' });
      await s.waitForSelector('body[data-ready]');
      await s.waitForTimeout(300);
      await s.locator('#s').screenshot({ path: out(k, 'use-stamp.png') });
      await s.close();
      console.log(k, 'in use');
    }
    // her guarantee certificate with the arch seal (V4) and the primary wordmark
    const c = await ctx.newPage();
    await c.setViewportSize({ width: 1600, height: 900 });
    await c.route('**/mock/mock-07.html*', async (route) => {
      const res = await route.fetch();
      let html = await res.text();
      html = html.replace(/<div class="top">[\s\S]*?<\/div>/, `<div class="top"><i></i><img src="${R2}/primary/wordmark.svg" style="height:38px;width:auto"><i></i></div>`);
      html = html.replace(/<img class="seal" src="[^"]+"/, `<img class="seal" src="${R2}/v4/seal.svg"`);
      html = html.replace('.seal{left:50%;top:560px;width:176px;margin-left:-88px;filter:drop-shadow(0 10px 10px rgba(80,0,30,.28))}',
        '.seal{left:50%;top:566px;width:140px;margin-left:-70px;filter:drop-shadow(0 2px 1.5px rgba(60,35,10,.25)) drop-shadow(0 12px 14px rgba(60,35,10,.22))}');
      await route.fulfill({ response: res, body: html, headers: { ...res.headers(), 'content-type': 'text/html' } });
    });
    await c.goto(`${BASE}/tools/offer-art/mock/mock-07.html?${Date.now()}`, { waitUntil: 'networkidle' });
    await c.waitForSelector('body[data-ready]');
    await c.waitForTimeout(400);
    await c.locator('#board').screenshot({ path: out('v4', 'use-cert.png') });
    await c.close();
    console.log('certificate');
  }

  if (only.includes('refs')) {
    const p = await b.newPage({ viewport: { width: 2000, height: 1250 }, deviceScaleFactor: 1 });
    await p.goto(`${BASE}${R2}/gemini-ref.html?${Date.now()}`, { waitUntil: 'networkidle' });
    await p.waitForSelector('body[data-ready]');
    await p.waitForTimeout(200);
    await p.locator('#ref').screenshot({ path: `${__dirname}/gemini-ref.png` });
    await p.setViewportSize({ width: 2400, height: 1800 });
    for (const [k, svg, h] of [['primary', 'lockup-stacked', 1600], ['primary', 'mark', 1600], ['primary', 'seal', 1600],
                               ['v4', 'seal', 1600], ['v4', 'stamp-ink', 1600], ['v2', 'lockup-stacked', 1600]]) {
      await p.setContent(`<html><body style="margin:0;background:transparent"><img id="i" src="${BASE}${R2}/${k}/${svg}.svg?${Date.now()}" style="height:${h}px;display:block"></body></html>`);
      await p.waitForTimeout(150);
      await p.locator('#i').screenshot({ path: out(k, `${svg}.png`), omitBackground: true });
    }
    await p.close();
    console.log('refs');
  }

  if (only.includes('board')) {
    const p = await b.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 2 });
    await p.goto(`${BASE}${R2}/board.html?${Date.now()}`, { waitUntil: 'networkidle' });
    await p.waitForSelector('body[data-ready]');
    await p.waitForTimeout(300);
    await p.locator('#sheet').screenshot({ path: `${__dirname}/board.png` });
    console.log('board');
  }
  await b.close();
})();
