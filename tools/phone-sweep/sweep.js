const { chromium, devices } = require('playwright');
const BASE = process.env.BASE || 'http://localhost:8793';
const pages = (process.env.PAGES || '/,/confirmed/,/vip/,/vip-confirmed/,/join/,/program/,/welcome/,/built-for-you/,/waitlist/,/zoom/,/exit-number/,/2027/,/partner/,/google-calendar/,/replay-1-free/,/replay-2-free/,/replay-3-free/,/replay-1-vip-4c7e19a2b5d3/,/replay-4-vip-3d8a0f62c7b9/,/vip-kit-7b30e9d4a1c8/').split(',');
const devs = {
  'Galaxy Fold 280': { viewport:{width:280,height:653}, deviceScaleFactor:3, isMobile:true, hasTouch:true, userAgent: devices['Galaxy S9+'].userAgent },
  'iPhone SE 320': { ...devices['iPhone SE'], viewport:{width:320,height:568} },
  'Galaxy S8 360': devices['Galaxy S8'],
  'iPhone 13 mini 375': devices['iPhone 13 Mini'],
  'iPhone 15 393': devices['iPhone 15'],
  'Pixel 7 412': devices['Pixel 7'],
  'iPhone 15 Pro Max 430': devices['iPhone 15 Pro Max'],
  'iPad Mini 768': devices['iPad Mini'],
};
(async () => {
  const b = await chromium.launch();
  const out = [];
  for (const [dn, d] of Object.entries(devs)) {
    const ctx = await b.newContext({ ...d, defaultBrowserType: undefined });
    for (const path of pages) {
      const p = await ctx.newPage(); const errs = [];
      p.on('pageerror', e => errs.push('JS ' + e.message.slice(0, 120)));
      p.on('response', r => { if (r.status() >= 400 && !/favicon|analytics|insights|vercel/.test(r.url())) errs.push(r.status() + ' ' + r.url().replace(BASE, '')) });
      try { await p.goto(BASE + path, { waitUntil: 'load', timeout: 30000 }); } catch (e) { errs.push('GOTO ' + e.message.slice(0, 80)); }
      await p.waitForTimeout(700);
      await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += innerHeight * .8) { scrollTo(0, y); await new Promise(r => setTimeout(r, 40)); } scrollTo(0, 0); });
      await p.waitForTimeout(300);
      const r = await p.evaluate(() => {
        const W = innerWidth, res = { over: document.documentElement.scrollWidth - W, wide: [], small: [], tiny: [], inputs: [] };
        const vis = el => { const s = getComputedStyle(el); return s.display !== 'none' && s.visibility !== 'hidden' && +s.opacity > 0.05; };
        const clipped = el => { for (let a = el.parentElement; a; a = a.parentElement) { const s = getComputedStyle(a); if (/(hidden|clip|auto|scroll)/.test(s.overflowX)) { const ar = a.getBoundingClientRect(); if (ar.right <= W + 1 && ar.left >= -1) return true; } } return false; };
        for (const el of document.querySelectorAll('body *')) {
          const rc = el.getBoundingClientRect(); if (!rc.width || !vis(el)) continue;
          if ((rc.right > W + 2 || rc.left < -2) && getComputedStyle(el).position !== 'fixed' && !clipped(el) && !el.closest('[aria-hidden=true],canvas,svg')) res.wide.push((el.className && el.className.baseVal === undefined ? el.className : el.tagName).toString().slice(0, 40) + '@' + Math.round(rc.left) + '..' + Math.round(rc.right));
          if ((el.matches('a[href],button,[role=button],summary,input,select,label[for]')) && (rc.height < 32 || rc.width < 32) && !el.closest('[aria-hidden=true],.ft,footer,p,li') ) res.small.push((el.textContent || el.getAttribute('aria-label') || el.tagName).trim().slice(0, 30) + ' ' + Math.round(rc.width) + 'x' + Math.round(rc.height));
          if (el.childNodes.length && [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 2)) { const fs = parseFloat(getComputedStyle(el).fontSize); if (fs < 11.5 && !el.closest('[aria-hidden=true],svg')) res.tiny.push(el.textContent.trim().slice(0, 25) + ' ' + fs); }
          if (el.matches('input:not([type=hidden]):not([type=checkbox]):not([type=radio]),textarea,select') && parseFloat(getComputedStyle(el).fontSize) < 16) res.inputs.push((el.name || el.type) + ' ' + getComputedStyle(el).fontSize);
        }
        res.wide = [...new Set(res.wide)].slice(0, 5); res.small = [...new Set(res.small)].slice(0, 6); res.tiny = [...new Set(res.tiny)].slice(0, 5); res.inputs = [...new Set(res.inputs)];
        return res;
      });
      const bad = r.over > 0 || r.wide.length || r.small.length || r.tiny.length || r.inputs.length || errs.length;
      if (bad) out.push(`${dn} ${path} over=${r.over} ${r.wide.length ? 'WIDE ' + r.wide.join(' | ') : ''} ${r.small.length ? 'SMALLTAP ' + r.small.join(' | ') : ''} ${r.tiny.length ? 'TINY ' + r.tiny.join(' | ') : ''} ${r.inputs.length ? 'INPUT<16 ' + r.inputs.join(',') : ''} ${errs.length ? 'ERR ' + [...new Set(errs)].slice(0, 4).join(' | ') : ''}`);
      await p.close();
    }
    await ctx.close();
  }
  console.log(out.join('\n') || 'all clean');
  await b.close();
})();
