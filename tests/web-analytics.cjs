const { test, before, after } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');

const origin = 'https://exitplan.howwegrowtoday.com';
const root = path.join(__dirname, '..');
const framePath = '/assets/web-analytics.html';
const collector = '/_vercel/insights/view';
const sdk = '/_vercel/insights/script.js';
const prefill = '?first_name=Example&email=test%40example.org#private';
const key = 'ep_ads_consent';
let browser;
before(async () => { browser = await chromium.launch({ executablePath: process.env.CHROMIUM_EXECUTABLE }); });
after(async () => { await browser?.close(); });

function source(file) { return fs.readFileSync(path.join(root, file), 'utf8'); }

test('the public pages load one analytics frame and redirects and embedded assets load none', () => {
  const routes = ['', '2027', 'confirmed', 'exit-number', 'join', 'join-v6', 'partner', 'program',
    'program-v6', 'v1', 'vip', 'vip-confirmed', 'waitlist', 'welcome'];
  for (const route of routes) {
    assert.equal(source(path.join(route, 'index.html')).split(framePath).length, 2, route || '/');
  }
  for (const route of ['google-calendar/index.html', 'v2/index.html', 'assets/registration-pixel.html']) {
    assert.ok(!source(route).includes(framePath), route);
  }
});

for (const scenario of ['allow', 'decline', 'GPC', 'DNT']) {
  test('Vercel page views with ' + scenario, async () => {
    const page = await browser.newPage();
    try {
      const views = [];
      let sdkLoads = 0;
      if (scenario === 'GPC' || scenario === 'DNT') await page.addInitScript(signal => {
        Object.defineProperty(navigator, signal === 'GPC' ? 'globalPrivacyControl' : 'doNotTrack',
          { value: signal === 'GPC' ? true : '1' });
      }, scenario);
      await page.route('**/*', async route => {
        const request = route.request(), url = new URL(request.url());
        if (url.origin !== origin) return route.abort();
        if (url.pathname === '/' || url.pathname === '/vip/') {
          return route.fulfill({ contentType: 'text/html', body: source(url.pathname + 'index.html') });
        }
        if (url.pathname === framePath || url.pathname === sdk || url.pathname === collector) {
          assert.equal(request.headers().referer, undefined);
        }
        if (url.pathname === framePath) return route.fulfill({ contentType: 'text/html', body: source(framePath) });
        if (url.pathname === sdk) {
          sdkLoads++;
          return route.fulfill({ contentType: 'application/javascript', body: `
            const filter = vaq.find(([command]) => command === 'beforeSend')[1];
            const event = filter({type: 'pageview', url: location.href});
            if (event) fetch('${collector}', {method: 'POST', body: JSON.stringify({url: event.url, referrer: document.referrer})});
          ` });
        }
        if (url.pathname === collector) {
          views.push(request.postDataJSON());
          return route.fulfill({ status: 204, body: '' });
        }
        return route.abort();
      });
      await page.goto(origin + '/' + prefill);
      assert.equal(sdkLoads, 0);
      if (scenario === 'allow' || scenario === 'decline') {
        await page.locator('#adsSettings').click();
        await Promise.all([
          scenario === 'allow' ? page.waitForResponse(origin + collector) : Promise.resolve(),
          page.locator(scenario === 'allow' ? '#adsAllow' : '#adsDecline').click(),
        ]);
      } else {
        await page.evaluate(key => localStorage.setItem(key, 'allow'), key);
      }
      if (scenario === 'allow') {
        await page.locator('#adsSettings').click();
        await page.locator('#adsDecline').click();
        await page.locator('#adsSettings').click();
        await page.locator('#adsAllow').click();
      }
      await Promise.all([
        scenario === 'allow' ? page.waitForResponse(origin + collector) : Promise.resolve(),
        page.goto(origin + '/vip/' + prefill),
      ]);
      if (scenario === 'allow') {
        assert.deepEqual(views, ['/', '/vip/'].map(p => ({ url: origin + p, referrer: '' })));
        assert.equal(sdkLoads, 2);
      } else {
        assert.deepEqual(views, []);
        assert.equal(sdkLoads, 0);
      }
    } finally { await page.close(); }
  });
}
