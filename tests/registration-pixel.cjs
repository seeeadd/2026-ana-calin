// Run with Playwright and Chromium installed: node --test tests/registration-pixel.cjs
const { test, before, after } = require('node:test');
const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const { chromium } = require('playwright');

const root = path.join(__dirname, '..');
const read = file => readFileSync(path.join(root, file), 'utf8');
const origin = 'https://exitplan.howwegrowtoday.com';
const pixelId = 'T7EcAX7azB5f8UZWF2gfFz';
const sdk = 'https://bzrcdn.openai.com/sdk/oaiq.min.js';
let browser;
before(async () => { browser = await chromium.launch({ executablePath: process.env.CHROMIUM_EXECUTABLE }); });
after(async () => { await browser?.close(); });

for (const [label, kitStatus, leads, fallback] of [
  ['new form membership', 201, 1, 0], ['repeat membership', 200, 0, 0],
  ['unexpected Kit success', 202, 0, 0], ['Kit error with direct fallback', 503, 0, 1],
  ['both requests fail', 503, 0, 1], ['registration API offline', 503, 0, 1],
  ['invalid domain', 400, 0, 0], ['server rejects domain', 400, 0, 0],
  ['no consent', 201, 0, 0], ['declined', 201, 0, 0], ['Escape', 201, 0, 0], ['return after declining', 201, 0, 0],
  ['return after allowing', 201, 1, 0], ['consent withdrawn', 201, 0, 0], ['GPC', 201, 0, 0], ['DNT', 201, 0, 0],
  ['honeypot', 201, 0, 0], ['unreadable API response', 200, 0, 0],
  ['consent toggled back on', 201, 1, 0], ['SDK blocked', 201, 0, 0], ['SDK stalled', 201, 0, 0],
]) test(label, async () => {
  const page = await browser.newPage({ reducedMotion: 'reduce' });
  try {
    const commands = [];
    let sdkLoads = 0, posts = 0, fallbacks = 0;
    const module = { exports: {} };
    async function resolveDomain() {
      if (label === 'server rejects domain') throw Object.assign(new Error('Missing domain'), { code: 'ENOTFOUND' });
      return [];
    }
    vm.runInNewContext(read('api/ana-register.js'), {
      module, process: { env: { KIT_API_KEY: 'test-only' } }, URLSearchParams,
      require: () => ({ promises: { resolveMx: resolveDomain, resolve4: resolveDomain } }), setTimeout() {},
      fetch: async url => new Response(null, { status: url.includes('/forms/') ? kitStatus : 200 }),
    });
    if (label === 'GPC' || label === 'DNT') await page.addInitScript(signal => {
      Object.defineProperty(navigator, signal === 'GPC' ? 'globalPrivacyControl' : 'doNotTrack',
        { value: signal === 'GPC' ? true : '1' });
    }, label);
    await page.exposeFunction('recordPixelCommand', (...args) => commands.push(args));
    await page.route('**/*', async route => {
      const url = new URL(route.request().url());
      if (url.href === sdk) {
        sdkLoads++;
        assert.equal(route.request().headers().referer, undefined);
        if (label === 'SDK blocked') return route.abort();
        if (label === 'SDK stalled') return;
        return route.fulfill({ contentType: 'application/javascript', body:
          'for (const args of oaiq.q) recordPixelCommand(...args); window.oaiq = recordPixelCommand;' });
      }
      if (url.hostname === 'app.kit.com') {
        fallbacks++;
        return label === 'both requests fail' ? route.abort() : route.fulfill({ json: { ok: true, created: true } });
      }
      if (url.origin !== origin) return route.abort();
      if (url.pathname === '/api/ana-register') {
        posts++;
        if (label === 'registration API offline') return route.abort();
        if (label === 'unreadable API response') return route.fulfill({ body: 'invalid JSON' });
        let status;
        return module.exports({ method: 'POST', headers: { origin }, body: route.request().postData() },
          { setHeader() {}, status(code) { status = code; return this; }, json(body) { return route.fulfill({ status, json: body }); } });
      }
      if (url.pathname === '/assets/registration-pixel.html') {
        assert.deepEqual([...url.searchParams.keys()].sort(), ['oaiq_test_pixel_id', 'oaiq_test_session_id', 'oppref']);
        assert.equal(route.request().headers().referer, undefined);
      }
      if (url.pathname === '/') return route.fulfill({ path: path.join(root, 'index.html') });
      if (url.pathname === '/vip/') return route.fulfill({ path: path.join(root, 'vip/index.html') });
      if (/^\/assets\/[\w.-]+\.(?:js|css|html)$/.test(url.pathname)) return route.fulfill({ path: path.join(root, url.pathname) });
      return route.abort();
    });
    const email = label === 'invalid domain' ? 'qa@domain.com' : 'qa+pixel@gmail.com';
    await page.goto(origin + '/?' + new URLSearchParams({ first_name: 'Testperson', email,
      oppref: 'test-click', oaiq_test_session_id: 'test-session', oaiq_test_pixel_id: pixelId }));
    assert.equal(await page.locator('#jEmail').inputValue(), email);
    const options = page.locator('#adsOptions');
    const allow = options.getByRole('button', { name: 'Allow' });
    const decline = options.getByRole('button', { name: 'Decline' });
    const settings = page.getByRole('button', { name: 'Cookie settings' });
    const privacySignal = label === 'GPC' || label === 'DNT';
    const declines = label === 'declined' || label === 'return after declining';
    assert.equal(await options.isVisible(), false);
    assert.equal(await settings.isVisible(), !privacySignal);
    assert.equal(await page.locator('footer .cookie-notice').isVisible(), true);
    assert.equal(await page.locator(':modal').count(), 0);
    assert.equal(await page.locator('#jEmail').evaluate(el => { el.focus(); return document.activeElement === el; }), true);
    assert.equal(sdkLoads, 0);
    if (!privacySignal && label !== 'no consent') {
      await settings.click();
      assert.equal(await settings.getAttribute('aria-expanded'), 'true');
      assert.equal(sdkLoads, 0);
    }
    if (label === 'Escape') {
      await allow.focus();
      await page.keyboard.press('Escape');
      assert.equal(await settings.evaluate(el => document.activeElement === el), true);
    } else if (declines) await decline.click();
    else if (!privacySignal && label !== 'no consent') {
      await allow.click();
      await page.waitForFunction(() => !!document.querySelector('iframe[src*="assets/registration-pixel.html"]')?.contentWindow?.sdkReady);
      if (label === 'consent withdrawn' || label === 'consent toggled back on') {
        await settings.click(); await decline.click();
        if (label === 'consent toggled back on') { await settings.click(); await allow.click(); }
      }
    }
    if (label.startsWith('return after')) await page.reload();
    assert.equal(await options.isVisible(), false);
    assert.equal(await page.locator('#jEmail').evaluate(el => { el.focus(); return document.activeElement === el; }), true);
    if (label === 'honeypot') await page.locator('[name=ep_check]').evaluate(el => { el.value = 'bot'; });
    assert.equal(commands.filter(c => c[0] === 'measure').length, 0);
    await page.locator('#join').evaluate(form => { form.requestSubmit(); form.requestSubmit(); });
    if (label === 'invalid domain' || label === 'server rejects domain') await page.waitForSelector('#jEmail:focus');
    else await page.waitForURL('**/vip/**', { timeout: 5000 });
    assert.equal(posts, label === 'invalid domain' ? 0 : 1);
    assert.equal(fallbacks, fallback);
    const expectedLoads = label === 'return after allowing' ? 2 : 1;
    assert.equal(sdkLoads, declines || privacySignal || label === 'Escape' || label === 'no consent' ? 0 : expectedLoads);
    assert.deepEqual(commands.filter(c => c[0] === 'measure'), leads ?
      [['measure', 'lead_created', { type: 'customer_action' }]] : []);
    if (leads) assert.deepEqual(commands.slice(0, 2), [['consent', true], ['init', { pixelId }]]);
  } finally { await page.close(); }
});
