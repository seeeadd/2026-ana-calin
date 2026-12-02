// The Exit Lab brand renders. Run after build.py, with the local server on :8767.
//   NODE_PATH=$HOME/AnaVideo/work/node_modules node tools/offer-art/brand/shoot.js [A B C] [--only=icons,use,boards]
// Writes per direction: favicon-16/32/64.png, avatar-400.png, use-header.png, use-header-crop.png, use-order.png,
// use-cert.png, use-stamp.png; then board-A.png, board-B.png, board-C.png and compare.png.
// The real pages are only changed inside this browser (the logo swapped in for the screenshot); no file is touched.
const { chromium } = require('playwright');
const fs = require('fs');
const BASE = 'http://localhost:8767';
const BR = '/tools/offer-art/brand';
const args = process.argv.slice(2);
const dirs = args.filter((a) => /^[ABC]$/.test(a));
const D = dirs.length ? dirs : ['A', 'B', 'C'];
const only = (args.find((a) => a.startsWith('--only=')) || '--only=icons,use,refs,boards').slice(7).split(',');
const out = (d, n) => `${__dirname}/${d}/${n}`;

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 });

  if (only.includes('icons')) {
    const p = await b.newPage({ viewport: { width: 600, height: 600 }, deviceScaleFactor: 1 });
    for (const d of D) {
      for (const px of [16, 32, 64]) {
        const src = px === 16 ? 'favicon-small.svg' : 'favicon.svg';
        await p.setContent(`<html><body style="margin:0;background:transparent"><img id="i" src="${BASE}${BR}/${d}/${src}?${Date.now()}" width="${px}" height="${px}" style="display:block"></body></html>`);
        await p.waitForTimeout(150);
        await p.locator('#i').screenshot({ path: out(d, `favicon-${px}.png`), omitBackground: true });
      }
      await p.setContent(`<html><body style="margin:0"><img id="i" src="${BASE}${BR}/${d}/avatar.svg?${Date.now()}" width="400" height="400" style="display:block"></body></html>`);
      await p.waitForTimeout(200);
      await p.locator('#i').screenshot({ path: out(d, 'avatar-400.png') });
      console.log(d, 'icons');
    }
    await p.close();
  }

  if (only.includes('use')) {
    for (const d of D) {
      // ---- the sticky header on /program/ ----
      const p = await ctx.newPage();
      await p.goto(`${BASE}/program/`, { waitUntil: 'networkidle' });
      await p.evaluate(({ d, BR }) => {
        const id = document.querySelector('.hx-id');
        const img = id.querySelector('img');
        const b = id.querySelector('b');
        const t = Date.now();
        if (d === 'C') {
          img.style.display = 'none';
          b.innerHTML = `<img src="${BR}/C/header-lockup.svg?${t}" style="height:26px;width:auto!important;display:block;margin:1px 0 4px">`;
        } else {
          img.src = `${BR}/${d}/header-mark.svg?${t}`;
          img.style.cssText = 'width:auto!important;height:34px!important';
          b.innerHTML = `<img src="${BR}/${d}/header-word.svg?${t}" style="height:auto!important;width:auto!important;display:block;margin:${d === 'B' ? '-3px 0 3px' : '2px 0 4px'}">`;
        }
      }, { d, BR });
      await p.waitForTimeout(1400);
      const bar = await p.locator('.hx-bar').boundingBox();
      await p.screenshot({ path: out(d, 'use-header.png'), clip: { x: bar.x - 16, y: 0, width: bar.width + 32, height: bar.y + bar.height + 16 } });
      await p.screenshot({ path: out(d, 'use-header-crop.png'), clip: { x: bar.x - 6, y: Math.max(0, bar.y - 6), width: 380, height: bar.height + 9 } });
      // ---- the order card ----
      await p.addStyleTag({ content: 'header.fb,.hx,.pbar,.lab-pbar{display:none!important}' });
      await p.evaluate(({ d, BR }) => {
        const h = document.querySelector('#order .rc-paper h3');
        const hh = d === 'C' ? 40 : 58;
        h.innerHTML = `<img src="${BR}/${d}/lockup-horizontal.svg?${Date.now()}" style="height:${hh}px;width:auto;display:block;margin:6px 0 2px">`;
      }, { d, BR });
      const rc = p.locator('#order .rc-paper');
      await rc.scrollIntoViewIfNeeded();
      await p.waitForTimeout(1200);
      await p.evaluate(() => { const e = document.querySelector('#order .rc-paper'); window.scrollTo(0, e.getBoundingClientRect().top + window.scrollY - 60); });
      await p.waitForTimeout(1200);
      const r = await rc.boundingBox();
      await p.screenshot({ path: out(d, 'use-order.png'), clip: { x: r.x - 30, y: r.y - 30, width: r.width + 60, height: 430 } });
      await p.close();

      // ---- her guarantee certificate (mock 07), with this direction's seal and wordmark ----
      const c = await ctx.newPage();
      await c.setViewportSize({ width: 1600, height: 900 });
      await c.route('**/mock/mock-07.html*', async (route) => {
        const res = await route.fetch();
        let html = await res.text();
        const wh = d === 'C' ? 30 : 38;
        const wf = d === 'C' ? 'header-lockup.svg' : 'wordmark.svg';
        html = html.replace(/<div class="top">[\s\S]*?<\/div>/, `<div class="top"><i></i><img src="${BR}/${d}/${wf}" style="height:${wh}px;width:auto"><i></i></div>`);
        html = html.replace(/<img class="seal" src="[^"]+"/, `<img class="seal" src="${BR}/${d}/seal.svg"`);
        html = html.replace('.seal{left:50%;top:560px;width:176px;margin-left:-88px;filter:drop-shadow(0 10px 10px rgba(80,0,30,.28))}',
          '.seal{left:50%;top:548px;width:190px;margin-left:-95px;filter:drop-shadow(0 2px 1.5px rgba(60,35,10,.25)) drop-shadow(0 12px 14px rgba(60,35,10,.22))}');
        await route.fulfill({ response: res, body: html, headers: { ...res.headers(), 'content-type': 'text/html' } });
      });
      await c.goto(`${BASE}/tools/offer-art/mock/mock-07.html?${Date.now()}`, { waitUntil: 'networkidle' });
      await c.waitForSelector('body[data-ready]');
      await c.waitForTimeout(400);
      await c.locator('#board').screenshot({ path: out(d, 'use-cert.png') });
      await c.close();

      // ---- the rubber stamp ----
      const s = await ctx.newPage();
      await s.goto(`${BASE}${BR}/use-stamp-${d}.html?${Date.now()}`, { waitUntil: 'networkidle' });
      await s.waitForSelector('body[data-ready]');
      await s.waitForTimeout(300);
      await s.locator('#s').screenshot({ path: out(d, 'use-stamp.png') });
      await s.close();
      console.log(d, 'in use');
    }
  }

  if (only.includes('refs')) {
    // for Gemini: the reference sheet, and the exact art as transparent PNGs
    const p = await b.newPage({ viewport: { width: 2000, height: 1250 }, deviceScaleFactor: 1 });
    for (const d of D) {
      await p.goto(`${BASE}${BR}/gemini-ref-${d}.html?${Date.now()}`, { waitUntil: 'networkidle' });
      await p.waitForSelector('body[data-ready]');
      await p.waitForTimeout(200);
      await p.locator('#ref').screenshot({ path: out(d, 'gemini-ref.png') });
      for (const [svg, h] of [['lockup-stacked', 1600], ['lockup-horizontal', 600], ['seal', 1600], ['stamp', 1600], ['stamp-ink', 1600], ['mark-large', 1600]]) {
        await p.setContent(`<html><body style="margin:0;background:transparent"><img id="i" src="${BASE}${BR}/${d}/${svg}.svg?${Date.now()}" style="height:${h}px;display:block"></body></html>`);
        await p.setViewportSize({ width: 2400, height: 1700 });
        await p.waitForTimeout(150);
        await p.locator('#i').screenshot({ path: out(d, `${svg}.png`), omitBackground: true });
      }
      await p.setViewportSize({ width: 2000, height: 1250 });
      console.log(d, 'refs');
    }
    await p.close();
  }

  if (only.includes('boards')) {
    const p = await b.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 2 });
    for (const d of D) {
      await p.goto(`${BASE}${BR}/board-${d}.html?${Date.now()}`, { waitUntil: 'networkidle' });
      await p.waitForSelector('body[data-ready]');
      await p.waitForTimeout(300);
      await p.locator('#sheet').screenshot({ path: `${__dirname}/board-${d}.png` });
      console.log('board', d);
    }
    await p.goto(`${BASE}${BR}/compare.html?${Date.now()}`, { waitUntil: 'networkidle' });
    await p.waitForSelector('body[data-ready]');
    await p.waitForTimeout(300);
    await p.locator('#sheet').screenshot({ path: `${__dirname}/compare.png` });
    console.log('compare');
  }
  await b.close();
})();
