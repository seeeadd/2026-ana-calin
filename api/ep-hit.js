// The Exit Lab page counter (Thea, Dec 10; Ana asked for views, clicks and sales of the Exit Lab page).
// assets/ep-count.js on /join/, /program/ and /exit-lab/ (added Dec 16) posts here: a "view" when the page opens, a "click" when someone heads to
// the checkout. No cookies and nothing personal: the page, the event, the button, where they came from (utm_source or
// the referring site), phone or computer, and the country Vercel reads from the connection. The IP is never kept.
// Unique visitors per day (Thea, Dec 10), the way cookieless tools such as Plausible do it: a one-way hash of a secret
// that changes every day, the connection's IP and the browser string goes into a Redis HyperLogLog, which keeps only an
// estimate of how many different hashes it saw. Neither the IP nor the hash is stored, and yesterday's hashes can't be
// matched to today's, so one person on two days counts once per day.
// More, Dec 10 (Thea, "do all"):
//   "read"   sent when the page is hidden or left: the sections that came into view (page|reach:section, once per view)
//            and the seconds each sat in the middle of the screen while someone was active (page|secs:section; at
//            most 10 minutes a section a view, and nothing counts after 45 seconds without a scroll or tap).
//   clicks   also record the section the button sits in (|in:section) and the price option showing (|plan:full/plan).
//   hours    every view and click adds to its New York hour (|hr:13).
//   tags     utm_content (or utm_campaign) of the link they came in on, e.g. the Kit email (|tag:headstart-dec11).
//   replays  /replays/ and the free replay pages are counted too (views and visitors only), for the event funnel.
// Each hit goes to:
//   1. Upstash Redis (api/_count.js), if connected: the private stats page /lab-stats/ reads it.
//   2. Ana's Google Sheet, tab "Exit Lab page" (tools/survey-sheet.gs, kind "hit"), if SURVEY_SHEET_URL/KEY are set
//      and the Sheet's script has the "hit" part. Best effort, at most 3 seconds.
var C = require('./_count');

var ORIGINS = /^https:\/\/(2026-ana-calin[a-z0-9-]*\.vercel\.app|exitplan\.howwegrowtoday\.com)$/;
var LAB = ['/join/', '/program/', '/exit-lab/'];
var PAGES = LAB.concat(['/replays/', '/replays/day-1/', '/replays/day-2/', '/replays/day-3/', '/replay-1-free/', '/replay-2-free/', '/replay-3-free/']);
var BOTS = /bot|crawl|spider|slurp|preview|facebookexternalhit|headless|lighthouse|pingdom|monitor|curl|wget|python|node-fetch|axios/i;
var AGE = 60 * 60 * 24 * 120;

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
  var ev = ['view', 'click', 'read'].indexOf(b.e) >= 0 ? b.e : '';
  var page = PAGES.indexOf(b.p) >= 0 ? b.p : '';
  if (!ev || !page) return res.status(204).end();
  var lab = LAB.indexOf(page) >= 0;
  if (ev !== 'view' && !lab) return res.status(204).end();
  var day = C.nyDay(), k = 'ep:' + day;

  if (ev === 'read') {   // sections reached and seconds spent, since the last "read" of this view
    var cmds = [], r = Array.isArray(b.r) ? b.r.slice(0, 40) : [], t = b.t && typeof b.t === 'object' ? b.t : {};
    r.forEach(function (x) { x = clean(x, 24); if (x) cmds.push(['HINCRBY', k, page + '|reach:' + x, 1]) });
    Object.keys(t).slice(0, 40).forEach(function (x) {
      var n = Math.min(600, Math.max(0, Math.round(Number(t[x]) || 0))); x = clean(x, 24);
      if (x && n) cmds.push(['HINCRBY', k, page + '|secs:' + x, n]);
    });
    if (cmds.length) { cmds.push(['EXPIRE', k, AGE]); await C.redis(cmds) }
    return res.status(204).end();
  }

  var src = clean(b.s, 60) || 'direct', med = clean(b.m, 40), cta = clean(b.c, 20), tag = clean(b.g, 60);
  var sec = clean(b.in, 24), plan = b.pl === 'full' || b.pl === 'plan' ? b.pl : '';
  var dev = /Mobi|Android|iPhone|iPad/i.test(ua) ? 'phone' : 'computer';
  var country = clean(req.headers['x-vercel-ip-country'], 2).toUpperCase();
  var f = page + '|' + ev;
  var cmds = [['HINCRBY', k, f, 1], ['HINCRBY', k, f + '|src:' + src, 1], ['HINCRBY', k, f + '|dev:' + dev, 1], ['HINCRBY', k, f + '|hr:' + C.nyHour(), 1], ['EXPIRE', k, AGE]];
  if (cta) cmds.push(['HINCRBY', k, f + '|cta:' + cta, 1]);
  if (tag) cmds.push(['HINCRBY', k, f + '|tag:' + tag, 1]);
  if (sec) cmds.push(['HINCRBY', k, f + '|in:' + sec, 1]);
  if (cta && sec) cmds.push(['HINCRBY', k, f + '|btn:' + cta + '@' + sec, 1]);
  if (plan) cmds.push(['HINCRBY', k, f + '|plan:' + plan, 1]);
  // unique visitors per day (see the top): per page and event, and for the Exit Lab pages together
  var who = C.visitor(req, day), ai = -1;
  if (who) {
    cmds.push(['PFADD', 'ep:u:' + day + ':' + f, who], ['EXPIRE', 'ep:u:' + day + ':' + f, AGE]);
    if (lab) { ai = cmds.length; cmds.push(['PFADD', 'ep:u:' + day + ':all|' + ev, who], ['EXPIRE', 'ep:u:' + day + ':all|' + ev, AGE]) }
  }
  var done = await Promise.all([
    C.redis(cmds),
    lab ? toSheet({ kind: 'hit', page: page, event: ev, cta: cta, source: src, medium: med, device: dev, country: country, day: day }) : null
  ]);
  // repeat views (Thea, Dec 10): PFADD answers 0 when this visitor was already seen today, so they opened an Exit Lab
  // page again; they go into "all|again", the people who opened it more than once that day (an estimate, like the rest)
  var got = done[0];
  if (ev === 'view' && ai >= 0 && got && got[ai] === 0) await C.redis([['PFADD', 'ep:u:' + day + ':all|again', who], ['EXPIRE', 'ep:u:' + day + ':all|again', AGE]]);
  return res.status(204).end();
};
