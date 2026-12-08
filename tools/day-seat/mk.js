const { chromium } = require('playwright'); const fs=require('fs');
(async () => {
  const b = await chromium.launch(); const D=__dirname;
  for (const n of [1,2,3]) {
    for (const sc of [1,2]) {
      const p = await b.newPage({ viewport: { width: 600, height: 400 }, deviceScaleFactor: sc });
      await p.goto('file://' + D + '/d.html'); await p.evaluate(n => setup(n), n); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
      if (sc==2) { await p.evaluate(()=>render(0.6)); await p.screenshot({ path: D+'/still'+n+'.png' }); await p.close(); continue; }
      fs.mkdirSync(D+'/f'+n,{recursive:true});
      const F=36; for (let i=0;i<F;i++){ await p.evaluate(t=>render(t), i/F); await p.screenshot({ path: D+'/f'+n+'/'+String(i).padStart(3,'0')+'.png' }); }
      await p.close();
    }
  }
  await b.close();
})();
