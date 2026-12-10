// The Exit Lab page counter (Thea, Dec 10; Ana asked for views, clicks and sales of the Exit Lab page).
// assets/ep-count.js on /join/ and /program/ posts here: a "view" when the page opens, a "click" when someone heads to
// the checkout. No cookies and nothing personal: the page, the event, the button, where they came from (utm_source or
// the referring site), phone or computer, and the country Vercel reads from the connection. The IP is never kept.
// Unique visitors per day (Thea, Dec 10), the way cookieless tools such as Plausible do it: a one-way hash of a secret
// that changes every day, the connection's IP and the browser string goes into a Redis HyperLogLog, which keeps only an
// estimate of how many different hashes it saw. Neither the IP nor the hash is stored, and yesterday's hashes can't be
// matched to today's, so one person on two days counts once per day.
// Each hit goes to:
//   1. Upstash Redis (api/_count.js), if connected: the private stats page /lab-stats/ reads it.
//   2. Ana's Google Sheet, tab "Exit Lab page" (tools/survey-sheet.gs, kind "hit"), if SURVEY_SHEET_URL/KEY are set
//      and the Sheet's script has the "hit" part. Best effort, at most 3 seconds.
var crypto = require('crypto');
var C = require('./_count');

var ORIGINS = /^https:\/\/(2026-ana-calin[a-z0-9-]*\.vercel\.app|exitplan\.howwegrowtoday\.com)$/;
var PAGES = ['/join/', '/program/'];
var BOTS = /bot|crawl|spider|slurp|preview|facebookexternalhit|headless|lighthouse|pingdom|monitor|curl|wget|python|node-fetch|axios/i;

function clean(v, n) { return String(v || '').toLowerCase().replace(/[^a-z0-9._-]/g, '').slice(0, n) }

function toSheet(row) {
  var url = process.env.SURVEY_SHEET_URL, key = process.env.SURVEY_SHEET_KEY;
  if (!url || !key) return Promise.resolve();
  var post = fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, redirect: 'follow', body: JSON.stringify({ key: key, row: row }) })
    .catch(function () {});
  return Promise.race([post, new Promise(function (ok) { setTimeout(ok, 3000) })]);
}

module.exports = async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') return res.status(405).end();
  var origin = req.headers.origin || '';
  if (origin && !ORIGINS.test(origin)) return res.status(403).end();
  var ua = String(req.headers['user-agent'] || '');
  if (!ua || BOTS.test(ua)) return res.status(204).end();

  var b = req.body || {};
  if (typeof b === 'string') { try { b = JSON.parse(b) } catch (e) { b = {} } }
  var ev = b.e === 'click' ? 'click' : b.e === 'view' ? 'view' : '';
  var page = PAGES.indexOf(b.p) >= 0 ? b.p : '';
  if (!ev || !page) return res.status(204).end();
  var src = clean(b.s, 60) || 'direct', med = clean(b.m, 40), cta = clean(b.c, 20);
  var dev = /Mobi|Android|iPhone|iPad/i.test(ua) ? 'phone' : 'computer';
  var country = clean(req.headers['x-vercel-ip-country'], 2).toUpperCase();
  var day = C.nyDay();

  var k = 'ep:' + day, f = page + '|' + ev;
  var cmds = [['HINCRBY', k, f, 1], ['HINCRBY', k, f + '|src:' + src, 1], ['HINCRBY', k, f + '|dev:' + dev, 1], ['EXPIRE', k, 60 * 60 * 24 * 120]];
  if (cta) cmds.push(['HINCRBY', k, f + '|cta:' + cta, 1]);
  var ip = String(req.headers['x-forwarded-for'] || req.headers['x-real-ip'] || '').split(',')[0].trim();
  var secret = process.env.STATS_KEY || process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN || '';
  if (ip && secret) {
    var who = crypto.createHash('sha256').update(secret + '|' + day + '|' + ip + '|' + ua).digest('hex').slice(0, 20);
    var age = 60 * 60 * 24 * 120;
    cmds.push(['PFADD', 'ep:u:' + day + ':' + f, who], ['EXPIRE', 'ep:u:' + day + ':' + f, age],
              ['PFADD', 'ep:u:' + day + ':all|' + ev, who], ['EXPIRE', 'ep:u:' + day + ':all|' + ev, age]);
  }
  await Promise.all([
    C.redis(cmds),
    toSheet({ kind: 'hit', page: page, event: ev, cta: cta, source: src, medium: med, device: dev, country: country, day: day })
  ]);
  return res.status(204).end();
};
